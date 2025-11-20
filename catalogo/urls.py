from django.urls import path
from . import views

app_name = 'catalogo'

urlpatterns = [
    path('', views.producto_lista, name='producto_lista'),
    path('tienda/', views.tienda, name='tienda'),

    path('producto/nuevo/', views.producto_crear, name='producto_crear'),
    path('producto/<slug:slug>/', views.producto_detalle, name='producto_detalle'),

    path('inventario/<int:producto_id>/actualizar/', 
         views.inventario_actualizar,
         name='inventario_actualizar'),

    path('pedido/', views.hacer_pedido, name='pedido'),
    path('pedido/', views.hacer_pedido, name='hacer_pedido'),

]
