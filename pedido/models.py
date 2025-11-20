from django.db import models
from catalogo.models import Producto

class Cliente(models.Model):
    nombre = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    telefono = models.CharField(max_length=20, blank=True)
    def __str__(self): return self.nombre

class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='pedidos')
    creado_en = models.DateTimeField(auto_now_add=True)
    pagado = models.BooleanField(default=False)
    def __str__(self): return f"Pedido #{self.id} - {self.cliente.nombre}"

class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='items')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self): return f"{self.producto.nombre} x{self.cantidad}"
from django.db import models

class Opinion(models.Model):
    nombre = models.CharField(max_length=100)
    calificacion = models.IntegerField()
    recomienda = models.BooleanField()
