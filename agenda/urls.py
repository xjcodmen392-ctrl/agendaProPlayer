from django.urls import path
from .views import *


urlpatterns = [
    path('', principal, name='principal'),
    path('nueva/tarea', nueva_tarea, name='nueva_tarea'),
    path('detalle/tarea/<int:pk>', detalle_tarea, name='detalle_tarea'),
    path('eliminar/tarea/<int:pk>', eliminar_tarea, name='eliminar_tarea'),
    path('editar/tarea/<int:pk>', editar_tarea, name='editar_tarea'),



    path(
    'completar/tarea/<int:pk>',
    completar_tarea,
    name='completar_tarea'
),
]
