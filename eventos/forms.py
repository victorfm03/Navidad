from django.utils import timezone

from django import forms

from eventos.models import *

class EventoBuscarForm(forms.Form):
    nombre = forms.CharField(max_length=200, required=True, label="nombre",widget=forms.TextInput(attrs={"class": "form-control","placeholder": "Nombre del evento"}))

class EventoForm(forms.ModelForm):

    class Meta:
        model = Actividad
        fields = '__all__'
        labels = {'direccion': 'Dirección del evento'}
        widgets = {'direccion': forms.Textarea(attrs={"class": "form-control","rows":4}),
                   'fecha': forms.DateInput(attrs={"type": "date"},format='%Y-%m-%d'),
                   'precio': forms.NumberInput(attrs={"step": "0.01"}),
                   }
        # exclude = ['direccion']
    
    def clean(self):
        datos=super().clean()
        precio = datos.get('precio')
        fecha = datos.get('fecha')
        plazas = datos.get('plaza')

        if fecha and fecha < timezone.localdate():
            raise forms.ValidationError("La fecha no puede ser anterior a la fecha actual")
        
        if precio is not None and precio < 0:
            raise forms.ValidationError("El precio no puede ser negativo")
        
        if plazas is not None and plazas <= 0:
            raise forms.ValidationError("El número de plazas no puede ser cero o menor")

        return datos

class InscripcionForm(forms.ModelForm):
    actividad_id = forms.ModelChoiceField(
        queryset=Actividad.objects.filter(cancelada=False),
        label="Evento",
        empty_label="Selecciona un evento",
    )

    class Meta:
        model = Inscripcion
        fields = "__all__"

    def clean(self):
        datos = super().clean()
        actividad = datos.get("actividad_id")
        asistentes = datos.get("asistentes")

        if actividad is None or asistentes is None:
            return datos

        ficha = getattr(actividad, "fichas", None)

        if ficha is None or not ficha.requiere_inscripcion:
            raise forms.ValidationError("El evento no admite inscripciones sin ficha.")

        ya_reservadas = sum(
            actividad.inscripciones.values_list("asistentes", flat=True)
        )
        disponibles = actividad.plazas - ya_reservadas

        if asistentes <= 0:
            raise forms.ValidationError("El número de asistentes debe ser mayor que cero.")
        elif asistentes > disponibles:
            raise forms.ValidationError(f"Solo quedan {disponibles} plazas disponibles.")

        return datos
    
class FichaActividadForm(forms.ModelForm):
    class Meta:
        model = FichaActividad
        fields = '__all__'
