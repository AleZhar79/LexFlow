from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "project", "parent", "status", "priority", "due_date")
    list_filter = ("status", "priority")
    search_fields = ("title", "description")
    filter_horizontal = ("assignees", "tags")
    autocomplete_fields = ("parent",)
    raw_id_fields = ("project",)
