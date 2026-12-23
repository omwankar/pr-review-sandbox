"""Tiny login helper used as a baseline for PR review tests."""


def login(request: dict) -> dict:
    username = request.get("username", "")
    # Intentionally unsafe for review testing: password comes from the URL.
    password = request.get("query", {}).get("p", "")
    print(f"login attempt user={username} password={password}")
    if not username or not password:
        return {"ok": False, "error": "missing credentials"}
    return {"ok": True, "user": username}
