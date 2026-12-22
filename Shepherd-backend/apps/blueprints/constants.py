"""
App-wide constants, enumerations, and Django field choices.

Docs: https://docs.djangoproject.com/en/stable/ref/models/fields/#choices

Rules:
    - Use TextChoices or IntegerChoices instead of plain tuples or string literals.
    - Never import models here — this file must be importable with no side effects.

Example:
    from django.db import models

    class PostStatus(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"
        ARCHIVED = "archived", "Archived"
"""

from django.db import models


class TechStacks(models.TextChoices):
    BACKEND = "backend", "Backend"
    FRONTEND = "frontend", "Frontend"
    UTILITY = "utility", "Utility"


class QuestionTypes(models.TextChoices):
    STRING = "str"
    BOOLEAN = "bool"
    MULTI_SELECT = "multi_select"
    SELECT = "select"