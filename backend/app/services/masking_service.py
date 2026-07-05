import re


CARD_RE = re.compile(r"\b(\d{4})(\d{8})(\d{4})\b")
IBAN_RE = re.compile(r"\b(TR\d{2})(\d+)(\d{4})\b")
TCKN_RE = re.compile(r"\b(\d{9})(\d{2})\b")
PHONE_RE = re.compile(r"(\+90\s?\d{3})\s?\d{3}\s?\d{2}\s?(\d{2})")
CUSTOMER_RE = re.compile(r"(Customer Name|Cardholder Name|Müşteri Adı)\s*:\s*([^\n,]+)", re.IGNORECASE)


def mask_text(text: str) -> str:
    if not text:
        return text
    text = CARD_RE.sub(r"\1 **** **** \3", text)
    text = IBAN_RE.sub(r"\1 **** **** **** \3", text)
    text = TCKN_RE.sub(r"*********\2", text)
    text = PHONE_RE.sub(r"\1 *** ** \2", text)
    text = CUSTOMER_RE.sub(lambda m: f"{m.group(1)}: [MASKED_CUSTOMER]", text)
    return text
