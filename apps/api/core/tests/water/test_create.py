from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.core.models import Pet, Water
from apps.users.models import User
from apps.api.core.serializers import WaterCreateSerializer


class WaterCreateTest(BaseApiTest):
    url: str
    url_named = "api_v1:core:water-list"

    post_data = {
        "pet": None,
        "milliliters": 250,
    }

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

        self.url = reverse(self.url_named)

    def test_succeed(self) -> None:
        pet: Pet = G(Pet, user=self.user)

        post_data = self.post_data.copy()
        post_data["pet"] = str(pet.id)

        response = self.client.post(self.url, data=post_data)
        self.assertResponseStatus(response, 201)

        count: int = Water.objects.count()
        self.assertEquals(count, 1)

        water: Water = Water.objects.first()
        self.assertEquals(water.pet.pk, pet.pk)
        self.assertEquals(water.milliliters, self.post_data["milliliters"])

    def test_alien_pet(self) -> None:
        pet: Pet = G(Pet)

        post_data = self.post_data.copy()
        post_data["pet"] = str(pet.id)

        response = self.client.post(self.url, data=post_data)
        self.assertResponseStatus(response, 400)

        data: dict = response.json()
        self.assertDictEqual(data, {'pet': [WaterCreateSerializer.custom_error_messages["alien_pet_id"]]})

        count: int = Water.objects.count()
        self.assertEquals(count, 0)

    def test_not_active(self) -> None:
        self.user.is_active = False
        self.user.save(update_fields=["is_active"])

        response = self.client.post(self.url, data=self.post_data)
        self.assertResponseStatus(response, 403)

        count: int = Water.objects.count()
        self.assertEquals(count, 0)

    def test_un_auth(self) -> None:
        self.client.logout()

        response = self.client.post(self.url, data=self.post_data)
        self.assertResponseStatus(response, 401)

        count: int = Water.objects.count()
        self.assertEquals(count, 0)
