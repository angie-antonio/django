from django.db import models
from django.urls import reverse

class Marca(models.Model):
    nombre = models.CharField(max_length=80, unique=True)

    def __str__(self):
        return self.nombre


class Categoria(models.Model):
    nombre = models.CharField(max_length=80, unique=True)

    def __str__(self):
        return self.nombre


class Talla(models.Model):
    nombre = models.CharField(max_length=10) 

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    marca = models.ForeignKey(Marca, on_delete=models.PROTECT, related_name='productos')
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='productos')
    precio = models.DecimalField(max_digits=15, decimal_places=2)
    slug = models.SlugField(max_length=160, unique=True)
    disponible = models.BooleanField(default=True)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    tallas = models.ManyToManyField(Talla, blank=True)

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        return reverse('catalogo:producto_detail', args=[self.slug])


class Inventario(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='inventarios')
    talla = models.ForeignKey(Talla, on_delete=models.CASCADE)
    sku = models.CharField(max_length=50, blank=True)
    cantidad = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('producto', 'talla')

    def __str__(self):
        return f"{self.producto.nombre} ({self.talla.nombre}) - {self.cantidad} disponibles"

   

class Cliente(models.Model):
    nombre_usuario = models.SlugField(max_length=30, unique=True)
    nombre_completo = models.CharField(max_length=120)
    correo = models.EmailField()

    def __str__(self):
        return self.nombre_completo


class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='pedidos')
    creado_en = models.DateTimeField(auto_now_add=True)
    pagado = models.BooleanField(default=False)

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente.nombre_completo}"


class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='items')
    inventario = models.ForeignKey(Inventario, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.inventario.producto.nombre} x{self.cantidad}"
