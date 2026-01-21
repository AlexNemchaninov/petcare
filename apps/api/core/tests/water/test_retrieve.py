from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.core.serializers import WaterListRetrieveSerializer
from apps.core.models import Pet, Water
from apps.users.models import User


class WaterRetrieveTest(BaseApiTest):
    url_named = "api_v1:core:water-detail"

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

        pet: Pet = G(Pet, user=self.user)
        self.instance: Water = G(Water, pet=pet)

    def test_succeed(self) -> None:
        pet: Pet = G(Pet, user=self.user)
        instance: Water = G(Water, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)

        self.assertResponseStatus(response, 200)

        self.assertRetrieveInResponse(WaterListRetrieveSerializer, instance, response, self.user)

    def test_removed(self) -> None:
        pet: Pet = G(Pet, user=self.user, is_removed=True)
        instance: Water = G(Water, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)
        self.assertResponseStatus(response, 404)

    def test_alien(self) -> None:
        pet: Pet = G(Pet)
        instance: Water = G(Water, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)
        self.assertResponseStatus(response, 404)

    def test_un_auth(self) -> None:
        self.client.logout()

        pet: Pet = G(Pet)
        instance: Water = G(Water, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)
        self.assertResponseStatus(response, 401)
