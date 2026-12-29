from django.urls import re_path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import MeView, RegisterView

urlpatterns = [
    re_path(r"^register/?$", RegisterView.as_view()),
    re_path(r"^login/?$", TokenObtainPairView.as_view()),
    re_path(r"^refresh/?$", TokenRefreshView.as_view()),
    re_path(r"^me/?$", MeView.as_view()),
]