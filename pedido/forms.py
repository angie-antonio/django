from django import forms
from .models import Pedido, DetallePedido
from clientes.models import Cliente
from catalogo.models import Producto 

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['cliente', 'pagado']

class DetallePedidoForm(forms.ModelForm):
    class Meta:
        model = DetallePedido
        fields = ['producto', 'cantidad', 'precio']
