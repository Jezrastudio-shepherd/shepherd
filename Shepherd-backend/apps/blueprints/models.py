from django.db import models
from django_extensions.db.fields import AutoSlugField

from common.models import TimeStampedModel
from blueprints.constants import TechStacks, QuestionTypes


class Blueprint(TimeStampedModel):
    title = models.CharField(max_length=100, unique=True)
    slug = AutoSlugField(populate_from="title", overwrite=True)
    git_url = models.URLField()
    stack = models.CharField(choices=TechStacks.choices, max_length=10)
    icon = models.CharField(max_length=20)

    def __str__(self) -> str:
        return f"{self.title} ({self.get_stack_display()})"

    class Meta:
        verbose_name_plural = "Blueprints"


class Version(TimeStampedModel):
    blueprint = models.ForeignKey(
        Blueprint,
        related_name="versions",
        on_delete=models.CASCADE,
    )
    version = models.CharField(max_length=10)
    commit_hash = models.CharField(max_length=64, unique=True)
    description = models.TextField()
    major = models.PositiveIntegerField()
    minor = models.PositiveIntegerField()
    patch = models.PositiveIntegerField()

    def __str__(self) -> str:
        return f"{self.blueprint.title} Version: {self.version}"

    class Meta:
        verbose_name_plural = "Versions"
        ordering = ["-major", "-minor", "-patch"]
        constraints = [
            models.UniqueConstraint(
                fields=["blueprint", "version"],
                name="unique_version_per_blueprint",
            ),
        ]


class BlueprintConfig(TimeStampedModel):
    blueprint_version = models.OneToOneField(
        "Version",
        related_name="blueprint_config",
        on_delete=models.CASCADE,
    )
    template_suffix = models.CharField(max_length=100)
    subdirectory_name = models.CharField(max_length=100)
    message_before_copy = models.TextField()
    message_after_copy = models.TextField()
    message_before_update = models.TextField()
    message_after_update = models.TextField()

    def __str__(self) -> str:
        return f"Config for {self.blueprint_version}"

    class Meta:
        verbose_name_plural = "Blueprint Configs"


class ExclusionRule(TimeStampedModel):
    """
    A set of files/directories to exclude from the blueprint based on the condition
    """

    blueprint_config = models.ForeignKey(
        "BlueprintConfig",
        related_name="exclusion_rules",
        on_delete=models.CASCADE,
    )
    condition = models.CharField(max_length=255)
    excluded_routes = models.JSONField(default=list)  # ["docker/", "compose.yml"]

    def __str__(self) -> str:
        return f"Rule: {self.condition} exclusions"

    class Meta:
        verbose_name_plural = "Exclusion Rules"


class Question(TimeStampedModel):
    """
    A scaffolding question for the blueprint config
    """

    blueprint_config = models.ForeignKey(
        "BlueprintConfig",
        related_name="questions",
        on_delete=models.CASCADE,
    )
    name = models.CharField(max_length=100)
    help_text = models.TextField(blank=True)
    slug = AutoSlugField(
        unique=False,
        overwrite=True,
        populate_from="name",
        separator="_",
    )
    question_type = models.CharField(
        max_length=30,
        choices=QuestionTypes.choices,
        default=QuestionTypes.STRING,
    )
    is_secret = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"Question: {self.name} for {self.blueprint_config.blueprint_version}"

    class Meta:
        verbose_name_plural = "Questions"
        constraints = [
            models.UniqueConstraint(
                fields=["blueprint_config", "slug"],
                name="unique_slug_per_config",
            ),
        ]


class QuestionChoice(TimeStampedModel):
    """
    Used to limit the valid options for a question
    """

    question = models.ForeignKey(
        "Question",
        on_delete=models.CASCADE,
        related_name="choices",
    )
    label = models.CharField(max_length=100)  # e.g "PostgreSQL"
    value = models.CharField(max_length=100)  # e.g "postgres"

    def __str__(self) -> str:
        return f"{self.question}: {self.label}"

    class Meta:
        verbose_name_plural = "Question Choices"
        constraints = [
            models.UniqueConstraint(
                fields=["question", "label"],
                name="unique_label_per_question",
            ),
        ]


class Task(TimeStampedModel):
    """
    A set of tasks for the blueprint to run
    """

    blueprint_config = models.ForeignKey(
        "BlueprintConfig",
        on_delete=models.CASCADE,
        related_name="tasks",
    )
    command = models.JSONField(
        default=list,
    )  # ["just", "post-copy", "My Name"], str: run through the shell. list: run
    # directly.
    when = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self) -> str:
        return f"{self.command} for {self.blueprint_config.blueprint_version}:"

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "Tasks"
