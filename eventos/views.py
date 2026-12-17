from datetime import timezone

from django.shortcuts import get_object_or_404, redirect, render
from .models import *
from .forms import *
from django.contrib import messages

# Create your views here.

def lista_eventos(request):
    eventos = Actividad.objects.all().order_by('nombre')

    return render(request, 'eventos/lista_eventos.html', {'eventos': eventos})


def nuevoevento(request):
    if request.method == "POST":
        formulario = EventoForm(request.POST, request.FILES)

        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Actividad creada correctamente.")
            return redirect("lista_eventos")
        messages.error(request, "Revisa los errores del formulario.")
    else:
        formulario = EventoForm()

    return render(request, "eventos/evento_form.html", {"formulario": formulario, "action": "new"})

    # mensaje=""

    # if request.method == "POST":

    #     nombre = request.POST.get("nombre","")
    #     direccion = request.POST.get("direccion","")
    #     aforo = request.POST.get("aforo","")

    #     evento=Evento.objects.create(nombre=nombre, direccion=direccion,aforo=aforo)

    #     mensaje=f"Evento {evento} insertado correctamente en la base de datos"

    #     return redirect('eventos:lista_eventos')
        
    #     evento.save()

    # return render(request,'eventos/nuevo_evento.html',{"mensaje":mensaje})

"""def contacto(request):

    if request.method == "POST":
        formulario = ContactoForm(request.POST)

        if formulario.is_valid():

            # contacto = formulario.save(commit=False)
            # contacto.usuario_creacion = request.user
            # contacto.fecha_creacion = timezone.now()
            # contacto.save()
            formulario.save()
            messages.success(request, "Mensaje enviado correctamente.")
            return redirect('lista_eventos')
    else:
        formulario = ContactoForm()

    return render(request, 'eventos/contacto.html', {'formulario': formulario})"""

def editar_evento(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    if request.method == "POST":
        formulario = EventoForm(request.POST, instance=actividad)

        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Actividad actualizada correctamente.")
            return redirect("lista_eventos")
        else:
            messages.error(request, formulario.errors)
    else:
        formulario = EventoForm(instance=actividad)

    inscripciones = actividad.inscripciones.all()

    return render(request, "eventos/evento_form.html", {
        "formulario": formulario,
        "action": "edit",
        "ficha_actividad": getattr(actividad, "fichas", None),
        "inscripciones": inscripciones,
        "actividad": actividad,
    })

def detalle(request, pk):
    evento=get_object_or_404(Actividad, pk=pk)
    formulario= EventoForm(instance=evento)
    inscripciones = evento.inscripciones.all()
    ficha_actividad = getattr(evento, "fichas", None)
    return render(request,'eventos/evento_form.html',{'formulario': formulario, 'action':'detail', 'ficha_actividad': ficha_actividad, 'inscripciones': inscripciones, 'actividad': evento})


def eliminar_evento(request, pk):

    evento= get_object_or_404(Actividad, pk=pk)

    if request.method == "POST":
        evento.delete()
        messages.success(request,"Actividad eliminada")
        return redirect('lista_eventos')

    return render(request,'eventos/evento_confirmar.html',{"evento":evento})

def buscar_evento(request):
    formulario = EventoBuscarForm(request.GET)

    actividades = Actividad.objects.all()

    if formulario.is_valid():
        nombre = formulario.cleaned_data["nombre"]

        if nombre:
            actividades = actividades.filter(nombre__icontains=nombre)

    contexto = {
        "formulario": formulario,
        "actividades": actividades,
    }

    return render(request, "eventos/buscar_evento.html", contexto)


def eventos_filtrados(request):
    categoria = request.GET.get("categoria", "")
    fecha = request.GET.get("fecha", "")
    precio = request.GET.get("precio", "")
    actividades = Actividad.objects.all()
    categorias = Actividad.Categoria.choices

    if categoria:
        actividades = actividades.filter(categoria=categoria)
    
    if fecha:
        actividades = actividades.filter(fecha=fecha)
    
    if precio:
        actividades = actividades.filter(precio=precio)


    contexto = {
        "actividades": actividades,
        "categorias": categorias,
        "fecha": fecha,
        "precio": precio,
        "categoria": categoria,
    }

    return render(request, "eventos/eventos_filtros.html", contexto)

def crear_inscripcion(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)

    if request.method == "POST":
        formulario = InscripcionForm(request.POST)

        if formulario.is_valid():
            inscripcion = formulario.save(commit=False)
            inscripcion.actividad_id = actividad
            inscripcion.save()

            messages.success(request, "Inscripción realizada correctamente.")
            return redirect("editar_evento", pk=actividad.pk)
    else:
        formulario = InscripcionForm()

    return render(
        request,
        "eventos/inscripciones.html",
        {"formulario": formulario, "actividad": actividad},
    )

def ficha_actividad(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    formulario = FichaActividadForm(request.POST)

    if formulario.is_valid():
        ficha = formulario.save(commit=False)
        ficha.actividad_id = actividad
        ficha.save()
        messages.success(request, "Ficha actualizada correctamente.")
        return redirect("editar_evento", pk=actividad.pk)
    else:
        messages.error(request, formulario.errors)
    return render(request, "eventos/ficha_actividad.html", {"formulario": formulario, "actividad": actividad})
