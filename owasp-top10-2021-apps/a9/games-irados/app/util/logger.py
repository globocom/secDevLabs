
import json
import logging
from datetime import datetime, timezone
from flask import request


security_logger = logging.getLogger("security")
security_logger.setLevel(logging.INFO)
security_logger.propagate = False

if not security_logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(message)s"))
    security_logger.addHandler(handler)


def log_security_event(event, result, username=None):
    if isinstance(username, bytes):
        username = username.decode("utf-8", errors="replace")

    log_data = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event": event,
        "result": result,
        "username": username,
        "ip": request.remote_addr,
        "method": request.method,
        "endpoint": request.path
    }

    security_logger.info(json.dumps(log_data))
