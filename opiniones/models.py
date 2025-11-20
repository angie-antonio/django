from django.db import models
from catalogo.models import Producto

class Opinion(models.Model):
    producto = models.ForeignKey (Producto, on_delete=models.CASCADE, related_name='opiniones')
    nombre_cliente = models.CharField(max_length=100)
    experiencia_cliente = models.TextField()
    calidad_producto = models.IntegerField(choices=[(i, str(i)) for i in range(1, 11)])
    opinion_producto = models.BooleanField(default=True)

    calificacion_datos = models.IntegerField(choices=[(i, str(i)) for i in range(1, 11)])

    def __str__(self):
        return f"{self.nombre_cliente} - {self.calificacion_datos}/10"


