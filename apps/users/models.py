from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    # additional fields

    ROLE_CHOICES = [
        ("doctor", "Doctor"),
        ("clinic", "Clinic"),
        ("patient", "Patient"),
    ]

    phone = models.CharField(max_length=11, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="patient")

    def __str__(self):
        return f"{self.username} ({self.role})"
