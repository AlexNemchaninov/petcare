from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.user.serializers import UserProfileSerializer
from apps.users.models import User


class UserProfileTest(BaseApiTest):
    url_named = "api_v1:user:profile"
    url: str

    def setUp(self) -> None:
        super().setUp()

        self.url = reverse(self.url_named)

    def test_success(self) -> None:
        instance: User = G(User, is_active=True, role=User.ROLE.OWNER)

        self.client.force_authenticate(instance)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

        self.assertRetrieveInResponse(UserProfileSerializer, instance, response, instance)

    def test_un_auth(self) -> None:
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 401)
