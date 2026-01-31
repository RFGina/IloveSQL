from django.db import models
from seccion.models import Seccion


class Contenido(models.Model):
    titulo = models.CharField(max_length=50)
    seccion = models.ForeignKey(Seccion, on_delete=models.CASCADE)
    fecha = models.DateField(auto_now_add=True)
    contenido = models.TextField()

    class Meta:
        ordering = ['-fecha']

    def __str__(self):
        return f"{self.titulo} - {self.seccion.name}"
