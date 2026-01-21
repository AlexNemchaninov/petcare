from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.api.core.serializers import FeedCreateSerializer
from apps.core.models import Feed, Pet
from apps.users.models import User


class FeedCreateTest(BaseApiTest):
    url: str
    url_named = "api_v1:core:feed-list"

    post_data = {
        "pet": None,
        "name": "Name",
        "kind": Feed.KIND.DRY.value,
        "grams": 100,
        "calories": 350,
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

        count: int = Feed.objects.count()
        self.assertEquals(count, 1)

        feed: Feed = Feed.objects.first()
        self.assertEquals(feed.pet.pk, pet.pk)
        self.assertEquals(feed.name, self.post_data["name"])
        self.assertEquals(feed.kind, self.post_data["kind"])
        self.assertEquals(feed.grams, self.post_data["grams"])
        self.assertEquals(feed.calories, self.post_data["calories"])

    def test_alien_pet(self) -> None:
        pet: Pet = G(Pet)

        post_data = self.post_data.copy()
        post_data["pet"] = str(pet.id)

        response = self.client.post(self.url, data=post_data)
        self.assertResponseStatus(response, 400)

        data: dict = response.json()
        self.assertDictEqual(data, {"pet": [FeedCreateSerializer.custom_error_messages["alien_pet_id"]]})

        count: int = Feed.objects.count()
        self.assertEquals(count, 0)

    def test_not_active(self) -> None:
        self.user.is_active = False
        self.user.save(update_fields=["is_active"])

        response = self.client.post(self.url, data=self.post_data)
        self.assertResponseStatus(response, 403)

        count: int = Feed.objects.count()
        self.assertEquals(count, 0)

    def test_un_auth(self) -> None:
        self.client.logout()

        response = self.client.post(self.url, data=self.post_data)
        self.assertResponseStatus(response, 401)

        count: int = Feed.objects.count()
        self.assertEquals(count, 0)
