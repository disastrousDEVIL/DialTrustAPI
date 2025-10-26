from django.urls import path
from app.api.viewsets.interaction import (
    CreateInteraction,
    RecentInteractions,
    TopContacts,
    SpamReportStats,
)

urlpatterns = [
    path("interaction", CreateInteraction.as_view(), name="interaction-create"),
    path("interaction/recent", RecentInteractions.as_view(), name="interaction-recent"),
    path("interaction/top", TopContacts.as_view(), name="interaction-top"),
    path("interaction/spam-stats", SpamReportStats.as_view(), name="interaction-spam-stats"),
]
