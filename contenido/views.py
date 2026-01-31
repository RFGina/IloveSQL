from .serializers import ContenidoSerializer
from .models import Contenido
from rest_framework import permissions, viewsets

# Create your views here.


class ContenidoView(viewsets.ModelViewSet):
    serializer_class = ContenidoSerializer

    def get_queryset(self):
        queryset = Contenido.objects.all().order_by("-fecha")
        seccion = self.request.query_params.get('seccion')

        if seccion:
            queryset = queryset.filter(seccion__name=seccion)

        return queryset
