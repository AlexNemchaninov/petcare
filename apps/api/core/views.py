from django_essentials_kit.rest_framework.parsers import JsonMultiPartParser
from django_essentials_kit.rest_framework.views import SerializerViewSetMixin, generate_filter_parameters
from django_filters.rest_framework import DjangoFilterBackend
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status, viewsets
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.parsers import JSONParser
from rest_framework.request import Request
from rest_framework.response import Response

from django.db.models import QuerySet

from apps.core import models

from . import filters, permissions, serializers

__all__ = ["PetModelViewSet", "FeedModelViewSet", "WaterModelViewSet"]


class PetModelViewSet(SerializerViewSetMixin, viewsets.ModelViewSet):
    permission_classes = [permissions.PetPermission]
    serializer_class_map = {
        "create": serializers.PetCreateSerializer,
        "list": serializers.PetListRetrieveSerializer,
        "retrieve": serializers.PetListRetrieveSerializer,
        "update": serializers.PetUpdateSerializer,
        "partial_update": serializers.PetUpdateSerializer,
    }
    parser_classes = [JsonMultiPartParser, JSONParser]
    filterset_class = filters.PetFilter
    search_fields = ["name"]
    ordering_fields = ["kind", "sex", "weight", "created", "updated"]
    filter_backends = [OrderingFilter, SearchFilter, DjangoFilterBackend]

    def get_queryset(self) -> QuerySet[models.Pet]:
        return models.Pet.objects.filter(user=self.request.user, is_removed=False)

    @swagger_auto_schema(
        body=serializers.PetCreateSerializer(),
        responses={status.HTTP_201_CREATED: serializers.PetListRetrieveSerializer()},
    )
    def create(self, request: Request, *args, **kwargs) -> Response:
        serializer: serializers.PetCreateSerializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        instance: models.Pet = self.perform_create(serializer)

        serializer: serializers.PetListRetrieveSerializer = serializers.PetListRetrieveSerializer(instance=instance)
        headers = self.get_success_headers(serializer.data)

        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def perform_create(self, serializer: serializers.PetCreateSerializer) -> models.Pet:
        instance: models.Pet = serializer.save(user=self.request.user)

        return instance

    @swagger_auto_schema(
        responses={status.HTTP_200_OK: serializers.PetListRetrieveSerializer()},
        manual_parameters=generate_filter_parameters(filterset_class, ordering_fields),
    )
    def list(self, request: Request, *args, **kwargs) -> Response:
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(responses={status.HTTP_200_OK: serializers.PetListRetrieveSerializer()})
    def retrieve(self, request: Request, *args, **kwargs) -> Response:
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        body=serializers.PetUpdateSerializer(), responses={status.HTTP_200_OK: serializers.PetUpdateSerializer()}
    )
    def update(self, request: Request, *args, **kwargs) -> Response:
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        body=serializers.PetUpdateSerializer(), responses={status.HTTP_200_OK: serializers.PetUpdateSerializer()}
    )
    def partial_update(self, request: Request, *args, **kwargs) -> Response:
        return super().partial_update(request, *args, **kwargs)

    def perform_destroy(self, instance: models.Pet) -> None:
        instance.is_removed = True
        instance.save(update_fields=["is_removed"])


