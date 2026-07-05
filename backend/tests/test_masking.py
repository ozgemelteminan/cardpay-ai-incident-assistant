from app.services.masking_service import mask_text


def test_masks_sensitive_values():
    text = (
        "Card: 5521000012345678 "
        "IBAN: TR120006200000000006672315 "
        "TCKN: 12345678901 "
        "Phone: +90 532 123 45 67 "
        "Customer Name: Ayşe Yılmaz"
    )

    masked = mask_text(text)

    assert "5521 **** **** 5678" in masked
    assert "TR12 **** **** **** 2315" in masked
    assert "*********01" in masked
    assert "+90 532 *** ** 67" in masked
    assert "Customer Name: [MASKED_CUSTOMER]" in masked


def test_does_not_blindly_mask_regular_names():
    text = "Ayşe Yılmaz reviewed the documentation."
    assert mask_text(text) == text
