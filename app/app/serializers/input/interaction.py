from rest_framework import serializers

class CreateInteractionInputSerializer(serializers.Serializer):
    """
    Serializer for logging a new user interaction.
    """
    receiver_id = serializers.UUIDField(required=True)
    interaction_type = serializers.ChoiceField(
        choices=["call", "message", "spam_report"]
    )
    metadata = serializers.JSONField(required=False, default=dict)
