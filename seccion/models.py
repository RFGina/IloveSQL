from django.db import models


class Seccion(models.Model):
    name = models.CharField(max_length=30)

    class Meta:
        verbose_name = "Secciónes"
        verbose_name_plural = "Todas las secciones"

    def __str__(self):
        return self.name
