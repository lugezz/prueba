from rest_framework import serializers

from nopass.models import AuthToken


class TokenObtainSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthToken
        fields = ("email",)
