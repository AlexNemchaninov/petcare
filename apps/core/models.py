from pathlib import Path
from uuid import uuid4

from django.db import models
from django.template.defaultfilters import truncatechars
from django.utils.translation import gettext_lazy as _

__all__ = ["Pet", "Feed", "Water"]


def get_avar_upload_to(instance: "Pet", filename: str) -> str:
    return f"pet/avatars/{instance.pk}/{Path(filename).suffix}"


class Pet(models.Model):
    class SEX(models.TextChoices):
        MALE = "male", _("Male")
        FEMALE = "female", _("Female")
        UNKNOWN = "unknown", _("Unknown")

    class KIND(models.TextChoices):
        DOG = "dog", _("Dog")
        CAT = "cat", _("Cat")
        HORSE = "horse", _("Horse")
        BIRD = "bird", _("Bird")
        OTHER = "other", _("Other")

    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    user = models.ForeignKey("users.User", on_delete=models.CASCADE)
    kind = models.CharField(max_length=120, choices=KIND.choices)
    avatar = models.ImageField(upload_to=get_avar_upload_to, blank=True, null=True)
    name = models.CharField(max_length=120)
    sex = models.CharField(max_length=120, choices=SEX.choices, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    breed = models.CharField(max_length=128, blank=True, null=True)
    color = models.CharField(max_length=120, blank=True, null=True)
    chip_id = models.CharField(max_length=128, blank=True, null=True)
    notes = models.TextField(max_length=1024, blank=True, null=True)

    is_removed = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return truncatechars(self.name, 32)

    class Meta:
        app_label = "core"


class Feed(models.Model):
    class KIND(models.TextChoices):
        DRY = "dry", _("Dry")
        WET = "wet", _("Wet")

    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    pet = models.ForeignKey("Pet", on_delete=models.CASCADE)
    name = models.CharField(max_length=120, blank=True, null=True)
    kind = models.CharField(max_length=120, choices=KIND.choices)
    grams = models.PositiveIntegerField()
    calories = models.PositiveIntegerField(blank=True, null=True)

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        app_label = "core"


class Water(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    pet = models.ForeignKey("Pet", on_delete=models.CASCADE)
    milliliters = models.PositiveIntegerField()

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        app_label = "core"
