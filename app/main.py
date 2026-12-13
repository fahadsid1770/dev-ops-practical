import logging
from time import perf_counter

import uvicorn
from fastapi import FastAPI, Request

from app.config import get_settings
from app.logger import logging_config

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
                "path": getattr(route, "path", "unmatched"),
                "status_code": status,
                "duration_ms": round(
                    (perf_counter() - start) * 1000, 3
                ),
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


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=settings.app_port,
        log_config=logging_config(),
        access_log=False,
    )