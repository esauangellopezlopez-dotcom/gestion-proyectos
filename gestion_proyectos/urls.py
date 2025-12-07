from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views  # Vistas de login nativas
from django.views.generic import RedirectView
from core import views as core_views  # Importamos tus vistas personalizadas

urlpatterns = [
    path('admin/', admin.site.urls),

    # --- RUTAS DE AUTENTICACIÓN ---
    # 1. Login (Usa tu plantilla nueva)
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    # 2. Logout (Cierra sesión y manda al login)
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    # 3. Registro (Tu vista personalizada)
    path('registro/', core_views.registro, name='registro'),

    # --- RUTA RAÍZ (Redirecciona automáticamente al Login) ---
    path('', RedirectView.as_view(url='/login/')),

    # --- TUS RUTAS DE SIEMPRE ---
    path('api/', include('core.urls')),
    path('api-auth/', include('rest_framework.urls')),
]