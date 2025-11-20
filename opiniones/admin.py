from django.contrib import admin

from django.contrib import admin
from .models import Opinion


class OpinionAdmin(admin.ModelAdmin):
    list_display = ('nombre_cliente', 'producto', 'calificacion_datos', 'opinion_producto')
    list_filter = ('producto', 'opinion_producto')
    search_fields = ('nombre_cliente', 'producto__nombre')
    list_editable = ('calificacion_datos', 'opinion_producto')
    ordering = ('producto', 'nombre_cliente')


admin.site.register(Opinion, OpinionAdmin)


admin.site.site_header = "Panel de Administración Tienda Ropa Deportiva"
admin.site.site_title = "Tienda Ropa Deportiva Admin"
admin.site.index_title = "Bienvenido al Panel de Administración"
