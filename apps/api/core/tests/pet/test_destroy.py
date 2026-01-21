from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.core.models import Pet
from apps.users.models import User


class PetDestroyTest(BaseApiTest):
    url_named = "api_v1:core:pet-detail"
    url: str

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

    def test_succeed(self) -> None:
        instance: Pet = G(Pet, user=self.user)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.delete(url)

        self.assertResponseStatus(response, 204)

        is_exists: bool = Pet.objects.filter(id=instance.id).exists()
        self.assertTrue(is_exists)

        instance.refresh_from_db()
        self.assertTrue(instance.is_removed)

    def test_alien(self) -> None:
        instance: Pet = G(Pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.delete(url)

        self.assertResponseStatus(response, 404)

        is_exists: bool = Pet.objects.filter(id=instance.id).exists()
        self.assertTrue(is_exists)

        instance.refresh_from_db()
        self.assertFalse(instance.is_removed)

    def test_un_auth(self) -> None:
        self.client.logout()

        instance: Pet = G(Pet)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.delete(url)
        self.assertResponseStatus(response, 401)

        is_exists: bool = Pet.objects.filter(id=instance.id).exists()
        self.assertTrue(is_exists)

        instance.refresh_from_db()
        self.assertFalse(instance.is_removed)
