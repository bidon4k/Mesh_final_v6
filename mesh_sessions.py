
"""
MESH MASTER — безопасная основа авторизации.

Пока не принимает и не хранит AUPD-токены.
"""

from datetime import datetime, timezone
from itsdangerous import URLSafeTimedSerializer
from mesh_security import get_secret


def create_session_serializer():
    secret = get_secret("MESH_SESSION_SECRET")
    return URLSafeTimedSerializer(
        secret,
        salt="mesh-master-session-v1"
    )


def create_session(user_id: str) -> str:
    if not user_id or len(user_id) > 128:
        raise ValueError("Invalid user ID")

    serializer = create_session_serializer()

    return serializer.dumps({
        "user_id": user_id,
        "created_at": datetime.now(timezone.utc).isoformat()
    })


def verify_session(token: str, max_age: int = 3600):
    if not token or len(token) > 4096:
        return None

    try:
        serializer = create_session_serializer()
        data = serializer.loads(token, max_age=max_age)

        user_id = data.get("user_id")

        if not isinstance(user_id, str) or not user_id:
            return None

        return user_id

    except Exception:
        return None
