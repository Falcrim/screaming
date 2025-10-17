from rest_framework import serializers
from .models import Estudiante

class EstudianteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estudiante
        fields = '__all__'
        read_only_fields = ('fecha_creacion', 'fecha_actualizacion')

class EstudianteCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estudiante
        exclude = ('fecha_creacion', 'fecha_actualizacion')