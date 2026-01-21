from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.core.serializers import FeedListRetrieveSerializer
from apps.core.models import Feed, Pet
from apps.users.models import User


class FeedRetrieveTest(BaseApiTest):
    url_named = "api_v1:core:feed-detail"

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

        pet: Pet = G(Pet, user=self.user)
        self.instance: Feed = G(Feed, pet=pet)

    def test_succeed(self) -> None:
        pet: Pet = G(Pet, user=self.user)
        instance: Feed = G(Feed, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)

        self.assertResponseStatus(response, 200)

        self.assertRetrieveInResponse(FeedListRetrieveSerializer, instance, response, self.user)

    def test_removed(self) -> None:
        pet: Pet = G(Pet, user=self.user, is_removed=True)
        instance: Feed = G(Feed, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)
        self.assertResponseStatus(response, 404)

    def test_alien(self) -> None:
        pet: Pet = G(Pet)
        instance: Feed = G(Feed, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)
        self.assertResponseStatus(response, 404)

    def test_un_auth(self) -> None:
        self.client.logout()

        pet: Pet = G(Pet)
        instance: Feed = G(Feed, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.get(url)
        self.assertResponseStatus(response, 401)
