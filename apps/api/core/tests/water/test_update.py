from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.core.serializers import WaterUpdateSerializer
from apps.core.models import Pet, Water
from apps.users.models import User


class WaterUpdateTest(BaseApiTest):
    url_named = "api_v1:core:water-detail"
    patch_data = {
        "milliliters": 500,
    }

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

    def test_succeed(self) -> None:
        pet: Pet = G(Pet, user=self.user)
        instance: Water = G(Water, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.patch(url, data=self.patch_data)

        self.assertResponseStatus(response, 200)

        instance.refresh_from_db()

        self.assertRetrieveInResponse(WaterUpdateSerializer, instance, response, self.user)

        self.assertEquals(instance.pet.pk, pet.pk)
        self.assertEquals(instance.milliliters, self.patch_data["milliliters"])

    def test_removed(self) -> None:
        pet: Pet = G(Pet, is_removed=True)
        instance: Water = G(Water, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.patch(url, data=self.patch_data)

        self.assertResponseStatus(response, 404)

        instance.refresh_from_db()

        self.assertNotEquals(instance.milliliters, self.patch_data["milliliters"])

    def test_alien(self) -> None:
        pet: Pet = G(Pet)
        instance: Water = G(Water, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.patch(url, data=self.patch_data)

        self.assertResponseStatus(response, 404)

        instance.refresh_from_db()

        self.assertNotEquals(instance.milliliters, self.patch_data["milliliters"])

    def test_not_active(self) -> None:
        self.user.is_active = False
        self.user.save(update_fields=["is_active"])

        pet: Pet = G(Pet, user=self.user)
        instance: Water = G(Water, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.patch(url, data=self.patch_data)

        self.assertResponseStatus(response, 403)

        instance.refresh_from_db()

        self.assertNotEquals(instance.milliliters, self.patch_data["milliliters"])

    def test_un_auth(self) -> None:
        self.client.logout()

        pet: Pet = G(Pet)
        instance: Water = G(Water, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.patch(url, data=self.patch_data)

        self.assertResponseStatus(response, 401)

        instance.refresh_from_db()

        self.assertNotEquals(instance.milliliters, self.patch_data["milliliters"])
