from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    queryset = (
        Task.objects.select_related("project", "parent")
        .prefetch_related("assignees", "tags", "subtasks")
        .all()
    )
    serializer_class = TaskSerializer
    filterset_fields = (
        "project",
        "parent",
        "status",
        "priority",
        "assignees",
        "tags",
    )
    search_fields = ("title", "description")
    ordering_fields = ("id", "title", "due_date", "priority", "created_at")

    @action(detail=True, methods=["post"], url_path="complete")
    def complete(self, request, pk=None):
        task = self.get_object()
        task.status = Task.Status.DONE
        task.completed_at = timezone.now()
        task.save(update_fields=["status", "completed_at", "updated_at"])
        return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["get"], url_path="subtasks")
    def subtasks(self, request, pk=None):
        task = self.get_object()
        serializer = TaskSerializer(task.subtasks.all(), many=True)
        return Response(serializer.data)
