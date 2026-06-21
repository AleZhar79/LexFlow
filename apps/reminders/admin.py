from django.contrib import admin

from .models import Reminder


@admin.register(Reminder)
class ReminderAdmin(admin.ModelAdmin):
    list_display = ("remind_at", "user", "channel", "is_sent", "project", "task")
    list_filter = ("channel", "is_sent")
    search_fields = ("message",)
    date_hierarchy = "remind_at"
