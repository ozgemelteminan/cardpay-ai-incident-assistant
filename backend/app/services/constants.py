ALLOWED_ROLES = ["Intern", "QA", "Developer", "Analyst", "Admin"]

ALLOWED_DOCUMENT_TYPES = [
    "error_code_documentation",
    "api_documentation",
    "transaction_flow",
    "troubleshooting_guide",
    "onboarding_document",
    "incident_note",
    "test_scenario",
]

ALLOWED_SERVICES = [
    "issuer-gateway",
    "authorization-service",
    "switch-adapter",
    "acs-connector",
    "settlement-service",
    "refund-service",
    "unknown",
]

ALLOWED_FLOWS = [
    "authorization",
    "3d_secure",
    "refund",
    "void",
    "reversal",
    "settlement",
    "onboarding",
    "unknown",
]
