from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.db.models import Count
from django.shortcuts import get_object_or_404

from app.models.interaction import UserInteraction
from app.models.user import User
from app.serializers import input, output


class CreateInteraction(APIView):
    """
    POST /api/interaction
    Logs a new user interaction (call, message, or spam report).
    """
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)

    input_serializer_class = input.CreateInteractionInputSerializer
    output_serializer_class = output.UserInteractionOutputSerializer

    def post(self, request):
        serializer = self.input_serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        receiver = get_object_or_404(User, id=data["receiver_id"])
        if receiver == request.user:
            return Response(
        {"error": "You cannot create an interaction with yourself."},
        status=status.HTTP_400_BAD_REQUEST)
        interaction = UserInteraction.objects.create(
            initiator=request.user,
            receiver=receiver,
            interaction_type=data["interaction_type"],
            metadata=data.get("metadata", {}),
        )

        return Response(
            self.output_serializer_class(interaction).data,
            status=status.HTTP_201_CREATED,
        )


class RecentInteractions(APIView):
    """
    GET /api/interaction/recent?type=call|message|spam_report
    Returns a list of recent interactions for the authenticated user.
    """
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)

    def get(self, request):
        interaction_type = request.query_params.get("type")
        queryset = UserInteraction.objects.filter(initiator=request.user)
        if interaction_type:
            queryset = queryset.filter(interaction_type=interaction_type)
        queryset = queryset.order_by("-created_at")[:20]

        serializer = output.UserInteractionOutputSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class TopContacts(APIView):
    """
    GET /api/interaction/top?limit=5
    Returns the user's most frequently contacted people.
    """
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)

    def get(self, request):
        limit = int(request.query_params.get("limit", 5))
        contacts = (
            UserInteraction.objects.filter(initiator=request.user)
            .values("receiver__id", "receiver__first_name", "receiver__last_name")
            .annotate(interaction_count=Count("id"))
            .order_by("-interaction_count")[:limit]
        )
        return Response(list(contacts), status=status.HTTP_200_OK)


class SpamReportStats(APIView):
    """
    GET /api/interaction/spam-stats
    Aggregates spam reports per user.
    """
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)

    def get(self, request):
        reports = (
            UserInteraction.objects.filter(interaction_type="spam_report")
            .values("receiver__id", "receiver__first_name", "receiver__last_name")
            .annotate(report_count=Count("id"))
            .order_by("-report_count")
        )
        return Response(list(reports), status=status.HTTP_200_OK)
