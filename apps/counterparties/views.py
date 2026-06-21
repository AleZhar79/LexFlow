from rest_framework import viewsets

from .models import Contact, Counterparty
from .serializers import ContactSerializer, CounterpartySerializer


class CounterpartyViewSet(viewsets.ModelViewSet):
    queryset = Counterparty.objects.prefetch_related("contacts").all()
    serializer_class = CounterpartySerializer
    filterset_fields = ("kind",)
    search_fields = ("name", "inn", "address", "notes")
    ordering_fields = ("id", "name", "created_at")


class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.select_related("counterparty").all()
    serializer_class = ContactSerializer
    filterset_fields = ("counterparty", "is_primary")
    search_fields = ("full_name", "email", "phone", "position")
    ordering_fields = ("id", "full_name")
