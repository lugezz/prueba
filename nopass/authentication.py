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
        # TODO
        return True, token

    def authenticate_header(self, request):
        return self.keyword
