from rest_framework import serializers
from .models import Curso


class CursoSerializer(serializers.ModelSerializer):
    nivel_display = serializers.CharField(source='get_nivel_display', read_only=True)

    class Meta:
        model = Curso
        fields = '__all__'
        read_only_fields = ('fecha_creacion', 'fecha_actualizacion')