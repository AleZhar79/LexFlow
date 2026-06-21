import pytest

from apps.projects.models import Project
from apps.tasks.models import Task


@pytest.mark.django_db
def test_create_task_and_subtask(auth_client, user):
    project = Project.objects.create(title="P", owner=user)
    resp = auth_client.post(
        "/api/v1/tasks/",
        {
            "project": project.id,
            "title": "Draft NDA",
            "priority": "high",
        },
        format="json",
    )
    assert resp.status_code == 201, resp.data
    task_id = resp.data["id"]

    resp = auth_client.post(
        "/api/v1/tasks/",
        {
            "project": project.id,
            "parent": task_id,
            "title": "Send NDA to counterparty",
        },
        format="json",
    )
    assert resp.status_code == 201, resp.data
    assert resp.data["is_subtask"] is True
    assert resp.data["parent"] == task_id


@pytest.mark.django_db
def test_subtask_must_be_same_project(auth_client, user):
    p1 = Project.objects.create(title="P1", owner=user)
    p2 = Project.objects.create(title="P2", owner=user)
    parent = Task.objects.create(project=p1, title="Parent")
    resp = auth_client.post(
        "/api/v1/tasks/",
        {"project": p2.id, "parent": parent.id, "title": "X"},
        format="json",
    )
    assert resp.status_code == 400


@pytest.mark.django_db
def test_nested_subtasks_rejected(auth_client, user):
    project = Project.objects.create(title="P", owner=user)
    parent = Task.objects.create(project=project, title="Parent")
    child = Task.objects.create(project=project, parent=parent, title="Child")
    resp = auth_client.post(
        "/api/v1/tasks/",
        {"project": project.id, "parent": child.id, "title": "Grandchild"},
        format="json",
    )
    assert resp.status_code == 400


@pytest.mark.django_db
def test_complete_task(auth_client, user):
    project = Project.objects.create(title="P", owner=user)
    task = Task.objects.create(project=project, title="Do thing")
    resp = auth_client.post(f"/api/v1/tasks/{task.id}/complete/")
    assert resp.status_code == 200
    assert resp.data["status"] == "done"
    assert resp.data["completed_at"] is not None
