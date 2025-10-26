import phonenumbers

def normalize_phone_number(phone_number: str, default_region: str = "IN") -> str:
    if not phone_number:
        return ""

    try:
        parsed = phonenumbers.parse(phone_number, default_region)
        if not phonenumbers.is_valid_number(parsed):
            return ""
        # Remove the '+' and return country_code + national_number
        return f"{parsed.country_code}{parsed.national_number}"
    except Exception:
        return ""
