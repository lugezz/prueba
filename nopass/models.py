import uuid

from django.db import models
from django.utils import timezone


def generate_token():
    return uuid.uuid4().hex[:6]


class TokenManager(models.Manager):
    def active(self):
        return self.get_queryset().filter(is_active=True)

    def inactive(self):
        return self.get_queryset().filter(is_active=False)


class AuthToken(models.Model):
    id = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False, unique=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    expire_at = models.DateTimeField(null=False, blank=False)
    email = models.EmailField(null=False, blank=False)
    key = models.TextField(
        max_length=6, null=False, blank=False, default=generate_token, editable=False
    )
    is_active = models.BooleanField(default=True)

    objects = TokenManager()
    is_authenticated = True

    class Meta:
        get_latest_by = "created_at"
        ordering = ["-created_at"]
        unique_together = (("key", "is_active"),)

    @property
    def is_expired(self):
        return self.expire_at < timezone.now()
