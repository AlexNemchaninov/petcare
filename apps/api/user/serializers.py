from drf_dynamic_fields import DynamicFieldsMixin
from rest_framework import serializers

from django.utils.translation import gettext_lazy as _

from apps.users.models import User

__all__ = ["SignInSerializer", "UserProfileSerializer"]


class UserProfileSerializer(DynamicFieldsMixin, serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email"]


class SignInSerializer(serializers.Serializer):
    email = serializers.EmailField(label=_("Email"))
    password = serializers.CharField(label=_("Password"), max_length=32)

    def validate_email(self, email: str) -> str:
        if email:
            email = email.lower()

        return email


class AuthTokenResponseSerializer(serializers.Serializer):
    auth_token = serializers.CharField()
