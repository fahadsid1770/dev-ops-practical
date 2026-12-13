from prometheus_client import Counter, Histogram

REQUESTS = Counter(
    "app_http_requests_total",
    "HTTP requests excluding metrics scrapes.",
    ["path", "status"],
)

ERRORS = Counter(
    "app_http_errors_total",
    "HTTP responses with a 4xx or 5xx status.",
    ["status_class"],
)

LATENCY = Histogram(
    "app_http_request_duration_seconds",
    "Seconds until a response is available.",
    ["path"],
    buckets=(0.001, 0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5),
)


def record_request(path: str, status: int, seconds: float) -> None:
    REQUESTS.labels(path=path, status=str(status)).inc()
    LATENCY.labels(path=path).observe(seconds)
    if 400 <= status < 600:
        ERRORS.labels(status_class=f"{status // 100}xx").inc()