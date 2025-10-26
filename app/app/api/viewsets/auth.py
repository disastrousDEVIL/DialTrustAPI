from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from app.models.user import User
from app.serializers.input.auth import RegisterOrLoginInputSerializer

class RegisterOrLogin(APIView):
    permission_classes = (AllowAny,)

    def post(self, request):
        serializer = RegisterOrLoginInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        phone = data["phone_number"]
        password = data["password"]

        user = User.objects.filter(phone_number=phone).first()

        if user:
            if not user.check_password(password):
                return Response({"error": "Invalid password."}, status=401)
        else:
            user = User.objects.create_user(
                phone_number=phone,
                password=password,
                first_name=data.get("first_name", ""),
                last_name=data.get("last_name", ""),
                email=data.get("email", None),
            )

        refresh = RefreshToken.for_user(user)
        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": {
                "id": str(user.id),
                "first_name": user.first_name,
                "last_name": user.last_name,
                "phone_number": user.phone_number,
                "email": user.email,
            }
        }, status=200)
