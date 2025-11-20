from django.urls import path
from . import views

app_name = 'opiniones'

urlpatterns = [
    path('', views.lista_opiniones, name='lista_opiniones'),
    path('nueva/', views.crear_opinion, name='crear_opinion'),
    
]