from rest_framework import serializers

from .models import Contact, Counterparty


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = (
            "id",
            "counterparty",
            "full_name",
            "position",
            "email",
            "phone",
            "is_primary",
            "notes",
        )


class CounterpartySerializer(serializers.ModelSerializer):
    contacts = ContactSerializer(many=True, read_only=True)

    class Meta:
        model = Counterparty
        fields = (
            "id",
            "name",
            "kind",
            "inn",
            "address",
            "website",
            "notes",
            "contacts",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")
