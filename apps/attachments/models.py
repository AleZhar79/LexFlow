from django.conf import settings
from django.db import models


def attachment_upload_to(instance: "Attachment", filename: str) -> str:
    if instance.project_id:
        return f"projects/{instance.project_id}/{filename}"
    if instance.task_id:
        return f"tasks/{instance.task_id}/{filename}"
    return f"misc/{filename}"


class Attachment(models.Model):
    """File attached to a project or task — documents, correspondence, etc."""

    class Kind(models.TextChoices):
        DOCUMENT = "document", "Document"
        CORRESPONDENCE = "correspondence", "Correspondence"
        CONTRACT = "contract", "Contract"
        IMAGE = "image", "Image"
        OTHER = "other", "Other"

    project = models.ForeignKey(
        "projects.Project",
        on_delete=models.CASCADE,
        related_name="attachments",
        null=True,
        blank=True,
    )
    task = models.ForeignKey(
        "tasks.Task",
        on_delete=models.CASCADE,
        related_name="attachments",
        null=True,
        blank=True,
    )
    file = models.FileField(upload_to=attachment_upload_to)
    title = models.CharField(max_length=255)
    kind = models.CharField(max_length=20, choices=Kind.choices, default=Kind.DOCUMENT)
    description = models.TextField(blank=True)
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="uploaded_attachments",
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-uploaded_at",)

    def __str__(self) -> str:
        return self.title
