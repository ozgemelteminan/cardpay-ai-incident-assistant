from fastapi import Request
from .constants import ALLOWED_DOCUMENT_TYPES, ALLOWED_FLOWS, ALLOWED_SERVICES
from .error_utils import raise_error


def validate_enum(field: str, value: str, allowed: list[str], request: Request):
    if value not in allowed:
        raise_error(
            "INVALID_ENUM_VALUE",
            f"{field} must be one of the allowed values.",
            400,
            request,
            {"field": field, "received": value, "allowedValues": allowed},
        )


def validate_document_metadata(document_type: str, service: str, flow: str, request: Request):
    validate_enum("documentType", document_type, ALLOWED_DOCUMENT_TYPES, request)
    validate_enum("service", service, ALLOWED_SERVICES, request)
    validate_enum("flow", flow, ALLOWED_FLOWS, request)


def validate_service_flow(service: str, flow: str, request: Request):
    validate_enum("service", service, ALLOWED_SERVICES, request)
    validate_enum("flow", flow, ALLOWED_FLOWS, request)
