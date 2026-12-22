from django.db import models
from common.models import TimeStampedUUIDModel


class Run(TimeStampedUUIDModel):
    completed_file_actions = models.TextField(blank=True)
