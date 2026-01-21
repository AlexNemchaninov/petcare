from uuid import uuid4

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

__all__ = [
    "User",
]


class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    email = models.EmailField(_("Email"), unique=True)
    fullname = models.CharField(_("Full Name"), max_length=128, blank=True, null=True)

    def __str__(self) -> str:
        return self.email or self.username

    class Meta:
        app_label = "users"
