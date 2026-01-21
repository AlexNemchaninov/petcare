import logging

from django_essentials_kit import get_object_or_none
from djoser.utils import login_user
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status
from rest_framework.authtoken.models import Token as DRFToken
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from django.utils.translation import gettext_lazy as _

from apps.users.models import User

from . import serializers

__all__ = ["UserProfileView", "SignInView", "SignOutView"]

logger = logging.getLogger("django.request")


class UserProfileView(APIView):
    @swagger_auto_schema(responses={status.HTTP_200_OK: serializers.UserProfileSerializer()})
    def get(self, request, format=None):
        serializer = serializers.UserProfileSerializer(instance=request.user, context={"request": request})

        return Response(serializer.data)


class SignInView(APIView):
    permission_classes = []
    authentication_classes = []
    custom_error_messages = {
        "wrong_email_or_password": _("Wrong email or password"),
        "user_is_not_activated": _("User is still not activated"),
    }

    @swagger_auto_schema(
        deprecated=True,
        body=serializers.SignInSerializer(),
        responses={status.HTTP_202_ACCEPTED: serializers.AuthTokenResponseSerializer()},
    )
    def post(self, request, format=None):
        serializer = serializers.SignInSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user: User = get_object_or_none(User, email=serializer.data["email"])
        if not user:
            raise ValidationError(self.custom_error_messages["wrong_email_or_password"])

        if not user.check_password(serializer.data["password"]):
            raise ValidationError(self.custom_error_messages["wrong_email_or_password"])

        if not user.is_active:
            raise ValidationError(self.custom_error_messages["user_is_not_activated"])

        token: DRFToken = login_user(request, user)

        return Response({"auth_token": token.key}, status=status.HTTP_202_ACCEPTED)


class SignOutView(APIView):
    def post(self, request, format=None):
        token: DRFToken = get_object_or_none(DRFToken, user=request.user)
        if token:
            token.delete()
        else:
            logger.warning(f"UserID={request.user.id} has not token")

        return Response({})
