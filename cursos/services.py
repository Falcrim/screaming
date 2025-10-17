from typing import List, Optional
from django.db import transaction
from .models import Curso
from .serializers import CursoSerializer


class CursoService:

    @staticmethod
    def obtener_todos_cursos() -> List[Curso]:
        """Obtiene todos los cursos activos"""
        return Curso.objects.filter(activo=True).order_by('-fecha_creacion')

    @staticmethod
    def obtener_curso_por_id(curso_id: int) -> Optional[Curso]:
        """Obtiene un curso por su ID"""
        try:
            return Curso.objects.get(id=curso_id)
        except Curso.DoesNotExist:
            return None

    @staticmethod
    @transaction.atomic
    def crear_curso(data: dict) -> Curso:
        """Crea un nuevo curso"""
        serializer = CursoSerializer(data=data)
        if serializer.is_valid():
            return serializer.save()
        raise ValueError(serializer.errors)

    @staticmethod
    @transaction.atomic
    def actualizar_curso(curso_id: int, data: dict) -> Optional[Curso]:
        """Actualiza un curso existente"""
        curso = CursoService.obtener_curso_por_id(curso_id)
        if curso:
            serializer = CursoSerializer(curso, data=data, partial=True)
            if serializer.is_valid():
                return serializer.save()
            raise ValueError(serializer.errors)
        return None

    @staticmethod
    @transaction.atomic
    def eliminar_curso(curso_id: int) -> bool:
        """Elimina un curso (desactiva)"""
        curso = CursoService.obtener_curso_por_id(curso_id)
        if curso:
            curso.activo = False
            curso.save()
            return True
        return False