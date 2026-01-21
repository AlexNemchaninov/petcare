from rest_framework.routers import DefaultRouter

from django.urls import path

from . import views

router_report = DefaultRouter()
router_report.register("user", views.UserModelViewSet, basename="user")

urlpatterns = router_report.urls + [
    path("profile/", views.UserProfileView.as_view(), name="profile"),
    path("sign-in/", views.SignInView.as_view(), name="sign-in"),
    path("sign-out/", views.SignOutView.as_view(), name="sign-in"),
]
