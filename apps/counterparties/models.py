from django.db import models


class Counterparty(models.Model):
    """A legal counterparty — company or individual the firm works with/against."""

    class Kind(models.TextChoices):
        COMPANY = "company", "Company"
        INDIVIDUAL = "individual", "Individual"
        GOVERNMENT = "government", "Government Body"

    name = models.CharField(max_length=255)
    kind = models.CharField(max_length=20, choices=Kind.choices, default=Kind.COMPANY)
    inn = models.CharField(max_length=20, blank=True, help_text="Tax ID")
    address = models.CharField(max_length=512, blank=True)
    website = models.URLField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("name",)
        indexes = [models.Index(fields=["name"]), models.Index(fields=["inn"])]

    def __str__(self) -> str:
        return self.name


class Contact(models.Model):
    """Person at a counterparty — point of contact."""

    counterparty = models.ForeignKey(
        Counterparty, on_delete=models.CASCADE, related_name="contacts"
    )
    full_name = models.CharField(max_length=255)
    position = models.CharField(max_length=150, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    is_primary = models.BooleanField(default=False)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ("-is_primary", "full_name")

    def __str__(self) -> str:
        return f"{self.full_name} ({self.counterparty.name})"
