import logging

from rest_framework.viewsets import GenericViewSet, ModelViewSet
from rest_framework.response import Response
from rest_framework import status

from nopass.authentication import TempTokenAuthentication
from sport import serializers
from sport.models import SportEvent

logger = logging.getLogger(__name__)


class SportEventViewSet(ModelViewSet, GenericViewSet):
    authentication_classes = [TempTokenAuthentication]
    serializer_class = serializers.SportEventSerializer
    queryset = SportEvent.objects.all()

    def create(self, request, *args, **kwargs):
        runs_data = request.data.get("runs", [])
        if not runs_data:
            return Response(
                {"runs": ["This field is required."]}, status=status.HTTP_400_BAD_REQUEST
            )
        serializer = self.get_serializer(data=runs_data, many=True)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)