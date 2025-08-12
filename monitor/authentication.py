from django.conf import settings
from rest_framework.authentication import BaseAuthentication
from rest_framework import exceptions
from django.contrib.auth.models import AnonymousUser

class AgentAPIKeyAuthentication(BaseAuthentication):
    """
    Authenticates monitoring agent requests using a static API key
    stored in Django settings.
    """
    def authenticate(self, request):
        # Check for API key in header first, then in query params
        api_key = request.headers.get("X-API-Key") or request.query_params.get("api_key")
        
        if not api_key:
            raise exceptions.AuthenticationFailed("API key required")

        expected_key = getattr(settings, "AGENT_API_KEY", None)
        if expected_key is None:
            raise exceptions.AuthenticationFailed("Server API key not configured")

        if api_key != expected_key:
            raise exceptions.AuthenticationFailed("Invalid API key")

        # Authenticated but no specific user account
        return (AnonymousUser(), None)
