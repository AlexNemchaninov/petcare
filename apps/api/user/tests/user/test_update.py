from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.users.models import User


class UserUpdateTest(BaseApiTest):
    url_named = "api_v1:user:user-detail"
    patch_data = {"email": "user@gmail.com", "first_name": "John", "last_name": "Smitt"}

    user: User
    instance: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, role=User.ROLE.OWNER)
        self.instance: User = G(User, role=User.ROLE.OWNER, owner=self.user)

        self.client.force_authenticate(self.user)

    def test_succeed(self) -> None:
        url = reverse(self.url_named, args=[self.instance.id])
        response = self.client.patch(url, data=self.patch_data)
        self.assertResponseStatus(response, 200)

        self.instance.refresh_from_db()

        self.assertEquals(self.instance.first_name, self.patch_data["first_name"])
        self.assertEquals(self.instance.last_name, self.patch_data["last_name"])
        self.assertNotEquals(self.instance.email, self.patch_data["email"])

    def test_not_owner(self) -> None:
        self.instance.owner = None
        self.instance.save()

        url = reverse(self.url_named, args=[self.instance.id])
        response = self.client.patch(url, data=self.patch_data)
        self.assertResponseStatus(response, 404)

        self.instance.refresh_from_db()

        self.assertNotEquals(self.instance.first_name, self.patch_data["first_name"])
        self.assertNotEquals(self.instance.last_name, self.patch_data["last_name"])
        self.assertNotEquals(self.instance.email, self.patch_data["email"])

    def test_un_auth(self) -> None:
        self.client.logout()

        url = reverse(self.url_named, args=[self.instance.id])
        response = self.client.patch(url, data=self.patch_data)
        self.assertResponseStatus(response, 401)

        self.instance.refresh_from_db()

        self.assertNotEquals(self.instance.first_name, self.patch_data["first_name"])
        self.assertNotEquals(self.instance.last_name, self.patch_data["last_name"])
        self.assertNotEquals(self.instance.email, self.patch_data["email"])
