from django.db import models
from django.contrib.auth.models import User


class Proyecto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_inicio = models.DateField(auto_now_add=True)
    fecha_limite = models.DateField()
    # El manager es el usuario que crea y gestiona el proyecto
    manager = models.ForeignKey(User, on_delete=models.CASCADE, related_name='proyectos_gestionados')
    # NUEVO CAMPO:
    estado = models.CharField(max_length=20, default='activo',
                              choices=[('activo', 'Activo'), ('terminado', 'Terminado')])

    def __str__(self):
        return self.nombre


class Tarea(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('en_progreso', 'En Progreso'),
        ('completada', 'Completada'),
    ]

    titulo = models.CharField(max_length=100)
    # Si se borra el proyecto, se borran sus tareas (CASCADE)
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name='tareas')
    # La tarea puede estar sin asignar (null=True)
    asignado_a = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='tareas_asignadas')
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    fecha_limite = models.DateField()

    def __str__(self):
        return f"{self.titulo} - {self.estado}"


class RegistroTiempo(models.Model):
    tarea = models.ForeignKey(Tarea, on_delete=models.CASCADE, related_name='registros_tiempo')
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    horas = models.DecimalField(max_digits=5, decimal_places=2, help_text="Horas dedicadas")
    fecha = models.DateField(auto_now_add=True)
    comentario = models.TextField(blank=True)

    def __str__(self):
        return f"{self.usuario.username} - {self.horas}hrs en {self.tarea}"