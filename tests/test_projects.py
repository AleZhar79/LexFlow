import pytest

from apps.projects.models import Project


@pytest.mark.django_db
def test_create_project(auth_client, user):
    resp = auth_client.post(
        "/api/v1/projects/",
        {
            "title": "M&A Deal",
            "code": "LEX-2026-001",
            "description": "Acquisition of TargetCo",
            "priority": "high",
            "status": "active",
            "owner": user.id,
        },
        format="json",
    )
    assert resp.status_code == 201, resp.data
    assert resp.data["title"] == "M&A Deal"
    assert Project.objects.count() == 1


@pytest.mark.django_db
def test_list_projects_paginated(auth_client, user):
    for i in range(3):
        Project.objects.create(title=f"P{i}", owner=user)
    resp = auth_client.get("/api/v1/projects/")
    assert resp.status_code == 200
    assert resp.data["count"] == 3
    assert len(resp.data["results"]) == 3


@pytest.mark.django_db
def test_project_filter_by_status(auth_client, user):
    Project.objects.create(title="A", owner=user, status="active")
    Project.objects.create(title="B", owner=user, status="draft")
    resp = auth_client.get("/api/v1/projects/?status=active")
    assert resp.status_code == 200
    assert resp.data["count"] == 1
    assert resp.data["results"][0]["title"] == "A"


@pytest.mark.django_db
def test_project_gantt_endpoint(auth_client, user):
    project = Project.objects.create(title="P", owner=user)
    resp = auth_client.get(f"/api/v1/projects/{project.id}/gantt/")
    assert resp.status_code == 200
    assert resp.data["id"] == project.id
    assert "tasks" in resp.data
