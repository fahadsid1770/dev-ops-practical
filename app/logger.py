import json
import logging
from datetime import datetime, timezone

from app.config import get_settings


class JsonFormatter(logging.Formatter):
    def format(self, record):
        settings = get_settings()
        event = {
            "timestamp": datetime.fromtimestamp(
                record.created, timezone.utc
            ).isoformat(),
            "level": record.levelname,
            "service": settings.app_name,
            "environment": settings.app_env,
            "version": settings.app_version,
            "logger": record.name,
            "message": record.getMessage(),
        }

        for key in ("method", "path", "status_code", "duration_ms"):
            if hasattr(record, key):
                event[key] = getattr(record, key)

        if record.exc_info:
            event["exception"] = self.formatException(record.exc_info)

        return json.dumps(event)


def logging_config():
    return {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {"json": {"()": JsonFormatter}},
        "handlers": {
            "stdout": {
                "class": "logging.StreamHandler",
                "stream": "ext://sys.stdout",
                "formatter": "json",
            }
        },
        "root": {
            "handlers": ["stdout"],
            "level": get_settings().log_level,
        },
        "loggers": {
            "uvicorn": {
                "handlers": [],
                "propagate": True,
            },
            "uvicorn.error": {
                "handlers": [],
                "propagate": True,
            },
            "uvicorn.access": {
                "handlers": [],
                "propagate": False,
            },
        },
    }