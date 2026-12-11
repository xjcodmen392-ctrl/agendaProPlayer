from django.urls import path
from .views import *


urlpatterns = [
    path('', principal, name='principal'),
    path('nueva/tarea', nueva_tarea, name='nueva_tarea'),
    path('detalle/tarea/<int:pk>', detalle_tarea, name='detalle_tarea')
]
