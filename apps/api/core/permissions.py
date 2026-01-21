from rest_framework import permissions
from rest_framework.request import Request

from apps.core import models

__all__ = ["PetPermission", "FeedPermission", "WaterPermission"]


class PetPermission(permissions.IsAuthenticated):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_active

    def has_object_permission(self, request: Request, view, obj: models.Pet) -> bool:
        return request.user and request.user.is_authenticated and request.user.is_active and obj.user == request.user


class FeedPermission(permissions.IsAuthenticated):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_active

    def has_object_permission(self, request: Request, view, obj: models.Feed) -> bool:
        return (
            request.user and request.user.is_authenticated and request.user.is_active and obj.pet.user == request.user
        )


class WaterPermission(permissions.IsAuthenticated):
    def has_permission(self, request, view):
        return request.user and request.user and request.user.is_authenticated and request.user.is_active

    def has_object_permission(self, request: Request, view, obj: models.Water) -> bool:
        return (
            request.user and request.user.is_authenticated and request.user.is_active and obj.pet.user == request.user
        )
