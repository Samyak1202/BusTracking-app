from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('USER', 'User'),
        ('OPERATOR', 'Operator'),
    )
    is_operator = models.BooleanField(default=False)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

