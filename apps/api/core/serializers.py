from rest_framework import serializers

from django.utils.translation import gettext_lazy as _

from apps.core import models

__all__ = [
    "PetCreateSerializer",
    "PetListRetrieveSerializer",
    "PetUpdateSerializer",
    #
    "FeedCreateSerializer",
    "FeedListRetrieveSerializer",
    "FeedUpdateSerializer",
    #
    "WaterCreateSerializer",
    "WaterListRetrieveSerializer",
    "WaterUpdateSerializer",
]


class PetCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Pet
        exclude = ["user", "is_removed"]


class PetListRetrieveSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Pet
        exclude = ["user"]


class PetUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Pet
        exclude = ["id", "user", "is_removed", "created", "updated"]


class FeedCreateSerializer(serializers.ModelSerializer):
    custom_error_messages = {
        "alien_pet_id": _("You are not an owner of the pet"),
    }

    class Meta:
        model = models.Feed
        fields = "__all__"

    def validate_pet(self, instance: models.Pet) -> models.Pet:
        if instance.user != self.context["request"].user:
            raise serializers.ValidationError(self.custom_error_messages["alien_pet_id"])

        return instance


class PetFeedListRetrieveSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Pet
        fields = ["id", "name", "kind", "avatar", "breed", "color"]


class FeedListRetrieveSerializer(serializers.ModelSerializer):
    pet = PetFeedListRetrieveSerializer()

    class Meta:
        model = models.Feed
        fields = "__all__"


class FeedUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Feed
        exclude = ["id", "pet", "created", "updated"]


class WaterCreateSerializer(serializers.ModelSerializer):
    custom_error_messages = {
        "alien_pet_id": _("You are not an owner of the pet"),
    }

    class Meta:
        model = models.Water
        fields = "__all__"

    def validate_pet(self, instance: models.Pet) -> models.Pet:
        if instance.user != self.context["request"].user:
            raise serializers.ValidationError(self.custom_error_messages["alien_pet_id"])

        return instance


class PetWaterListRetrieveSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Pet
        fields = ["id", "name", "kind", "avatar", "breed", "color"]


class WaterListRetrieveSerializer(serializers.ModelSerializer):
    pet = PetWaterListRetrieveSerializer()

    class Meta:
        model = models.Water
        fields = "__all__"


class WaterUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Water
        exclude = ["id", "pet", "created", "updated"]
