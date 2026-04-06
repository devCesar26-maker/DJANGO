# core/middleware.py
from django.http import HttpResponseNotFound
import logging

logger = logging.getLogger(__name__)

ALLOWED_IPS = ['179.48.125.169']  # ajuste conforme necessário
ADMIN_PREFIX = '/admin'  # ou leia de settings se você customizar

class RestrictAdminMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith(ADMIN_PREFIX):
            client_ip = request.META.get('REMOTE_ADDR', '')
            logger.info("Admin access attempt from %s to %s", client_ip, request.path)
            if client_ip not in ALLOWED_IPS:
                # Retorna 404 simples sem revelar nada
                return HttpResponseNotFound("<h1>404 Not Found</h1>")
        return self.get_response(request)
