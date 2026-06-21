from rest_framework import viewsets
from rest_framework.parsers import FormParser, MultiPartParser

from .models import Attachment
from .serializers import AttachmentSerializer


class AttachmentViewSet(viewsets.ModelViewSet):
    queryset = Attachment.objects.select_related("project", "task", "uploaded_by").all()
    serializer_class = AttachmentSerializer
    parser_classes = (MultiPartParser, FormParser)
    filterset_fields = ("project", "task", "kind", "uploaded_by")
    search_fields = ("title", "description")
    ordering_fields = ("id", "uploaded_at", "title")

    def perform_create(self, serializer) -> None:
        serializer.save(uploaded_by=self.request.user)
