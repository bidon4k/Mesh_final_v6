import os
from fastapi import HTTPException


def get_secret(name: str) -> str:
    value = os.environ.get(name)

    if not value or len(value) < 32:
        raise HTTPException(
            status_code=503,
            detail="Server security configuration is incomplete"
        )

    return value


def check_security_config():
    get_secret("MESH_SESSION_SECRET")
    get_secret("MESH_APP_PASSWORD_HASH")
