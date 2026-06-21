from django.conf import settings
from django.db import models


class Reminder(models.Model):
    """A reminder linked to a task or project, fired at `remind_at`."""

    class Channel(models.TextChoices):
        EMAIL = "email", "Email"
        PUSH = "push", "Push"
        IN_APP = "in_app", "In-App"

    project = models.ForeignKey(
        "projects.Project",
        on_delete=models.CASCADE,
        related_name="reminders",
        null=True,
        blank=True,
    )
    task = models.ForeignKey(
        "tasks.Task",
        on_delete=models.CASCADE,
        related_name="reminders",
        null=True,
        blank=True,
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reminders",
    )
    message = models.CharField(max_length=512)
    remind_at = models.DateTimeField()
    channel = models.CharField(max_length=10, choices=Channel.choices, default=Channel.IN_APP)
    is_sent = models.BooleanField(default=False)
    sent_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("remind_at",)
        indexes = [
            models.Index(fields=["remind_at", "is_sent"]),
            models.Index(fields=["user", "is_sent"]),
        ]

    def __str__(self) -> str:
        return f"{self.remind_at:%Y-%m-%d %H:%M} — {self.message[:40]}"
