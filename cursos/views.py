from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import CursoService
from .serializers import CursoSerializer


@api_view(['GET', 'POST'])
def curso_lista(request):
    """Vista para listar y crear cursos"""

    if request.method == 'GET':
        try:
            cursos = CursoService.obtener_todos_cursos()
            serializer = CursoSerializer(cursos, many=True)
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Cursos obtenidos correctamente'
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    elif request.method == 'POST':
        try:
            curso = CursoService.crear_curso(request.data)
            serializer = CursoSerializer(curso)
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Curso creado correctamente'
            }, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def curso_detalle(request, curso_id):
    """Vista para obtener, actualizar y eliminar un curso específico"""

    if request.method == 'GET':
        curso = CursoService.obtener_curso_por_id(curso_id)
        if curso:
            serializer = CursoSerializer(curso)
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Curso obtenido correctamente'
            })
        return Response({
            'success': False,
            'error': 'Curso no encontrado'
        }, status=status.HTTP_404_NOT_FOUND)

    elif request.method == 'PUT':
        try:
            curso = CursoService.actualizar_curso(curso_id, request.data)
            if curso:
                serializer = CursoSerializer(curso)
                return Response({
                    'success': True,
                    'data': serializer.data,
                    'message': 'Curso actualizado correctamente'
                })
            return Response({
                'success': False,
                'error': 'Curso no encontrado'
            }, status=status.HTTP_404_NOT_FOUND)
        except ValueError as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        eliminado = CursoService.eliminar_curso(curso_id)
        if eliminado:
            return Response({
                'success': True,
                'message': 'Curso eliminado correctamente'
            }, status=status.HTTP_204_NO_CONTENT)
        return Response({
            'success': False,
            'error': 'Curso no encontrado'
        }, status=status.HTTP_404_NOT_FOUND)
