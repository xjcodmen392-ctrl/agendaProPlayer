from django.db import models

# Create your models here.
class Tarea(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.CharField(max_length=400)
    a_que = models.CharField(max_length=100)
    fecha_plazo = models.DateField()
    dias_restantes = models.IntegerField(null=True, blank=True)
    completada = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nombre}"