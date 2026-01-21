from django_dynamic_fixture import G

from django.db.models import QuerySet
from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.core.serializers import WaterListRetrieveSerializer
from apps.core.models import Pet, Water
from apps.users.models import User


class WaterListTest(BaseApiTest):
    url: str
    url_named = "api_v1:core:water-list"

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

        self.url = reverse(self.url_named)

    def test_succeed(self) -> None:
        alien_pet: Pet = G(Pet)
        G(Water, pet=alien_pet)

        user_pet: Pet = G(Pet, user=self.user)
        G(Water, pet=user_pet)

        removed_pet: Pet = G(Pet, user=self.user, is_removed=True)
        G(Water, pet=removed_pet)

        response = self.client.get(self.url)
        self.assertResponseStatus(response, 200)

        queryset: QuerySet[Water] = Water.objects.filter(pet__user=self.user, pet__is_removed=False)
        self.assertListInResponse(WaterListRetrieveSerializer, queryset, response, self.user)

    def test_is_not_active(self) -> None:
        self.user.is_active = False
        self.user.save(update_fields=["is_active"])

        response = self.client.get(self.url)
        self.assertResponseStatus(response, 403)

    def test_un_auth(self) -> None:
        self.client.logout()

        response = self.client.get(self.url)
        self.assertResponseStatus(response, 401)
