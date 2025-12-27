from django.db import models

# Create your models here.
from django.contrib.auth.models import User
from django.conf import settings

class Bus(models.Model):
    bus_number = models.CharField(max_length=20)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_time = models.TimeField()
    operator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'OPERATOR'}
    )

    def __str__(self):
        return self.bus_number


class BusStatus(models.Model):
    bus = models.OneToOneField(Bus, on_delete=models.CASCADE)
    latitude = models.FloatField()
    longitude = models.FloatField()
    status = models.CharField(max_length=100)  # Running / Delayed / Reached

    updated_at = models.DateTimeField(auto_now=True)
