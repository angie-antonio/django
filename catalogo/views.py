from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseNotFound
from .models import Producto, Inventario
from .forms import ProductoForm, InventarioForm
from .forms import PedidoForm
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy

def tienda(request):
    productos = Producto.objects.all()
    return render(request, 'catalogo/tienda.html', {'producto': productos}) 

def producto_lista(request):
    productos = Producto.objects.all()
    return render(request, 'catalogo/product_list.html', {'productos': productos})


def producto_detalle(request, slug):
    producto = get_object_or_404(Producto, slug=slug)
    tallas = producto.tallas.all()  
    return render(request, 'catalogo/product_detail.html', {
        'producto': producto,
        'tallas': tallas
    })

def producto_crear(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('catalogo:producto_lista')
    else:
        form = ProductoForm()
    return render(request, 'catalogo/product_form.html', {'form': form})

def inventario_actualizar(request, producto_id):
    inventarios = Inventario.objects.filter(producto_id=producto_id)
    if request.method == 'POST':
        for inv in inventarios:
            cantidad = request.POST.get(f'cantidad_{inv.id}')
            inv.cantidad = int(cantidad)
            inv.save()
        return redirect('catalogo:producto_lista')
    return render(request, 'catalogo/inventory_form.html', {'inventarios': inventarios})

def custom_404(request, exception):
    return render(request, '404.html', status=404)

def hacer_pedido(request):
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data['nombre']
            producto = form.cleaned_data['producto']
            cantidad = form.cleaned_data['cantidad']
            
            return render(request, 'catalogo/pedido_exitoso.html', {'nombre': nombre})
    else:
        form = PedidoForm()

    return render(request, 'catalogo/pedido.html', {'form': form})





class ProductoListView(ListView):
    model = Producto
    template_name = 'catalogo/product_list.html'
    context_object_name = 'productos'


class ProductoDetailView(DetailView):
    model = Producto
    template_name = 'catalogo/product_detail.html'
    context_object_name = 'producto'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'


class ProductoCreateView(CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'catalogo/product_form.html'
    success_url = reverse_lazy('catalogo:producto_lista')
