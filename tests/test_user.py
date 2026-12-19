
from models.user import User
from models.person import Person


def test_user_creation():
    user = User("Brian", "brian@gmail.com")

    assert user.name == "Brian"
    assert user.email == "brian@gmail.com"


def test_user_inherits_from_person():
    user = User("Brian", "brian@gmail.com")

    assert isinstance(user, Person)


def test_user_starts_with_empty_projects():
    user = User("Brian", "brian@gmail.com")

    assert user.projects == []


def test_add_project_to_user():
    user = User("Brian", "brian@gmail.com")

    project = "Ecommerce Website"

    user.add_project(project)

    assert project in user.projects
    assert len(user.projects) == 1


def test_user_string_representation():
    user = User("Brian", "brian@gmail.com")

    assert str(user) == (
        "User: Brian | Email: brian@gmail.com | Projects: 0"
    )


def test_user_repr():
    user = User("Brian", "brian@gmail.com")

    assert repr(user) == (
        "User(name='Brian', email='brian@gmail.com', projects=0)"
    )
