from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalogo.urls', namespace='catalogo')),
]

handler404 = 'catalogo.views.custom_404'
