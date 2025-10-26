from rest_framework import serializers
from app.utils.phone_utils import normalize_phone_number

class CreateContactInputSerializer(serializers.Serializer):
    first_name = serializers.CharField(required=True, max_length=30)
    last_name = serializers.CharField(required=False, allow_blank=True, max_length=30)
    phone_number = serializers.CharField(required=True, max_length=10, min_length=10)
    def validate_phone_number(self, value):
        """Normalize phone number before saving."""
        normalized = normalize_phone_number(value)
        if not normalized.isdigit() or len(normalized) < 10 or len(normalized) > 15:
            raise serializers.ValidationError("Invalid phone number format.")
        return normalized