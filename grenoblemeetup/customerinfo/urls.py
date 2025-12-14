from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("proper_capitalisation", views.proper_capitalisation, name="proper_capitalisation"),
    path("young", views.young, name="young"),
    path("fast", views.fast, name="fast"),
    path("fast_shame", views.fast_shame, name="fast_shame"),
]