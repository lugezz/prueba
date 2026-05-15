from unittest import mock

from django.test import TestCase
from django.utils import timezone

from nopass.models import AuthToken
from nopass.token_helper import _create_temp_token, _send_token


class TestCreateTempToken(TestCase):
    def test_success_create_auth_token_with_code(self):
        token = _create_temp_token(self.email)
        assert isinstance(token, AuthToken)
        assert token.key is not None

    def test_success_create_email(self):
        token = _create_temp_token(self.email)
        assert token.email == self.email

    def test_success_token_is_active(self):
        token = _create_temp_token(self.email)
        assert token.is_active

    def setUp(self):
        self.email = "tests@devskiller.com"


class TestSendToken(TestCase):
    @mock.patch("nopass.token_helper.send_mail")
    def test_success_call_args_email(self, send_mail_mock):
        auth_token = AuthToken.objects.create(
            email="tests@devskiller.com", expire_at=timezone.now()
        )

        _send_token(auth_token)

        call_kwargs = send_mail_mock.call_args[1]
        assert call_kwargs["recipient_list"] == [auth_token.email]

    @mock.patch("nopass.token_helper.send_mail")
    def test_success_call_args_token_plaintext(self, send_mail_mock):
        auth_token = AuthToken.objects.create(
            email="tests@devskiller.com", expire_at=timezone.now()
        )

        _send_token(auth_token)

        call_kwargs = send_mail_mock.call_args[1]
        assert auth_token.key in call_kwargs["message"]
