from django import forms
from .models import Producto, Inventario

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'marca', 'categoria', 'precio', 'slug']

class InventarioForm(forms.ModelForm):
    class Meta:
        model = Inventario
        fields = ['producto', 'talla', 'cantidad']

class PedidoForm(forms.Form):
    nombre = forms.CharField(max_length=100, label='Tu nombre')
    producto = forms.CharField(max_length=100, label='Producto deseado')
    cantidad = forms.IntegerField(min_value=1, label='Cantidad')