from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import CalificacionService
from .serializers import CalificacionSerializer


@api_view(['GET', 'POST'])
def calificacion_lista(request):
    """Vista para listar y crear calificaciones"""

    if request.method == 'GET':
        try:
            calificaciones = CalificacionService.obtener_todas_calificaciones()
            serializer = CalificacionSerializer(calificaciones, many=True)
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Calificaciones obtenidas correctamente'
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    elif request.method == 'POST':
        try:
            calificacion = CalificacionService.crear_calificacion(request.data)
            serializer = CalificacionSerializer(calificacion)
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Calificación creada correctamente'
            }, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def calificacion_detalle(request, calificacion_id):
    """Vista para obtener, actualizar y eliminar una calificación específica"""

    if request.method == 'GET':
        calificacion = CalificacionService.obtener_calificacion_por_id(calificacion_id)
        if calificacion:
            serializer = CalificacionSerializer(calificacion)
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'Calificación obtenida correctamente'
            })
        return Response({
            'success': False,
            'error': 'Calificación no encontrada'
        }, status=status.HTTP_404_NOT_FOUND)

    elif request.method == 'PUT':
        try:
            calificacion = CalificacionService.actualizar_calificacion(calificacion_id, request.data)
            if calificacion:
                serializer = CalificacionSerializer(calificacion)
                return Response({
                    'success': True,
                    'data': serializer.data,
                    'message': 'Calificación actualizada correctamente'
                })
            return Response({
                'success': False,
                'error': 'Calificación no encontrada'
            }, status=status.HTTP_404_NOT_FOUND)
        except ValueError as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        eliminado = CalificacionService.eliminar_calificacion(calificacion_id)
        if eliminado:
            return Response({
                'success': True,
                'message': 'Calificación eliminada correctamente'
            }, status=status.HTTP_204_NO_CONTENT)
        return Response({
            'success': False,
            'error': 'Calificación no encontrada'
        }, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
def calificaciones_estudiante(request, estudiante_id):
    """Vista para obtener calificaciones de un estudiante específico"""
    try:
        calificaciones = CalificacionService.obtener_calificaciones_estudiante(estudiante_id)
        serializer = CalificacionSerializer(calificaciones, many=True)
        return Response({
            'success': True,
            'data': serializer.data,
            'message': 'Calificaciones del estudiante obtenidas correctamente'
        })
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def promedio_estudiante(request, estudiante_id):
    """Vista para obtener el promedio de un estudiante"""
    try:
        promedio = CalificacionService.obtener_promedio_estudiante(estudiante_id)
        return Response({
            'success': True,
            'data': {
                'estudiante_id': estudiante_id,
                'promedio': promedio
            },
            'message': 'Promedio obtenido correctamente'
        })
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
