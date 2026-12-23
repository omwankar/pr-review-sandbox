"""Tiny login helper used as a baseline for PR review tests."""


def login(request: dict) -> dict:
    username = request.get("username", "")
    password = request.get("password", "")
    if not username or not password:
        return {"ok": False, "error": "missing credentials"}
    return {"ok": True, "user": username}
