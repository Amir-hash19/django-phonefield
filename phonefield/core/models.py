from django.db import models
from .fields import PhoneStringField

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = PhoneStringField(unique=True)

    def __str__(self):
        return f"{self.name} ({self.phone})"
