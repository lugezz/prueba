import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

from nopass.authentication import TempTokenAuthentication
from sport.models import Result, SportEvent

logger = logging.getLogger(__name__)


class APIStatsView(APIView):
    authentication_classes = [TempTokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        stats = {
            "events": SportEvent.objects.all().count(),
            "results": Result.objects.all().count(),
        }
        return Response({"stats": stats}, status=status.HTTP_200_OK)
