from rest_framework import serializers

from apps.tags.serializers import TagSerializer
from apps.users.serializers import UserSerializer

from .models import Project


class ProjectSerializer(serializers.ModelSerializer):
    owner_detail = UserSerializer(source="owner", read_only=True)
    members_detail = UserSerializer(source="members", many=True, read_only=True)
    tags_detail = TagSerializer(source="tags", many=True, read_only=True)
    tasks_count = serializers.IntegerField(source="tasks.count", read_only=True)

    class Meta:
        model = Project
        fields = (
            "id",
            "title",
            "code",
            "description",
            "status",
            "priority",
            "start_date",
            "deadline",
            "owner",
            "owner_detail",
            "members",
            "members_detail",
            "counterparties",
            "tags",
            "tags_detail",
            "tasks_count",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")


class ProjectGanttSerializer(serializers.ModelSerializer):
    """Minimal payload for Gantt-chart rendering."""

    tasks = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ("id", "title", "start_date", "deadline", "status", "tasks")

    def get_tasks(self, obj: Project) -> list[dict]:
        return [
            {
                "id": t.id,
                "title": t.title,
                "start_date": t.start_date,
                "due_date": t.due_date,
                "status": t.status,
                "parent": t.parent_id,
            }
            for t in obj.tasks.all()
        ]
