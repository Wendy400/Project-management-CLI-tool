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


def test_project_creation(project, user):
    assert project.title == "Ecommerce Website"
    assert project.description == "Build an online shopping platform"
    assert project.due_date == "2027-02-15"
    assert project.user == user


def test_project_starts_with_empty_tasks(project):
    assert project.tasks == []


def test_add_task_to_project(project):
    task = Task("Create product listing", project)

    project.add_task(task)

    assert task in project.tasks
    assert len(project.tasks) == 1


def test_project_title_update(project):
    project.title = "Updated Ecommerce Website"

    assert project.title == "Updated Ecommerce Website"


def test_project_title_cannot_be_empty(project):
    with pytest.raises(ValueError):
        project.title = ""


def test_project_string_representation(project):
    assert str(project) == (
        f"Project ID: {project.project_id} | "
        "Title: Ecommerce Website | "
        "Owner: Brian | "
        "Tasks: 0"
    )


def test_project_repr(project):
    assert repr(project) == (
        f"Project(id={project.project_id}, "
        "title='Ecommerce Website', "
        "owner='Brian')"
    )


def test_project_id_increments(user):
    first_project = Project("First Project", "", "2027-02-15", user)
    second_project = Project("Second Project", "", "2027-03-15", user)

    assert second_project.project_id == first_project.project_id + 1
