import datetime

from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.reverse import reverse


class TestApiStatsViewAuth(APITestCase):
    def test_success_status(self):
        token = self._with_token()
        response = self.client.get(
            self._url,
            HTTP_AUTHORIZATION=f"{self._header_keyword} {token.key}",
            format="json",
        )
        assert response.status_code == status.HTTP_200_OK

    def test_success_content(self):
        token = self._with_token()
        response = self.client.get(
            self._url,
            HTTP_AUTHORIZATION=f"{self._header_keyword} {token.key}",
            format="json",
        )
        assert response.json() == {"stats": {"events": 0, "results": 0}}

    def test_fail_401_no_auth_header(self):
        response = self.client.get(self._url)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_fail_401_invalid_token(self):
        response = self.client.get(
            self._url, HTTP_AUTHORIZATION=f"{self._header_keyword} 123456"
        )
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_fail_401_invalid_token_value(self):
        response = self.client.get(self._url, HTTP_AUTHORIZATION="AuthToken 123 456")
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def setUp(self):
        self._url = reverse("stats")
        self._header_keyword = "TempToken"

    def _with_token(self, **kwargs):
        from nopass.models import AuthToken

        return AuthToken.objects.create(
            email="task@devskiller.com",
            expire_at=timezone.now() + datetime.timedelta(minutes=15),
            **kwargs,
        )
