"""Projection default."""

from django.contrib.auth import get_user_model
from django.db import models
from geonode.layers.models import Dataset
from geonode.maps.models import Map

User = get_user_model()

PROJECTION = (
    ("EPSG:4326", "EPSG:4326"),
    ("EPSG:3857", "EPSG:3857"),
    ("EPSG:8857", "EPSG:8857"),
)


class DatasetDefaultProjection(models.Model):
    """Dataset default projection."""

    dataset = models.ForeignKey(Dataset, on_delete=models.CASCADE)
    projection = models.CharField(
        max_length=255,
        choices=PROJECTION,
    )


class MapDefaultProjection(models.Model):
    """Map default projection."""

    map = models.ForeignKey(Map, on_delete=models.CASCADE)
    projection = models.CharField(
        max_length=255,
        choices=PROJECTION,
    )
