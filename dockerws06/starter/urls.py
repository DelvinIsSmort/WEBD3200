from django.urls import path
from . import views

app_name = "starter"

urlpatterns = [
    path("", views.event_list_view, name="event_list"),
    path("<int:event_id>/register/", views.register_view, name="event_register"),
    path("<int:event_id>/register/success/", views.register_success_view, name="event_register_success"),
]
