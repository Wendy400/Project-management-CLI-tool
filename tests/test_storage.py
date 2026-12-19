from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import save_data, load_data


def test_save_and_load_data(tmp_path):
    # Create users
    user1 = User("Brian", "brian@gmail.com")
    user2 = User("Wendy", "wendy@gmail.com")

    users = [user1, user2]

    # Create a project
    project = Project(
        "Ecommerce Website",
        "Build an online shopping platform",
        "2027-02-15",
        user1
    )

    user1.add_project(project)
    projects = [project]

    # Create a task
    task = Task("Create product listing", project)
    task.add_contributor(user1)
    task.add_contributor(user2)

    project.add_task(task)
    tasks = [task]

    # Use a temporary JSON file
    filename = tmp_path / "database.json"

    # Save data
    save_data(users, projects, tasks, str(filename))

    # Load data
    loaded_users, loaded_projects, loaded_tasks = load_data(
        str(filename)
    )

    # Check users
    assert len(loaded_users) == 2
    assert loaded_users[0].name == "Brian"
    assert loaded_users[1].name == "Wendy"

    # Check projects
    assert len(loaded_projects) == 1
    assert loaded_projects[0].title == "Ecommerce Website"
    assert loaded_projects[0].user.email == "brian@gmail.com"

    # Check tasks
    assert len(loaded_tasks) == 1
    assert loaded_tasks[0].title == "Create product listing"
    assert loaded_tasks[0].status == "Pending"

    # Check task contributors
    assert len(loaded_tasks[0].contributors) == 2
    assert loaded_tasks[0].contributors[0].name == "Brian"
    assert loaded_tasks[0].contributors[1].name == "Wendy"

    # Check object relationships after loading
    assert loaded_projects[0] in loaded_users[0].projects
    assert loaded_tasks[0] in loaded_projects[0].tasks


def test_load_data_when_file_does_not_exist(tmp_path):
    filename = tmp_path / "missing.json"

    users, projects, tasks = load_data(str(filename))

    assert users == []
    assert projects == []
    assert tasks == []