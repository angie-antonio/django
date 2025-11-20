from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalogo.urls')),
    path('opiniones/', include('opiniones.urls')),
    path("pedido/", include("pedido.urls")),


]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

handler404 = 'catalogo.views.custom_404'
