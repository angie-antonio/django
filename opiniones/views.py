from django.shortcuts import render, redirect
from .forms import OpinionForm
from .models import Opinion
from django.shortcuts import render, get_object_or_404
from catalogo.models import Producto

def crear_opinion(request):
    if request.method == 'POST':
        form = OpinionForm(request.POST)
        if form.is_valid():
            form.save()  
            return redirect('opiniones:lista_opiniones')
    else:
        form = OpinionForm()
    return render(request, 'opiniones/crear_opinion.html', {'form': form})

def lista_opiniones(request):
    opiniones = Opinion.objects.all()
    return render(request, 'opiniones/lista_opiniones.html', {'opiniones': opiniones})


