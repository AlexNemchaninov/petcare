from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.core.models import Feed, Pet
from apps.users.models import User


class FeedDestroyTest(BaseApiTest):
    url_named = "api_v1:core:feed-detail"
    url: str

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

    def test_succeed(self) -> None:
        pet: Pet = G(Pet, user=self.user)
        instance: Feed = G(Feed, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.delete(url)

        self.assertResponseStatus(response, 204)

        is_exists: bool = Feed.objects.filter(id=instance.id).exists()
        self.assertFalse(is_exists)

    def test_alien(self) -> None:
        alien_pet: Pet = G(Pet)
        instance: Feed = G(Feed, pet=alien_pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.delete(url)

        self.assertResponseStatus(response, 404)

        is_exists: bool = Feed.objects.filter(id=instance.id).exists()
        self.assertTrue(is_exists)

    def test_un_auth(self) -> None:
        self.client.logout()

        pet: Pet = G(Pet)
        instance: Feed = G(Feed, pet=pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.delete(url)
        self.assertResponseStatus(response, 401)

        is_exists: bool = Feed.objects.filter(id=instance.id).exists()
        self.assertTrue(is_exists)
