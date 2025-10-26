# app/models/interaction.py
from django.db import models
from app.models import TimeStampModelMixin


class UserInteraction(TimeStampModelMixin):
    """
    Records any user-to-user interaction in the system.
    Examples:
      - A phone call between users
      - A message sent
      - A spam report generated
    """

    TYPE_CALL = "call"
    TYPE_MESSAGE = "message"
    TYPE_SPAM_REPORT = "spam_report"

    INTERACTION_TYPES = [
        (TYPE_CALL, "Call"),
        (TYPE_MESSAGE, "Message"),
        (TYPE_SPAM_REPORT, "Spam Report"),
    ]

    initiator = models.ForeignKey(
        "User",
        on_delete=models.CASCADE,
        related_name="initiated_interactions",
        help_text="User who started the interaction",
    )
    receiver = models.ForeignKey(
        "User",
        on_delete=models.CASCADE,
        related_name="received_interactions",
        help_text="User who received the interaction",
    )

    interaction_type = models.CharField(
        max_length=20,
        choices=INTERACTION_TYPES,
        help_text="Type of interaction (call, message, spam_report)",
    )

    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=["initiator", "receiver"]),
            models.Index(fields=["interaction_type"]),
            models.Index(fields=["created_at"]),
        ]
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.initiator} → {self.receiver} ({self.interaction_type})"
