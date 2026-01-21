from django_dynamic_fixture import G

from django.db.models import QuerySet
from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.core.serializers import PetListRetrieveSerializer
from apps.core.models import Pet
from apps.users.models import User


class PetListTest(BaseApiTest):
    url: str
    url_named = "api_v1:core:pet-list"

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

        self.url = reverse(self.url_named)

    def test_succeed(self) -> None:
        G(Pet)
        G(Pet, user=self.user)
        G(Pet, user=self.user, is_removed=True)

        response = self.client.get(self.url)
        self.assertResponseStatus(response, 200)

        queryset: QuerySet[Pet] = Pet.objects.filter(user=self.user, is_removed=False)
        self.assertListInResponse(PetListRetrieveSerializer, queryset, response, self.user)

    def test_is_not_active(self) -> None:
        self.user.is_active = False
        self.user.save(update_fields=["is_active"])

        response = self.client.get(self.url)
        self.assertResponseStatus(response, 403)

    def test_un_auth(self) -> None:
        self.client.logout()

        response = self.client.get(self.url)
        self.assertResponseStatus(response, 401)
