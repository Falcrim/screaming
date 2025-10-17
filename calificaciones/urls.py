from django.urls import path
from . import views

urlpatterns = [
    path('', views.calificacion_lista, name='calificacion-lista'),
    path('<int:calificacion_id>/', views.calificacion_detalle, name='calificacion-detalle'),
    path('estudiante/<int:estudiante_id>/', views.calificaciones_estudiante, name='calificaciones-estudiante'),
    path('estudiante/<int:estudiante_id>/promedio/', views.promedio_estudiante, name='promedio-estudiante'),
]