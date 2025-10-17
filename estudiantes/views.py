from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import EstudianteService
from .serializers import EstudianteSerializer


@api_view(['GET', 'POST'])
def estudiante_lista(request):
    """Vista para listar y crear estudiantes"""

    if request.method == 'GET':
        try:
            estudiantes = EstudianteService.obtener_todos_estudiantes()
            serializer = EstudianteSerializer(estudiantes, many=True)
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Estudiantes obtenidos correctamente'
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    elif request.method == 'POST':
        try:
            estudiante = EstudianteService.crear_estudiante(request.data)
            serializer = EstudianteSerializer(estudiante)
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Estudiante creado correctamente'
            }, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def estudiante_detalle(request, estudiante_id):
    """Vista para obtener, actualizar y eliminar un estudiante específico"""

    if request.method == 'GET':
        estudiante = EstudianteService.obtener_estudiante_por_id(estudiante_id)
        if estudiante:
            serializer = EstudianteSerializer(estudiante)
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Estudiante obtenido correctamente'
            })
        return Response({
            'success': False,
            'error': 'Estudiante no encontrado'
        }, status=status.HTTP_404_NOT_FOUND)

    elif request.method == 'PUT':
        try:
            estudiante = EstudianteService.actualizar_estudiante(estudiante_id, request.data)
            if estudiante:
                serializer = EstudianteSerializer(estudiante)
                return Response({
                    'success': True,
                    'data': serializer.data,
                    'message': 'Estudiante actualizado correctamente'
                })
            return Response({
                'success': False,
                'error': 'Estudiante no encontrado'
            }, status=status.HTTP_404_NOT_FOUND)
        except ValueError as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        eliminado = EstudianteService.eliminar_estudiante(estudiante_id)
        if eliminado:
            return Response({
                'success': True,
                'message': 'Estudiante eliminado correctamente'
            }, status=status.HTTP_204_NO_CONTENT)
        return Response({
            'success': False,
            'error': 'Estudiante no encontrado'
        }, status=status.HTTP_404_NOT_FOUND)
