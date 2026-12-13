import logging
from time import perf_counter

import uvicorn
from fastapi import FastAPI, Request, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from app.config import get_settings
from app.logger import logging_config
from app.metrics import record_request

settings = get_settings()
logger = logging.getLogger("app.http")

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Web service for the DevOps Engineer Assessment.",
)


@app.middleware("http")
async def log_request(request: Request, call_next):
    start = perf_counter()
    status = 500

    try:
        response = await call_next(request)
        status = response.status_code
        return response

    finally:
        route = request.scope.get("route")
        path = getattr(route, "path", "unmatched")
        seconds = perf_counter() - start

        if path != "/metrics":
            record_request(path, status, seconds)

        level = logging.INFO

        if status >= 500:
            level = logging.ERROR
        elif status >= 400:
            level = logging.WARNING

        logger.log(
            level,
            "http_request",
            extra={
                "method": request.method,
                "path": path,
                "status_code": status,
                "duration_ms": round(seconds * 1000, 3),
            },
        )

@app.get("/")
async def root() -> dict[str, str]:
    """Return application information."""

    return {
        "message": "Hello from DevOps Task!",
        "status": "running",
        "version": settings.app_version,
    }


@app.get("/health")
async def health() -> dict[str, str]:
    """Return application health status."""

    return {
        "status": "healthy",
    }

@app.get("/metrics", include_in_schema=False)
async def metrics() -> Response:
    return Response(
        content=generate_latest(),
        headers={"Content-Type": CONTENT_TYPE_LATEST},
    )


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=settings.app_port,
        log_config=logging_config(),
        access_log=False,
    )