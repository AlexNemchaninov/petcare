from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.audio.models import Audio
from apps.project.models import Project
from apps.users.models import User


class UserDestroyTest(BaseApiTest):
    url_named = "api_v1:user:user-detail"

    user: User
    instance: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, role=User.ROLE.OWNER)
        self.instance: User = G(User, owner=self.user)

        self.client.force_authenticate(self.user)

    def test_succeed(self) -> None:
        url = reverse(self.url_named, args=[self.instance.id])
        response = self.client.delete(url)
        self.assertResponseStatus(response, 204)

        is_exists: bool = Audio.objects.filter(id=self.instance.id).exists()
        self.assertFalse(is_exists)

    def test_not_owner(self) -> None:
        self.instance.owner = None
        self.instance.save()

        url = reverse(self.url_named, args=[self.instance.id])
        response = self.client.delete(url)
        self.assertResponseStatus(response, 404)

        is_exists: bool = Project.objects.filter(id=self.instance.id).exists()
        self.assertTrue(is_exists)

    def test_un_auth(self) -> None:
        self.client.logout()

        url = reverse(self.url_named, args=[self.instance.id])
        response = self.client.delete(url)
        self.assertResponseStatus(response, 401)
