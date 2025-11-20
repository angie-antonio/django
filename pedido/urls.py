from django.urls import path
from .views import crear_pedido, detalle_pedido

urlpatterns = [
    path("crear/", crear_pedido, name="crear_pedido"),
    path("<int:pedido_id>/", detalle_pedido, name="detalle_pedido"),
]
