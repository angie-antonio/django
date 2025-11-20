from django.contrib import admin
from .models import Marca, Categoria, Talla, Producto, Inventario, Cliente, Pedido, DetallePedido
from .models import Producto, Talla

""" @admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'marca', 'categoria')
    search_fields = ('nombre',)
    list_filter = ('marca', 'categoria')
    prepopulated_fields = {"slug": ("nombre",)}

class InventarioInline(admin.TabularInline):
    model = Inventario
    extra = 1

@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    search_fields = ('nombre',)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    search_fields = ('nombre',)

@admin.register(Inventario)
class InventarioAdmin(admin.ModelAdmin):
    list_display = ('producto', 'cantidad')
    list_filter = ('producto',)     """


class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'disponible')
    prepopulated_fields = {"slug": ("nombre",)}
    filter_horizontal = ('tallas',)  

admin.site.register(Talla)
admin.site.register(Marca)
admin.site.register(Categoria)
admin.site.register(Producto,ProductoAdmin)
admin.site.register(Inventario)
admin.site.register(Cliente)
admin.site.register(Pedido)
admin.site.register(DetallePedido)

