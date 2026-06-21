from django.db import models


class Tag(models.Model):
    """Reusable label for projects and tasks (e.g. 'urgent', 'NDA', 'litigation')."""

    name = models.CharField(max_length=64, unique=True)
    color = models.CharField(
        max_length=7,
        default="#3B82F6",
        help_text="Hex color, e.g. #FF0000",
    )
    description = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name
