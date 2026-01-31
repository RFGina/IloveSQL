from rest_framework import serializers
from .models import Contenido


class ContenidoSerializer(serializers.ModelSerializer):
    seccion = serializers.ReadOnlyField(source='seccion.name')

    class Meta:
        model = Contenido
        fields = ["titulo", "seccion", "contenido"]