class FeedModelViewSet(SerializerViewSetMixin, viewsets.ModelViewSet):
    permission_classes = [permissions.FeedPermission]
    serializer_class_map = {
        "create": serializers.FeedCreateSerializer,
        "list": serializers.FeedListRetrieveSerializer,
        "retrieve": serializers.FeedListRetrieveSerializer,
        "update": serializers.FeedUpdateSerializer,
        "partial_update": serializers.FeedUpdateSerializer,
    }
    filterset_class = filters.FeedFilter
    search_fields = ["name"]
    ordering_fields = ["pet", "kind", "grams", "calories", "created", "updated"]
    filter_backends = [OrderingFilter, SearchFilter, DjangoFilterBackend]

    def get_queryset(self) -> QuerySet[models.Feed]:
        return models.Feed.objects.filter(pet__user=self.request.user, pet__is_removed=False)

    @swagger_auto_schema(
        body=serializers.FeedCreateSerializer(),
        responses={status.HTTP_201_CREATED: serializers.FeedListRetrieveSerializer()},
    )
    def create(self, request: Request, *args, **kwargs) -> Response:
        serializer: serializers.FeedCreateSerializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        instance: models.Feed = self.perform_create(serializer)

        serializer: serializers.FeedListRetrieveSerializer = serializers.FeedListRetrieveSerializer(instance=instance)
        headers = self.get_success_headers(serializer.data)

        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    @swagger_auto_schema(
        responses={status.HTTP_200_OK: serializers.FeedListRetrieveSerializer()},
        manual_parameters=generate_filter_parameters(filterset_class, ordering_fields),
    )
    def list(self, request: Request, *args, **kwargs) -> Response:
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(responses={status.HTTP_200_OK: serializers.FeedListRetrieveSerializer()})
    def retrieve(self, request: Request, *args, **kwargs) -> Response:
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        body=serializers.FeedUpdateSerializer(), responses={status.HTTP_200_OK: serializers.FeedUpdateSerializer()}
    )
    def update(self, request: Request, *args, **kwargs) -> Response:
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        body=serializers.FeedUpdateSerializer(), responses={status.HTTP_200_OK: serializers.FeedUpdateSerializer()}
    )
    def partial_update(self, request: Request, *args, **kwargs) -> Response:
        return super().partial_update(request, *args, **kwargs)


class WaterModelViewSet(SerializerViewSetMixin, viewsets.ModelViewSet):
    permission_classes = [permissions.WaterPermission]
    serializer_class_map = {
        "create": serializers.WaterCreateSerializer,
        "list": serializers.WaterListRetrieveSerializer,
        "retrieve": serializers.WaterListRetrieveSerializer,
        "update": serializers.WaterUpdateSerializer,
        "partial_update": serializers.WaterUpdateSerializer,
    }
    filterset_class = filters.WaterFilter
    search_fields = ["name"]
    ordering_fields = ["pet", "milliliters", "created", "updated"]
    filter_backends = [OrderingFilter, SearchFilter, DjangoFilterBackend]

    def get_queryset(self) -> QuerySet[models.Water]:
        return models.Water.objects.filter(pet__user=self.request.user, pet__is_removed=False)

    @swagger_auto_schema(
        body=serializers.WaterCreateSerializer(),
        responses={status.HTTP_201_CREATED: serializers.WaterListRetrieveSerializer()},
    )
    def create(self, request: Request, *args, **kwargs) -> Response:
        serializer: serializers.WaterCreateSerializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        instance: models.Water = self.perform_create(serializer)

        serializer: serializers.WaterListRetrieveSerializer = serializers.WaterListRetrieveSerializer(instance=instance)
        headers = self.get_success_headers(serializer.data)

        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    @swagger_auto_schema(
        responses={status.HTTP_200_OK: serializers.WaterListRetrieveSerializer()},
        manual_parameters=generate_filter_parameters(filterset_class, ordering_fields),
    )
    def list(self, request: Request, *args, **kwargs) -> Response:
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(responses={status.HTTP_200_OK: serializers.WaterListRetrieveSerializer()})
    def retrieve(self, request: Request, *args, **kwargs) -> Response:
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(
        body=serializers.WaterUpdateSerializer(), responses={status.HTTP_200_OK: serializers.WaterUpdateSerializer()}
    )
    def update(self, request: Request, *args, **kwargs) -> Response:
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(
        body=serializers.WaterUpdateSerializer(), responses={status.HTTP_200_OK: serializers.WaterUpdateSerializer()}
    )
    def partial_update(self, request: Request, *args, **kwargs) -> Response:
        return super().partial_update(request, *args, **kwargs)
