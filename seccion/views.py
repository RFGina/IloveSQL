from .serializers import SeccionSerializer
from .models import Seccion
from rest_framework import permissions, viewsets
from rest_framework.response import Response

from rest_framework.decorators import api_view


@api_view(['GET'])
def get_seccion(request):
    queryset = Seccion.objects.all()
    serializer = SeccionSerializer(queryset, many=True)
    return Response(serializer.data)
