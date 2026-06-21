from rest_framework import serializers

from .models import Attachment


class AttachmentSerializer(serializers.ModelSerializer):
    uploaded_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Attachment
        fields = (
            "id",
            "project",
            "task",
            "file",
            "title",
            "kind",
            "description",
            "uploaded_by",
            "uploaded_at",
        )
        read_only_fields = ("id", "uploaded_by", "uploaded_at")

    def validate(self, attrs: dict) -> dict:
        if not attrs.get("project") and not attrs.get("task"):
            raise serializers.ValidationError(
                "Attachment must be linked to either a project or a task."
            )
        return attrs
