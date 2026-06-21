from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "status", "priority", "owner", "deadline")
    list_filter = ("status", "priority")
    search_fields = ("title", "code", "description")
    filter_horizontal = ("members", "counterparties", "tags")
    date_hierarchy = "created_at"
