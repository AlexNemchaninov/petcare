from datetime import date

from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.core.serializers import PetUpdateSerializer
from apps.core.models import Pet
from apps.users.models import User


class ProjectUpdateTest(BaseApiTest):
    url_named = "api_v1:core:pet-detail"
    patch_data = {
        "kind": Pet.KIND.CAT.value,
        # "avatar": BaseApiTest.get_image(),
        "sex": Pet.SEX.MALE.value,
        "name": "Name",
        "dob": "2020-10-20",
        "weight": 5.5,
        "breed": "breed",
        "color": "color",
        "chip_id": "chip_id",
        "notes": "notes",
    }

    user: User

    def setUp(self) -> None:
        super().setUp()

        self.user: User = G(User, is_active=True)
        self.client.force_authenticate(self.user)

    def test_succeed(self) -> None:
        instance: Pet = G(Pet, user=self.user)

        url = reverse(self.url_named, args=[instance.id])
        response = self.client.patch(url, data=self.patch_data)

        self.assertResponseStatus(response, 200)

        instance.refresh_from_db()

        self.assertRetrieveInResponse(PetUpdateSerializer, instance, response, self.user)

        self.assertEquals(instance.user.pk, self.user.pk)
        self.assertEquals(instance.kind, self.patch_data["kind"])
        # avatar
        self.assertEquals(instance.name, self.patch_data["name"])
        self.assertEquals(instance.sex, self.patch_data["sex"])
        self.assertEquals(instance.dob, date(2020, 10, 20))
        self.assertEquals(instance.weight, self.patch_data["weight"])
        self.assertEquals(instance.breed, self.patch_data["breed"])
        self.assertEquals(instance.color, self.patch_data["color"])
        self.assertEquals(instance.chip_id, self.patch_data["chip_id"])
        self.assertEquals(instance.notes, self.patch_data["notes"])
        self.assertFalse(instance.is_removed)
