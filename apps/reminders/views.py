from django.utils import timezone
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Reminder
from .serializers import ReminderSerializer


class ReminderViewSet(viewsets.ModelViewSet):
    queryset = Reminder.objects.select_related("user", "project", "task").all()
    serializer_class = ReminderSerializer
    filterset_fields = ("user", "project", "task", "channel", "is_sent")
    search_fields = ("message",)
    ordering_fields = ("id", "remind_at", "created_at")

    def perform_create(self, serializer) -> None:
        if "user" not in serializer.validated_data:
            serializer.save(user=self.request.user)
        else:
            serializer.save()

    @action(detail=False, methods=["get"], url_path="upcoming")
    def upcoming(self, request):
        qs = self.get_queryset().filter(
            user=request.user, is_sent=False, remind_at__gte=timezone.now()
        )
        return Response(ReminderSerializer(qs, many=True).data)
