from rest_framework import serializers

class RegisterOrLoginInputSerializer(serializers.Serializer):
    first_name = serializers.CharField(required=False, allow_blank=True, max_length=30)
    last_name = serializers.CharField(required=False, allow_blank=True, max_length=30)
    email = serializers.EmailField(required=False, allow_blank=True)
    phone_number = serializers.CharField(required=True, max_length=10, min_length=10)
    password = serializers.CharField(write_only=True, required=True, min_length=5)
