from typing import Any


def api_response(*, status: str = "success", data: Any = None, message: str = "") -> dict:
    return {
        "status": status,
        "data": data,
        "message": message,
    }
