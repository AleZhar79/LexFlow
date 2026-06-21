import pytest

from apps.counterparties.models import Contact, Counterparty


@pytest.mark.django_db
def test_create_counterparty_with_contacts(auth_client):
    resp = auth_client.post(
        "/api/v1/counterparties/",
        {
            "name": "ACME Corp",
            "kind": "company",
            "inn": "7701234567",
            "website": "https://acme.example.com",
        },
        format="json",
    )
    assert resp.status_code == 201, resp.data
    cp_id = resp.data["id"]

    resp = auth_client.post(
        "/api/v1/contacts/",
        {
            "counterparty": cp_id,
            "full_name": "John Doe",
            "position": "CEO",
            "email": "john@acme.example.com",
            "is_primary": True,
        },
        format="json",
    )
    assert resp.status_code == 201, resp.data
    assert Counterparty.objects.count() == 1
    assert Contact.objects.count() == 1


@pytest.mark.django_db
def test_search_counterparty_by_name(auth_client):
    Counterparty.objects.create(name="ACME Corp", kind="company")
    Counterparty.objects.create(name="Globex Inc", kind="company")
    resp = auth_client.get("/api/v1/counterparties/?search=ACME")
    assert resp.status_code == 200
    assert resp.data["count"] == 1
