from django.shortcuts import render, redirect
from .models import *
from .forms import *
from datetime import date
from django.contrib import messages

# Create your views here.
def principal(request):
    tareas = Tarea.objects.all().order_by("completada")
    return render(request, 'agenda/principal.html', {'tareas':tareas})

def nueva_tarea(request):
    if request.method == 'POST':
        formulario = TareaForm(request.POST)
        if formulario.is_valid():
            tarea = formulario.save(commit=False)
            tarea.dias_restantes = (tarea.fecha_plazo - date.today()).days
            tarea.save()
            messages.success(request, 'Tarea agregada correctamente')
            return redirect('principal')
    else:
        formulario = TareaForm()
    return render(request, 'agenda/nueva_tarea.html', {'formulario':formulario})


def detalle_tarea(request, pk):
    tarea = Tarea.objects.get(pk=pk)
    return render(request, 'agenda/detalle_tarea.html', {'tarea':tarea})