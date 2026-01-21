from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.core.serializers import PetListRetrieveSerializer
from apps.core.models import Pet
from apps.users.models import User


class PetRetrieveTest(BaseApiTest):
    url_named = "api_v1:core:pet-detail"

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

        self.instance: Pet = G(Pet, user=self.user)

    def test_succeed(self) -> None:
        instance: Pet = G(Pet, user=self.user)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)

        self.assertResponseStatus(response, 200)

        self.assertRetrieveInResponse(PetListRetrieveSerializer, instance, response, self.user)

    def test_alien(self) -> None:
        instance: Pet = G(Pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)
        self.assertResponseStatus(response, 404)

    def test_un_auth(self) -> None:
        self.client.logout()

        instance: Pet = G(Pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)
        self.assertResponseStatus(response, 401)
