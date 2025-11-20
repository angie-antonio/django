from django.shortcuts import render, redirect, get_object_or_404
from .models import Pedido, DetallePedido
from .forms import PedidoForm, DetallePedidoForm
from django.forms import inlineformset_factory

def crear_pedido(request):
    DetalleFormSet = inlineformset_factory(
        Pedido,
        DetallePedido,
        form=DetallePedidoForm,
        extra=1,
        can_delete=True
    )

    if request.method == "POST":
        pedido_form = PedidoForm(request.POST)
        formset = DetalleFormSet(request.POST)

        if pedido_form.is_valid() and formset.is_valid():
            pedido = pedido_form.save()

            formset.instance = pedido
            detalles = formset.save(commit=False)
            for detalle in detalles:
                detalle.precio = detalle.producto.precio   
                detalle.save()

            return redirect("detalle_pedido", pedido.id)

    else:
        pedido_form = PedidoForm()
        formset = DetalleFormSet()

    return render(request, "pedidos/crear_pedido.html", {
        "pedido_form": pedido_form,
        "formset": formset
    })


def detalle_pedido(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id)
    return render(request, "pedidos/detalle_pedido.html", {"pedido": pedido})
