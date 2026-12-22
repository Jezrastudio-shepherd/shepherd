from django.db import models
from common.models import TimeStampedUUIDModel


class Run(TimeStampedUUIDModel):
    completed_file_actions = models.TextField(blank=True)
    submitted_answers = models.JSONField(blank=True, default=dict)

class RunLog(TimeStampedUUIDModel):
    run = models.ForeignKey(Run, on_delete=models.CASCADE)
    step = models.CharField(max_length=255)
    log = models.TextField()