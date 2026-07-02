import random

_request_count = 0
_error_count = 0


def increment_requests():
    global _request_count
    _request_count += 1


def increment_errors():
    global _error_count
    _error_count += 1


def get_metrics() -> dict:
    return {
        "cpu": round(random.uniform(10.0, 80.0), 2),
        "memory": round(random.uniform(30.0, 70.0), 2),
        "requests": _request_count,
        "errors": _error_count,
    }
