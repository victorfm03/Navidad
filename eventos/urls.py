from django.urls import path
from . import views

"""path('', views.lista_eventos, name='lista_eventos'),
    path('evento/nuevo', views.nuevoevento, name="nuevoevento"),
    path('contacto', views.contacto, name="contacto"),
    path('eventos/editar/<int:pk>', views.editar_evento, name="editar_evento"),
    path('eventos/eliminar/<int:pk>', views.eliminar_evento, name="eliminar_evento"),
    path('detalle/<int:pk>', views.detalle, name='detalle'),"""

urlpatterns = [
    path('', views.lista_eventos, name='lista_eventos'),
    path('buscar', views.buscar_evento, name='buscar_evento'),
    path('filtrados', views.eventos_filtrados, name='eventos_filtrados'),
    path('evento/nuevo', views.nuevoevento, name="nuevoevento"),
    path('eventos/editar/<int:pk>', views.editar_evento, name="editar_evento"),
    path('detalle/<int:pk>', views.detalle, name='detalle'),
    path('eventos/eliminar/<int:pk>', views.eliminar_evento, name="eliminar_evento"),
    path('actividad/<int:pk>/inscripciones/', views.crear_inscripcion, name="inscripciones"),
    path('actividad/<int:pk>/ficha_actividad/', views.ficha_actividad, name="ficha_actividad"),
]