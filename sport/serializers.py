from rest_framework import serializers

from sport.models import Result, SportEvent


class ResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = Result


class SportEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = SportEvent
