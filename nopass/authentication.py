from rest_framework.authentication import BaseAuthentication, get_authorization_header
from rest_framework import exceptions

from nopass.models import AuthToken


class TempTokenAuthentication(BaseAuthentication):
    """
    Clients should authenticate by passing the {TempToken} key in the "Authorization" header
    Authorization: TempToken ABC123
    """

    keyword = "TempToken"

    def authenticate(self, request):
        auth = get_authorization_header(request).split()

        if not auth or auth[0].lower() != self.keyword.lower().encode():
            raise exceptions.AuthenticationFailed("Invalid token header. No credentials provided.")

        if len(auth) == 1:
            raise exceptions.AuthenticationFailed("Invalid token header. No credentials provided.")
        elif len(auth) != 2:
            raise exceptions.AuthenticationFailed("Invalid token header. Token string should not contain spaces.")

        try:
            token_key = auth[1].decode()
        except UnicodeError:
            raise exceptions.AuthenticationFailed("Invalid token header. Token string should not contain invalid characters.")

        try:
            token = AuthToken.objects.get(key=token_key, is_active=True)
        except AuthToken.DoesNotExist:
            raise exceptions.AuthenticationFailed("Invalid token.")

        return (token, token)

    def authenticate_header(self, request):
        return self.keyword
