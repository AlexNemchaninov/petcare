from django_filters import rest_framework as filters

from apps.core import models

__all__ = ["PetFilter", "FeedFilter", "WaterFilter"]


class PetFilter(filters.FilterSet):
    class Meta:
        model = models.Pet
        fields = {
            "kind": ["exact"],
            "sex": ["exact"],
            "weight": ["gte", "lte", "range"],
            "created": ["gte", "lte", "range"],
            "updated": ["gte", "lte", "range"],
        }


class FeedFilter(filters.FilterSet):
    class Meta:
        model = models.Feed
        fields = {
            "pet": ["exact"],
            "kind": ["exact"],
            "grams": ["gte", "lte", "range"],
            "calories": ["gte", "lte", "range"],
            "created": ["gte", "lte", "range"],
            "updated": ["gte", "lte", "range"],
        }


class WaterFilter(filters.FilterSet):
    class Meta:
        model = models.Water
        fields = {
            "pet": ["exact"],
            "milliliters": ["gte", "lte", "range"],
            "created": ["gte", "lte", "range"],
            "updated": ["gte", "lte", "range"],
        }
