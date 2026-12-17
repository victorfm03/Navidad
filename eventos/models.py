from django.db import models

from eventos.validators import validar_telefono

# Create your models here.
class Lugar(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    aforo = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre}"

    class Meta:
        db_table = 'lugar'
        verbose_name = 'Lugar'
        verbose_name_plural = 'Lugares'

class Organizador(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    email = models.EmailField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre}"

    class Meta:
        db_table = 'organizador'
        verbose_name = 'Organizador'
        verbose_name_plural = 'Organizadores'

class Actividad(models.Model):
    class Categoria(models.TextChoices):
        PBN = 'PBN', 'pelea de bolas de nieve'
        CON = 'CON', 'Concierto'
        SKI = 'SKI', 'ski'
        PSH = 'PSH', 'Patinaje sobre hielo'

    nombre = models.CharField(max_length=100, unique=True)
    cancelada = models.BooleanField(default=False)
    fecha = models.DateField(blank=True, null=True)
    precio = models.DecimalField(blank=True, null=True)
    lugar = models.ForeignKey(Lugar, on_delete=models.CASCADE, related_name='actividades')
    categoria = models.CharField(max_length=4, choices=Categoria.choices, default=Categoria.PBN.value)
    plazas = models.IntegerField()
    imagen = models.ImageField()
    organizador = models.ManyToManyField(Organizador, related_name='actividades')


    def __str__(self):
        return f"{self.nombre}"

    class Meta:
        db_table = 'actividad'
        verbose_name = 'Actividad'
        verbose_name_plural = 'Actividades'

class FichaActividad(models.Model):
    actividad_id = models.OneToOneField(Actividad, on_delete=models.CASCADE, related_name='fichas', unique=True)
    descripcion = models.TextField(blank=True, null=True)
    edad_minima = models.IntegerField()
    requiere_inscripcion = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.descripcion}"

    class Meta:
        db_table = 'ficha_actividad'
        verbose_name = 'Ficha Actividad'
        verbose_name_plural = 'Fichas Actividades'


class Inscripcion(models.Model):
    actividad_id = models.ForeignKey(Actividad, on_delete=models.CASCADE, related_name='inscripciones')
    nombre = models.CharField(max_length=100, unique=True)
    email = models.EmailField()
    telefono = models.CharField(max_length=9, validators=[validar_telefono])
    asistentes = models.IntegerField()
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre}"

    class Meta:
        db_table = 'inscripcion'
        verbose_name = 'Inscripcion'
        verbose_name_plural = 'Inscripciones'