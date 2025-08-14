from rest_framework.permissions import BasePermission

class IsEditor(BasePermission):
    """
    Custom permission to only allow users with 'Editor' role.
    """
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Editor').exists()
