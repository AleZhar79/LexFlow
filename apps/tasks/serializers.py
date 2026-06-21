from rest_framework import serializers

from apps.tags.serializers import TagSerializer
from apps.users.serializers import UserSerializer

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    assignees_detail = UserSerializer(source="assignees", many=True, read_only=True)
    tags_detail = TagSerializer(source="tags", many=True, read_only=True)
    subtasks_count = serializers.IntegerField(source="subtasks.count", read_only=True)
    is_subtask = serializers.BooleanField(read_only=True)

    class Meta:
        model = Task
        fields = (
            "id",
            "project",
            "parent",
            "title",
            "description",
            "status",
            "priority",
            "start_date",
            "due_date",
            "completed_at",
            "estimated_hours",
            "actual_hours",
            "assignees",
            "assignees_detail",
            "tags",
            "tags_detail",
            "subtasks_count",
            "is_subtask",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at", "completed_at")

    def validate(self, attrs: dict) -> dict:
        parent = attrs.get("parent")
        project = attrs.get("project")
        if parent and project and parent.project_id != project.id:
            raise serializers.ValidationError(
                "Parent task must belong to the same project."
            )
        if parent and parent.parent_id is not None:
            raise serializers.ValidationError(
                "Nested subtasks are not supported (max depth = 1)."
            )
        return attrs
