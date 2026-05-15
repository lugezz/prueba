from unittest import mock

from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.reverse import reverse


class TestObtainTokenView(APITestCase):
    @mock.patch("nopass.views.create_and_send_token", return_value=True)
    def test_success(self, create_and_send_token_mock):
        response = self.client.post(
            self._url, data={"email": "test@devskiiller.com"}, format="json"
        )

        assert response.status_code == status.HTTP_200_OK

    @mock.patch("nopass.views.create_and_send_token", return_value=True)
    def test_success_create_and_send_token_mock_called(
        self, create_and_send_token_mock
    ):
        self.client.post(
            self._url, data={"email": "test@devskiiller.com"}, format="json"
        )

        assert create_and_send_token_mock.called

    def test_fail_validation_no_email(self):
        response = self.client.post(self._url, format="json")
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.json() == {"email": ["This field is required."]}

    def setUp(self):
        self._url = reverse("token-obtain")
