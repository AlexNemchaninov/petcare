from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.user.serializers import UserListRetrieveSerializer
from apps.users.models import User


class UserRetrieveTest(BaseApiTest):
    url_named = "api_v1:user:user-detail"

    def test_success(self) -> None:
        user: User = G(User, is_active=True, role=User.ROLE.OWNER)
        instance: User = G(User, owner=user)

        self.client.force_authenticate(user)
        url = reverse(self.url_named, args=[instance.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

        self.assertRetrieveInResponse(UserListRetrieveSerializer, instance, response, user)

    def test_not_admin(self) -> None:
        user: User = G(User, is_active=True, role=User.ROLE.USER)

        self.client.force_authenticate(user)
        url = reverse(self.url_named, args=[user.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 403)

    def test_not_owner(self) -> None:
        user: User = G(User, is_active=True, role=User.ROLE.USER)
        instance: User = G(User)

        self.client.force_authenticate(user)
        url = reverse(self.url_named, args=[instance.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 403)

    def test_un_auth(self) -> None:
        instance: User = G(User)

        url = reverse(self.url_named, args=[instance.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 401)
