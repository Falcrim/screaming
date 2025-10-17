from typing import List, Optional
from django.db import transaction
from django.db.models import Avg, Count
from .models import Calificacion
# CORREGIDO: importaciones directas sin 'apps.'
from estudiantes.models import Estudiante
from cursos.models import Curso
from .serializers import CalificacionSerializer


class CalificacionService:

    @staticmethod
    def obtener_todas_calificaciones() -> List[Calificacion]:
        """Obtiene todas las calificaciones"""
        return Calificacion.objects.select_related('estudiante', 'curso').all().order_by('-fecha_creacion')

    @staticmethod
    def obtener_calificacion_por_id(calificacion_id: int) -> Optional[Calificacion]:
        """Obtiene una calificación por su ID"""
        try:
            return Calificacion.objects.select_related('estudiante', 'curso').get(id=calificacion_id)
        except Calificacion.DoesNotExist:
            return None

    @staticmethod
    def obtener_calificaciones_estudiante(estudiante_id: int) -> List[Calificacion]:
        """Obtiene las calificaciones de un estudiante específico"""
        return Calificacion.objects.filter(estudiante_id=estudiante_id).select_related('curso').order_by(
            '-fecha_calificacion')

    @staticmethod
    def obtener_calificaciones_curso(curso_id: int) -> List[Calificacion]:
        """Obtiene las calificaciones de un curso específico"""
        return Calificacion.objects.filter(curso_id=curso_id).select_related('estudiante').order_by(
            '-fecha_calificacion')

    @staticmethod
    def obtener_promedio_estudiante(estudiante_id: int) -> Optional[float]:
        """Obtiene el promedio de calificaciones de un estudiante"""
        try:
            promedio = Calificacion.objects.filter(estudiante_id=estudiante_id).aggregate(
                promedio=Avg('nota')
            )
            return promedio['promedio']
        except Exception:
            return None

    @staticmethod
    @transaction.atomic
    def crear_calificacion(data: dict) -> Calificacion:
        """Crea una nueva calificación"""
        serializer = CalificacionSerializer(data=data)
        if serializer.is_valid():
            return serializer.save()
        raise ValueError(serializer.errors)

    @staticmethod
    @transaction.atomic
    def actualizar_calificacion(calificacion_id: int, data: dict) -> Optional[Calificacion]:
        """Actualiza una calificación existente"""
        calificacion = CalificacionService.obtener_calificacion_por_id(calificacion_id)
        if calificacion:
            serializer = CalificacionSerializer(calificacion, data=data, partial=True)
            if serializer.is_valid():
                return serializer.save()
            raise ValueError(serializer.errors)
        return None

    @staticmethod
    @transaction.atomic
    def eliminar_calificacion(calificacion_id: int) -> bool:
        """Elimina una calificación"""
        calificacion = CalificacionService.obtener_calificacion_por_id(calificacion_id)
        if calificacion:
            calificacion.delete()
            return True
        return False