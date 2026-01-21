from rest_framework.routers import DefaultRouter

from . import views

router_report = DefaultRouter()
router_report.register("pet", views.PetModelViewSet, basename="pet")
router_report.register("feed", views.FeedModelViewSet, basename="feed")
router_report.register("water", views.WaterModelViewSet, basename="water")

urlpatterns = router_report.urls + []
