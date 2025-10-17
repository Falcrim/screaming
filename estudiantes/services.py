from typing import List, Optional
from django.db import transaction
from .models import Estudiante
from .serializers import EstudianteSerializer


class EstudianteService:

    @staticmethod
    def obtener_todos_estudiantes() -> List[Estudiante]:
        """Obtiene todos los estudiantes"""
        return Estudiante.objects.all().order_by('-fecha_creacion')

    @staticmethod
    def obtener_estudiante_por_id(estudiante_id: int) -> Optional[Estudiante]:
        """Obtiene un estudiante por su ID"""
        try:
            return Estudiante.objects.get(id=estudiante_id)
        except Estudiante.DoesNotExist:
            return None

    @staticmethod
    @transaction.atomic
    def crear_estudiante(data: dict) -> Estudiante:
        """Crea un nuevo estudiante"""
        serializer = EstudianteSerializer(data=data)
        if serializer.is_valid():
            return serializer.save()
        raise ValueError(serializer.errors)

    @staticmethod
    @transaction.atomic
    def actualizar_estudiante(estudiante_id: int, data: dict) -> Optional[Estudiante]:
        """Actualiza un estudiante existente"""
        estudiante = EstudianteService.obtener_estudiante_por_id(estudiante_id)
        if estudiante:
            serializer = EstudianteSerializer(estudiante, data=data, partial=True)
            if serializer.is_valid():
                return serializer.save()
            raise ValueError(serializer.errors)
        return None

    @staticmethod
    @transaction.atomic
    def eliminar_estudiante(estudiante_id: int) -> bool:
        """Elimina un estudiante"""
        estudiante = EstudianteService.obtener_estudiante_por_id(estudiante_id)
        if estudiante:
            estudiante.delete()
            return True
        return False