from rest_framework import serializers
from .models import Calificacion
from estudiantes.serializers import EstudianteSerializer
from cursos.serializers import CursoSerializer


class CalificacionSerializer(serializers.ModelSerializer):
    estudiante_info = EstudianteSerializer(source='estudiante', read_only=True)
    curso_info = CursoSerializer(source='curso', read_only=True)

    class Meta:
        model = Calificacion
        fields = '__all__'
        read_only_fields = ('fecha_creacion', 'fecha_actualizacion')


class CalificacionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calificacion
        exclude = ('fecha_creacion', 'fecha_actualizacion')