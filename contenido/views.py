from .serializers import ContenidoSerializer
from .models import Contenido
from rest_framework import permissions, viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.db.models import Q

# Create your views here.


class ContenidoView(viewsets.ModelViewSet):
    serializer_class = ContenidoSerializer

    def get_queryset(self):
        queryset = Contenido.objects.all().order_by("-fecha")
        seccion = self.request.query_params.get('seccion')

        if seccion:
            queryset = queryset.filter(seccion__name=seccion)

        return queryset


@api_view(['GET'])
def buscar_contenido(request):
    query = request.GET.get('q', '')
    if query:
        # Cambiamos 'titulo' y 'contenido' para que coincidan con tu modelo
        resultados = Contenido.objects.filter(
            Q(titulo__icontains=query) | Q(contenido__icontains=query)
        )
    else:
        resultados = Contenido.objects.none()

    serializer = ContenidoSerializer(resultados, many=True)
    return Response(serializer.data)
