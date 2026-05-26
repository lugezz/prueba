import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from nopass import serializers
from nopass.token_helper import create_and_send_token

logger = logging.getLogger(__name__)


class ObtainTempToken(APIView):
    serializer_class = serializers.TokenObtainSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(
            data=request.data, context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        success = create_and_send_token(serializer.validated_data["email"])

        if success:
            status_code = status.HTTP_200_OK
            response_detail = "Auth token has been sent to you."
        else:
            status_code = status.HTTP_400_BAD_REQUEST
            response_detail = "Unable to send you a auth token."
        return Response({"detail": response_detail}, status=status_code)
