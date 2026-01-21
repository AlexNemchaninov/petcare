from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.user.serializers import UserListRetrieveSerializer
from apps.users.models import User


class UserListTest(BaseApiTest):
    def test_success(self) -> None:
        user: User = G(User, is_active=True, role=User.ROLE.OWNER)
        G(User)
        G(User, owner=user)

        self.client.force_authenticate(user)
        url = reverse("api_v1:user:user-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

        self.assertListInResponse(UserListRetrieveSerializer, User.objects.filter(owner=user), response, user)

    def test_not_admin(self) -> None:
        user: User = G(User, is_active=True, role=User.ROLE.USER)

        self.client.force_authenticate(user)
        url = reverse("api_v1:user:user-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 403)

    def test_un_auth(self) -> None:
        url = reverse("api_v1:user:user-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 401)
