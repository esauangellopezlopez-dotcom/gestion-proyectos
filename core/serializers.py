from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Proyecto, Tarea, RegistroTiempo


# Serializador para ver usuarios (sin mostrar la contraseña)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class RegistroTiempoSerializer(serializers.ModelSerializer):
    # Mostramos el nombre del usuario en lugar de su ID numérico
    usuario = serializers.ReadOnlyField(source='usuario.username')

    class Meta:
        model = RegistroTiempo
        fields = '__all__'


class TareaSerializer(serializers.ModelSerializer):
    # Incluimos los registros de tiempo dentro de la tarea para verlos fácil
    registros_tiempo = RegistroTiempoSerializer(many=True, read_only=True)
    nombre_responsable = serializers.ReadOnlyField(source='asignado_a.username')

    class Meta:
        model = Tarea
        fields = '__all__'


class ProyectoSerializer(serializers.ModelSerializer):
    # Incluimos las tareas dentro del proyecto
    tareas = TareaSerializer(many=True, read_only=True)
    # Mostramos el nombre del manager
    manager = serializers.ReadOnlyField(source='manager.username')

    class Meta:
        model = Proyecto
        fields = '__all__'