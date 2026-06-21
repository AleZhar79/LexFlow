from rest_framework import serializers

from .models import Reminder


class ReminderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reminder
        fields = (
            "id",
            "project",
            "task",
            "user",
            "message",
            "remind_at",
            "channel",
            "is_sent",
            "sent_at",
            "created_at",
        )
        read_only_fields = ("id", "is_sent", "sent_at", "created_at")
