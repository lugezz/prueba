from django.core.mail import send_mail

from nopass.models import AuthToken

MESSAGE_SUBJECT = "You temporary auth code"
MESSAGE_FROM_EMAIL = "noreply@devskiller.com"
MESSAGE_PLAINTEXT = "Your auth token: {token!s}"
MESSAGE_HTML = "Your auth token: <strong>{token!s}<strong>"


def _create_temp_token(email: str) -> AuthToken:
    pass


def _send_token(token: AuthToken) -> bool:
    return True


def create_and_send_token(email: str) -> bool:
    token = _create_temp_token(email)
    success = _send_token(token)
    return success
