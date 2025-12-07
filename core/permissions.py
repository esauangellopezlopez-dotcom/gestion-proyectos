from rest_framework import permissions

class IsProjectManagerOrReadOnly(permissions.BasePermission):
    """
    Permiso personalizado:
    - Lectura permitida a todos los usuarios autenticados.
    - Escritura (Editar/Borrar) solo permitida al manager del proyecto.
    """
    def has_object_permission(self, request, view, obj):
        # SAFE_METHODS son GET, HEAD, OPTIONS (Solo ver)
        if request.method in permissions.SAFE_METHODS:
            return True

        # Si quiere editar o borrar, verificamos si el usuario es el manager
        return obj.manager == request.user