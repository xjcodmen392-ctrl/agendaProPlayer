from django.shortcuts import render, redirect
from .models import *
from .forms import *
from datetime import date
from django.contrib import messages

# Create your views here.
def principal(request):
    tareas = Tarea.objects.all().order_by("completada").order_by("dias_restantes")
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



def eliminar_tarea(request, pk):
    tarea = Tarea.objects.get(pk=pk)

    if request.method == 'POST':
        tarea.delete()
        messages.success(request, 'Tarea eliminada correctamente')
        return redirect('principal')

    return render(request, 'agenda/eliminar_tarea.html', {
        'tarea': tarea
    })


def editar_tarea(request, pk):
    tarea = Tarea.objects.get(pk=pk)

    if request.method == 'POST':
        formulario = TareaForm(request.POST, instance=tarea)

        if formulario.is_valid():
            tarea = formulario.save(commit=False)
            tarea.dias_restantes = (tarea.fecha_plazo - date.today()).days
            tarea.save()

            messages.success(request, 'Tarea actualizada correctamente')
            return redirect('detalle_tarea', pk=tarea.pk)

    else:
        formulario = TareaForm(instance=tarea)

    return render(
        request,
        'agenda/editar_tarea.html',
        {
            'formulario': formulario,
            'tarea': tarea
        }
    )







def completar_tarea(request, pk):
    tarea = Tarea.objects.get(pk=pk)

    tarea.completada = not tarea.completada
    tarea.save()

    return redirect('principal')