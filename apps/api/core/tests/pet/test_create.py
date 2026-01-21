from datetime import date

from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.core.models import Pet
from apps.users.models import User


class PetCreateTest(BaseApiTest):
    url: str
    post_data = {
        "kind": Pet.KIND.CAT.value,
        "avatar": BaseApiTest.get_image(),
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

        self.url = reverse("api_v1:core:pet-list")
        self.client.force_authenticate(self.user)

    def test_succeed(self) -> None:
        post_data = self.post_data.copy()

        response = self.client.post(self.url, data=post_data, format="multipart")
        self.assertResponseStatus(response, 201)

        count: int = Pet.objects.count()
        self.assertEquals(count, 1)

        project: Pet = Pet.objects.first()
        self.assertEquals(project.user.pk, self.user.pk)
        self.assertEquals(project.kind, self.post_data["kind"])
        # avatar
        self.assertEquals(project.name, self.post_data["name"])
        self.assertEquals(project.sex, self.post_data["sex"])
        self.assertEquals(project.dob, date(2020, 10, 20))
        self.assertEquals(project.weight, self.post_data["weight"])
        self.assertEquals(project.breed, self.post_data["breed"])
        self.assertEquals(project.color, self.post_data["color"])
        self.assertEquals(project.chip_id, self.post_data["chip_id"])
        self.assertEquals(project.notes, self.post_data["notes"])
        self.assertFalse(project.is_removed)

    def test_not_active(self) -> None:
        self.user.is_active = False
        self.user.save(update_fields=["is_active"])

        response = self.client.post(self.url, data=self.post_data, format="multipart")
        self.assertResponseStatus(response, 403)

        count: int = Pet.objects.count()
        self.assertEquals(count, 0)

    def test_un_auth(self) -> None:
        self.client.logout()

        response = self.client.post(self.url, data=self.post_data, format="multipart")
        self.assertResponseStatus(response, 401)

        count: int = Pet.objects.count()
        self.assertEquals(count, 0)
