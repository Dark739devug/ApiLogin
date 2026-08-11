from django.conf import settings
from rest_framework.permissions import BasePermission
from secrets import compare_digest


class IsInternalService(BasePermission):
    def has_permission(self, request, view):
        expected = settings.INTERNAL_SERVICE_KEY
        received = request.headers.get('X-Internal-Service-Key', '')
        return bool(expected) and compare_digest(received, expected)
