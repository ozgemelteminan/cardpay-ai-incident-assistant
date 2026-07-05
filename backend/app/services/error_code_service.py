def get_payment_error_code(storage, payment_error_code: str) -> dict | None:
    return storage.error_codes.get(payment_error_code)
