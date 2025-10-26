from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from app.serializers import input, output
from app.models.scam import ScamRecord
from app.models.interaction import UserInteraction
from app.models.user import User
from django.db import transaction, IntegrityError


class CreateScamRecord(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)

    input_serializer_class = input.CreateScamRecordInputSerializer
    output_serializer_class = output.ScamRecordOutputSerializer

    def post(self, request):
        input_serializer = self.input_serializer_class(data=request.data)
        input_serializer.is_valid(raise_exception=True)
        user = request.user
        validated_data = input_serializer.validated_data
        phone_number = validated_data.get("phone_number")
        try:
            with transaction.atomic():
                scam = ScamRecord.objects.create(
                    reported_by=user,
                    created_by=user,
                    updated_by=user,
                    **validated_data
                )
                receiver = User.objects.filter(phone_number=phone_number).first()
                if receiver:
                    UserInteraction.objects.create(
                        initiator=user,
                        receiver=receiver,
                        interaction_type=UserInteraction.TYPE_SPAM_REPORT,
                        metadata={"description": validated_data.get("description", "")},
                    )
        except IntegrityError:
            # Duplicate spam report for same user and number
            existing_record = ScamRecord.objects.filter(
                phone_number=phone_number,
                reported_by=user
            ).first()

            output_data = self.output_serializer_class(existing_record).data
            return Response(
                {
                    "error": "You have already reported this number as spam.",
                    "details": {
                        "phone_number": output_data["phone_number"],
                        "spammed_by_count": output_data["spammed_by_count"]
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Success path
        output_serializer = self.output_serializer_class(scam)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)