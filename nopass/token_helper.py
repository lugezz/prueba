import datetime

from django.core.mail import send_mail
from django.utils import timezone

from nopass.models import AuthToken

MESSAGE_SUBJECT = "You temporary auth code"
MESSAGE_FROM_EMAIL = "noreply@devskiller.com"
MESSAGE_PLAINTEXT = "Your auth token: {token!s}"
MESSAGE_HTML = "Your auth token: <strong>{token!s}<strong>"


def _create_temp_token(email: str) -> AuthToken:
    return AuthToken.objects.create(email=email, expire_at=timezone.now() + datetime.timedelta(minutes=15))


def _send_token(token: AuthToken) -> bool:
    try:
        send_mail(
            subject=MESSAGE_SUBJECT,
            message=MESSAGE_PLAINTEXT.format(token=token.key),
            from_email=MESSAGE_FROM_EMAIL,
            recipient_list=[token.email],
            html_message=MESSAGE_HTML.format(token=token.key),
        )
        return True
    except Exception:
        return False


def create_and_send_token(email: str) -> bool:
    token = _create_temp_token(email)
    success = _send_token(token)
    return success
