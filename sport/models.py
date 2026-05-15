import uuid

from django.db import models


class SportEvent(models.Model):
    id = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False, unique=True
    )
    name = models.CharField(max_length=64)
    distance_m = models.PositiveIntegerField("Distance in meters")
    date = models.DateTimeField(null=False, blank=False)
    email = models.EmailField(null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        get_latest_by = "created_at"
        ordering = ["-created_at"]


class Result(models.Model):
    UNDEFINED = "UNDEFINED"
    MALE = "MALE"
    FEMALE = "FEMALE"

    CATEGORIES = (
        (UNDEFINED, UNDEFINED),
        (MALE, MALE),
        (FEMALE, FEMALE),
    )
    id = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False, unique=True
    )
    event = models.ForeignKey(
        SportEvent, on_delete=models.CASCADE, related_name="results"
    )
    category = models.CharField(
        choices=CATEGORIES, default=UNDEFINED, null=False, max_length=16
    )
    name = models.CharField(max_length=128)
    time = models.TimeField(null=True, blank=True, db_index=True)

    class Meta:
        get_latest_by = "time"
        ordering = ["time"]
