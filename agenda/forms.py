from django import forms
from .models import *

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = '__all__'
        exclude = ['dias_restantes', 'completada']

        widgets = {
            'nombre':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'Nombre de la tarea'
                }
            ),
            'descripcion': forms.Textarea(
                attrs={
                    'class':'form-control',
                    'placeholder':'Describe la tarea...',
                    'rows': 6
                }
            ),
            'fecha_plazo': forms.DateInput(
                attrs={
                    'class':'form-control',
                    'type':'date'
                },
                format="%Y-%m-%d"
            ),
            'a_que':forms.TextInput(
                attrs={
                    'class':'form-control',
                    'placeholder':'A quién o qué'
                }
            )
        }