import logging

from rest_framework.viewsets import GenericViewSet, ModelViewSet

from nopass.authentication import TempTokenAuthentication
from sport import serializers
from sport.models import SportEvent

logger = logging.getLogger(__name__)


class SportEventViewSet(ModelViewSet, GenericViewSet):
    authentication_classes = [TempTokenAuthentication]
    serializer_class = serializers.SportEventSerializer
    queryset = SportEvent.objects.all()
