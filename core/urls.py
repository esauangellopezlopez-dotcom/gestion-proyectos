from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# El Router crea automáticamente las URLs como: /proyectos/, /proyectos/1/, etc.
router = DefaultRouter()
router.register(r'proyectos', views.ProyectoViewSet, basename='proyecto')
router.register(r'tareas', views.TareaViewSet)
router.register(r'tiempo', views.RegistroTiempoViewSet)
router.register(r'usuarios', views.UserViewSet)

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),

    # <int:pk> significa que aquí irá un número (el ID del proyecto)
    path('dashboard/<int:pk>/', views.proyecto_detalle, name='proyecto_detalle'),

    path('', include(router.urls)),
]