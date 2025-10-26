import re

def normalize_phone_number(phone_number: str) -> str:
    """
    Normalize phone numbers so they are consistent:
    - Remove spaces, dashes, and parentheses.
    - Ensure country code is handled (default: +91 for India).
    - Return digits only for DB storage, e.g., '919876543210'.
    """
    cleaned = re.sub(r"[^\d+]", "", phone_number)
    
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    elif len(cleaned) == 10:
        cleaned = "91" + cleaned  # default to India if no country code
    
    return cleaned
