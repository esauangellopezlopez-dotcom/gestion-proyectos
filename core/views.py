from rest_framework import viewsets, permissions
from rest_framework.permissions import IsAuthenticated

from .models import Proyecto, Tarea, RegistroTiempo
from .serializers import ProyectoSerializer, TareaSerializer, RegistroTiempoSerializer
from .permissions import IsProjectManagerOrReadOnly
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .serializers import UserSerializer
from django.db.models import Q


class ProyectoViewSet(viewsets.ModelViewSet):
    # Ya no necesitamos esta línea: queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer
    permission_classes = [IsAuthenticated, IsProjectManagerOrReadOnly]

    def get_queryset(self):
        usuario = self.request.user
        # Tu lógica anterior (Manager O Asignado)
        queryset = Proyecto.objects.filter(
            Q(manager=usuario) | Q(tareas__asignado_a=usuario)
        ).distinct()

        # NUEVO FILTRO: Solo devolvemos los que NO estén terminados
        return queryset.filter(estado='activo')

    def perform_create(self, serializer):
        # Mágia del Contexto: Al crear un proyecto, Django rellena el campo 'manager'
        # con el usuario que está logueado actualmente.
        serializer.save(manager=self.request.user)

class TareaViewSet(viewsets.ModelViewSet):
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer
    permission_classes = [permissions.IsAuthenticated]

class RegistroTiempoViewSet(viewsets.ModelViewSet):
    queryset = RegistroTiempo.objects.all()
    serializer_class = RegistroTiempoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Al registrar tiempo, guardamos automáticamente quién lo hizo.
        serializer.save(usuario=self.request.user)


from django.shortcuts import render # Asegurate que esto esté importado al principio

# ... (tus ViewSets anteriores siguen aquí) ...

def dashboard(request):
    return render(request, 'dashboard.html')

def proyecto_detalle(request, pk):
    # 'pk' significa Primary Key (el ID del proyecto)
    # Enviamos ese ID a la plantilla para que el JavaScript sepa qué buscar
    return render(request, 'proyecto_detalle.html', {'project_id': pk})

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Loguear al usuario automáticamente apenas se registra
            login(request, user)
            return redirect('dashboard') # Lo mandamos al dashboard
    else:
        form = UserCreationForm()
    return render(request, 'registro.html', {'form': form})

class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """Solo permite ver la lista de usuarios para asignarlos a tareas"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]