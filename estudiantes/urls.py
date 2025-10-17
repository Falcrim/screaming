from django.urls import path
from . import views

urlpatterns = [
    path('', views.estudiante_lista, name='estudiante-lista'),
    path('<int:estudiante_id>/', views.estudiante_detalle, name='estudiante-detalle'),
]