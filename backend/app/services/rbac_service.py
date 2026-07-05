import os
from fastapi import Request
from .constants import ALLOWED_ROLES
from .error_utils import raise_error


PERMISSIONS = {
    "dashboard": ["QA", "Developer", "Analyst", "Admin"],
    "documents_ingest": ["Developer", "Admin"],
    "documents_read": ALLOWED_ROLES,
    "error_codes_read": ALLOWED_ROLES,
    "chat": ALLOWED_ROLES,
    "incidents_analyze": ["QA", "Developer", "Analyst", "Admin"],
    "incidents_read": ["QA", "Developer", "Analyst", "Admin"],
    "tickets_draft": ["Developer", "Analyst", "Admin"],
    "feedback": ALLOWED_ROLES,
}


def get_demo_role(request: Request) -> str:
    header_role = request.headers.get("X-Demo-Role")
    if header_role is None or header_role.strip() == "":
        return os.getenv("DEFAULT_DEMO_ROLE", "Developer")
    if header_role not in ALLOWED_ROLES:
        raise_error(
            "INVALID_DEMO_ROLE",
            "X-Demo-Role must be one of: Intern, QA, Developer, Analyst, Admin.",
            400,
            request,
            {"currentRole": header_role},
        )
    return header_role


def require_role(request: Request, permission: str) -> str:
    role = get_demo_role(request)
    allowed = PERMISSIONS.get(permission, [])
    if role not in allowed:
        raise_error(
            "ROLE_NOT_ALLOWED",
            "The current demo role is not allowed to access this endpoint.",
            403,
            request,
            {"requiredRoles": allowed, "currentRole": role},
        )
    return role
