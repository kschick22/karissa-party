from django.urls import path
from . import views

urlpatterns = [
    path("", views.scoreboard, name="scoreboard"),
    path("control/", views.control_panel, name="control_panel"),
]
