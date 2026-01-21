from datetime import timedelta

from admin_auto_filters.filters import AutocompleteFilterFactory
from rangefilter.filters import DateRangeFilterBuilder

from django.contrib import admin
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from . import models


@admin.register(models.Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "kind", "name", "sex", "dob", "weight", "is_removed", "created", "updated"]
    list_filter = [
        AutocompleteFilterFactory("User", "user", use_pk_exact=True),
        "kind",
        "sex",
        (
            "created",
            DateRangeFilterBuilder(
                title=_("Created"), default_start=timezone.now() - timedelta(days=7), default_end=timezone.now()
            ),
        ),
        (
            "updated",
            DateRangeFilterBuilder(
                title=_("Updated"), default_start=timezone.now() - timedelta(days=7), default_end=timezone.now()
            ),
        ),
        "is_removed",
    ]
    search_fields = ["id", "name", "user__id", "user__email", "notes"]


@admin.register(models.Feed)
class FeedAdmin(admin.ModelAdmin):
    list_display = ["id", "pet", "kind", "grams", "calories", "created", "updated"]
    list_filter = [
        AutocompleteFilterFactory(_("Pet"), "pet", use_pk_exact=True),
        (
            "created",
            DateRangeFilterBuilder(
                title=_("Created"), default_start=timezone.now() - timedelta(days=7), default_end=timezone.now()
            ),
        ),
        (
            "updated",
            DateRangeFilterBuilder(
                title=_("Updated"), default_start=timezone.now() - timedelta(days=7), default_end=timezone.now()
            ),
        ),
    ]
    search_fields = ["id", "pet__name", "pet__id"]


@admin.register(models.Water)
class WaterAdmin(admin.ModelAdmin):
    list_display = ["id", "pet", "milliliters", "created", "updated"]
    list_filter = [
        AutocompleteFilterFactory(_("Pet"), "pet", use_pk_exact=True),
        (
            "created",
            DateRangeFilterBuilder(
                title=_("Created"), default_start=timezone.now() - timedelta(days=7), default_end=timezone.now()
            ),
        ),
        (
            "updated",
            DateRangeFilterBuilder(
                title=_("Updated"), default_start=timezone.now() - timedelta(days=7), default_end=timezone.now()
            ),
        ),
    ]
    search_fields = ["id", "pet__name", "pet__id"]
