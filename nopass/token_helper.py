from datetime import timedelta
import datetime

from django.core.mail import send_mail

from nopass.models import AuthToken

MESSAGE_SUBJECT = "You temporary auth code"
MESSAGE_FROM_EMAIL = "noreply@devskiller.com"
MESSAGE_PLAINTEXT = "Your auth token: {token!s}"
MESSAGE_HTML = "Your auth token: <strong>{token!s}<strong>"


def _create_temp_token(email: str) -> AuthToken:
    expire_at = datetime.datetime.now() + timedelta(minutes=10)
    resp = AuthToken.objects.create(
        email=email, expire_at=expire_at
    )
    return resp


def _send_token(token: AuthToken) -> bool:
    send_mail(
        subject=MESSAGE_SUBJECT,
        message=MESSAGE_PLAINTEXT.format(token=token.key),
        from_email=MESSAGE_FROM_EMAIL,
        recipient_list=[token.email],
    )
    return True


def create_and_send_token(email: str) -> bool:
    token = _create_temp_token(email)
    success = _send_token(token)
    return success
