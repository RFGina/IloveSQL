from django.urls import path, include
from rest_framework import routers
from .views import ContenidoView
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register('contenido', ContenidoView, basename='contenido')

urlpatterns = [
    path('', include(router.urls)),
]
