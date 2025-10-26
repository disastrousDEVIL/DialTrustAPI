from rest_framework import serializers
from app.models.interaction import UserInteraction
from app.serializers.output import UserOutputSerializer


class UserInteractionOutputSerializer(serializers.ModelSerializer):
    initiator = UserOutputSerializer()
    receiver = UserOutputSerializer()

    class Meta:
        model = UserInteraction
        fields = (
            "id",
            "initiator",
            "receiver",
            "interaction_type",
            "metadata",
            "created_at",
        )
