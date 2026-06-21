from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Project
from .serializers import ProjectGanttSerializer, ProjectSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = (
        Project.objects.select_related("owner")
        .prefetch_related("members", "counterparties", "tags", "tasks")
        .all()
    )
    serializer_class = ProjectSerializer
    filterset_fields = ("status", "priority", "owner", "members", "tags")
    search_fields = ("title", "code", "description")
    ordering_fields = ("id", "title", "deadline", "priority", "created_at")

    def perform_create(self, serializer) -> None:
        # If owner not explicitly set, default to current user
        if "owner" not in serializer.validated_data:
            serializer.save(owner=self.request.user)
        else:
            serializer.save()

    @action(detail=True, methods=["get"], url_path="gantt")
    def gantt(self, request, pk=None):
        project = self.get_object()
        return Response(ProjectGanttSerializer(project).data)

    @action(detail=False, methods=["get"], url_path="calendar")
    def calendar(self, request):
        """Returns projects with deadlines for calendar view."""
        qs = self.get_queryset().exclude(deadline__isnull=True)
        data = [
            {
                "id": p.id,
                "title": p.title,
                "deadline": p.deadline,
                "status": p.status,
                "priority": p.priority,
            }
            for p in qs
        ]
        return Response(data)
