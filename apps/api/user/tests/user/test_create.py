from django_dynamic_fixture import G

from django.urls import reverse

from apps.api.base_test import BaseApiTest
from apps.project.models import Project
from apps.users.models import User


class UserCreateTest(BaseApiTest):
    url: str
    post_data = {"email": "user@gmail.com", "fullname": "John"}

    def setUp(self) -> None:
        super().setUp()

        self.url = reverse("api_v1:user:user-list")

    def test_success(self) -> None:
        user: User = G(User, is_active=True, role=User.ROLE.OWNER)

        self.client.force_authenticate(user)

        response = self.client.post(self.url, self.post_data)
        self.assertEqual(response.status_code, 201)

        count: int = User.objects.count()
        self.assertEqual(count, 2)

        instance: User = User.objects.get(email=self.post_data["email"])
        self.assertEqual(instance.fullname, self.post_data["fullname"])
        self.assertEqual(instance.owner, user)
        self.assertEqual(instance.role, User.ROLE.USER)
        self.assertEqual(instance.status, User.STATUS.IS_ACTIVE)

    def test_not_admin(self) -> None:
        user: User = G(User, is_active=True, role=User.ROLE.USER)

        self.client.force_authenticate(user)

        response = self.client.post(self.url, self.post_data)
        self.assertEqual(response.status_code, 403)

        count: int = User.objects.count()
        self.assertEqual(count, 1)

    def test_already_exists(self) -> None:
        owner: User = G(User, is_active=True, role=User.ROLE.OWNER)
        user: User = G(User, is_active=True, role=User.ROLE.OWNER, owner=None)

        project: Project = G(Project, user=user)

        self.client.force_authenticate(owner)

        post_data: dict = self.post_data.copy()
        post_data["email"] = user.email

        response = self.client.post(self.url, post_data)
        self.assertEqual(response.status_code, 201)

        user.refresh_from_db()
        self.assertEqual(user.role, User.ROLE.USER)
        self.assertIsNotNone(user.owner)
        self.assertEqual(user.owner.pk, owner.pk)

        project.refresh_from_db()
        self.assertEqual(project.user.pk, owner.pk)

    def test_un_auth(self) -> None:
        response = self.client.post(self.url, self.post_data)
        self.assertEqual(response.status_code, 401)

        count: int = User.objects.count()
        self.assertEqual(count, 0)
