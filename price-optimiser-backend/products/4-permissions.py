from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    """Read-only for everyone, writes for admins and suppliers.

    This mirrors the dashboard's canManage rule (any role except buyer), so a
    supplier can edit and delete the products they are allowed to create.
    """

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user.is_authenticated and request.user.role in ('admin', 'supplier'))

class IsSupplierOrAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role in ['supplier', 'admin','buyer']:
            return True
        return False
