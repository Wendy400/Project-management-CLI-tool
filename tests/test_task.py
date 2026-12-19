import pytest

from models.user import User
from models.project import Project
from models.task import Task


@pytest.fixture
def user():
    return User("Brian", "brian@gmail.com")


@pytest.fixture
def project(user):
    return Project(
        "Ecommerce Website",
        "Build an online shopping platform",
        "2027-02-15",
        user
    )


@pytest.fixture
def task(project):
    return Task("Create product listing", project)


def test_task_creation(task, project):
    assert task.title == "Create product listing"
    assert task.status == "Pending"
    assert task.project == project


def test_task_starts_with_empty_contributors(task):
    assert task.contributors == []


def test_add_contributor(task, user):
    task.add_contributor(user)

    assert user in task.contributors
    assert len(task.contributors) == 1


def test_prevent_duplicate_contributors(task, user):
    task.add_contributor(user)
    task.add_contributor(user)

    assert len(task.contributors) == 1


def test_complete_task(task):
    task.complete_task()

    assert task.status == "Completed"


def test_task_title_update(task):
    task.title = "Updated product listing"

    assert task.title == "Updated product listing"


def test_task_title_cannot_be_empty(task):
    with pytest.raises(ValueError):
        task.title = ""


def test_task_string_representation(task):
    assert str(task) == (
        f"Task ID: {task.task_id} | "
        "Title: Create product listing | "
        "Status: Pending | "
        "Contributors: None"
    )


def test_task_repr(task):
    assert repr(task) == (
        f"Task(id={task.task_id}, "
        "title='Create product listing', "
        "status='Pending')"
    )


def test_task_id_increments(project):
    first_task = Task("First Task", project)
    second_task = Task("Second Task", project)

    assert second_task.task_id == first_task.task_id + 1