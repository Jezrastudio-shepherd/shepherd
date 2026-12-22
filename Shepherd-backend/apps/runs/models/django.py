from django.db import models
from common.models import TimeStampedUUIDModel


class Operations(models.TextChoices):
    COPY = "copy", "Copy"
    UPDATE = "update", "Update"


class RunStatuses(models.TextChoices):
    ABORTED = "aborted", "Aborted"
    STARTED = "started", "Started"
    FINISHED = "finished", "Finished"


class Run(TimeStampedUUIDModel):
    completed_file_actions = models.TextField(blank=True)
    submitted_answers = models.JSONField(blank=True, default=dict)
    status = models.CharField(max_length=20, choices=RunStatuses.choices, default=RunStatuses.STARTED)


class RunLog(TimeStampedUUIDModel):
    run = models.ForeignKey(Run, on_delete=models.CASCADE)
    step = models.CharField(max_length=255)
    log = models.TextField()
