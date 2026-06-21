from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user — can act as Assignee on tasks/projects."""

    class Role(models.TextChoices):
        ADMIN = "admin", "Administrator"
        LAWYER = "lawyer", "Lawyer"
        PARALEGAL = "paralegal", "Paralegal"
        VIEWER = "viewer", "Viewer"

    middle_name = models.CharField(max_length=150, blank=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.LAWYER)
    phone = models.CharField(max_length=30, blank=True)
    position = models.CharField(max_length=150, blank=True, help_text="Job title")

    class Meta:
        ordering = ("username",)

    def __str__(self) -> str:
        return self.get_full_name() or self.username
