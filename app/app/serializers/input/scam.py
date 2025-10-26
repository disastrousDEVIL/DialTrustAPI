from rest_framework import serializers
from app.utils.phone_utils import normalize_phone_number
class CreateScamRecordInputSerializer(serializers.Serializer):
    phone_number = serializers.CharField(required=True)
    description = serializers.CharField(required=False, allow_blank=True)
    def validate_phone_number(self, value):
        
        # Clean and normalize phone number before saving
        normalized = normalize_phone_number(value)
        if not normalized.isdigit() or len(normalized) < 10 or len(normalized) > 15:
            raise serializers.ValidationError("Invalid phone number format.")
        return normalized
    
