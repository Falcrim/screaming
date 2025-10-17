from django.db import models
from estudiantes.models import Estudiante
from cursos.models import Curso

class Calificacion(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name='calificaciones')
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='calificaciones')
    nota = models.DecimalField(max_digits=4, decimal_places=2)
    fecha_calificacion = models.DateField()
    observaciones = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'calificaciones'
        verbose_name = 'Calificación'
        verbose_name_plural = 'Calificaciones'
        unique_together = ['estudiante', 'curso']

    def __str__(self):
        return f"{self.estudiante} - {self.curso}: {self.nota}"