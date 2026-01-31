from django.urls import path, include
from rest_framework import routers
from .views import get_seccion
from rest_framework.routers import DefaultRouter

urlpatterns = [
    path('seccion/', get_seccion, name='seccion'),
]
