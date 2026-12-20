from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid


# Create your models here.

class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid7, editable=False)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()
