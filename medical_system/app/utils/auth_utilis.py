# app/utils/role_utils.py
from fastapi import HTTPException

def role_required(required_role: str, user):
    if user["role"] != required_role:
        raise HTTPException(
            status_code=403,
            detail=f"Access denied. {required_role.capitalize()} role required."
        )
