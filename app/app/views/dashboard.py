import json
from django.utils.safestring import mark_safe
from django.shortcuts import render
from django.views import View
from django.db import models
from django.db.models.functions import TruncDate  
from app.models.interaction import UserInteraction


class DashboardView(View):
    template_name = "dashboard.html"

    def get(self, request):
        # Aggregate interaction data
        top_contacts = (
            UserInteraction.objects.values("receiver__first_name")
            .annotate(total=models.Count("id"))
        )
        spam_stats = (
            UserInteraction.objects.filter(interaction_type="spam_report")
            .values("receiver__first_name")
            .annotate(total=models.Count("id"))
        )
        trend = (
            UserInteraction.objects
            .annotate(day=TruncDate("created_at"))
            .values("day")
            .annotate(total=models.Count("id"))
            .order_by("day")
        )

        recent_interactions = UserInteraction.objects.all().order_by("-created_at")[:10]

        # Convert trend data for JSON serialization
        trend_data = [
            {
                "day": t["day"].isoformat() if hasattr(t["day"], "isoformat") else t["day"],
                "total": t["total"]
            }
            for t in trend
        ]

        # Pass safe JSON for Chart.js
        context = {
            "recent_interactions": recent_interactions,
            "top_contacts": mark_safe(json.dumps(list(top_contacts))),
            "spam_stats": mark_safe(json.dumps(list(spam_stats))),
            "trend": mark_safe(json.dumps(list(trend_data))),
        }
        return render(request, self.template_name, context)
