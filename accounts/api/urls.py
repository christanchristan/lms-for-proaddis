from django.urls import path
from . import views

app_name = "accounts-api"

urlpatterns = [
    path("", views.UserListAPIView.as_view(), name="users-api"),
    path("toggle-status/<int:user_id>/", views.toggle_status, name="toggle_status"),
      path("toggle-approval/<int:user_id>/", views.toggle_approval, name="toggle_approval"),
]
