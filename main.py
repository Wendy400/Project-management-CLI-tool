import argparse

from rich.console import Console
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import save_data, load_data


console = Console()


def main():

    # Create the main argument parser
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI"
    )

    # Create subcommands
    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # ---------------- ADD USER ----------------
    add_user_parser = subparsers.add_parser(
        "add-user",
        help="Register a new user"
    )
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)

    # ---------------- LIST USERS ----------------
    subparsers.add_parser(
        "list-users",
        help="Display all registered users"
    )

    # ---------------- ADD PROJECT ----------------
    add_project_parser = subparsers.add_parser(
        "add-project",
        help="Create a new project"
    )
    add_project_parser.add_argument("--user", required=True)
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument(
        "--description",
        default=""
    )
    add_project_parser.add_argument(
        "--due-date",
        required=True
    )

    # ---------------- LIST PROJECTS ----------------
    list_projects_parser = subparsers.add_parser(
        "list-projects",
        help="Display all projects"
    )
    list_projects_parser.add_argument("--user")

    # ---------------- EDIT PROJECT ----------------
    edit_project_parser = subparsers.add_parser(
        "edit-project",
        help="Update an existing project"
    )
    edit_project_parser.add_argument(
        "--project-id",
        type=int,
        required=True
    )
    edit_project_parser.add_argument("--title")
    edit_project_parser.add_argument("--description")
    edit_project_parser.add_argument("--due-date")

    # ---------------- ADD TASK ----------------
    add_task_parser = subparsers.add_parser(
        "add-task",
        help="Create a new task"
    )
    add_task_parser.add_argument("--project", required=True)
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument(
        "--contributors",
        nargs="*",
        default=[],
        help="Names or emails of users assigned to the task"
    )

    # ---------------- LIST TASKS ----------------
    list_tasks_parser = subparsers.add_parser(
        "list-tasks",
        help="Display all tasks"
    )
    list_tasks_parser.add_argument("--project")

    # ---------------- COMPLETE TASK ----------------
    complete_task_parser = subparsers.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )
    complete_task_parser.add_argument(
        "--task-id",
        type=int,
        required=True
    )

    # ---------------- EDIT TASK ----------------
    edit_task_parser = subparsers.add_parser(
        "edit-task",
        help="Update an existing task"
    )

    edit_task_parser.add_argument(
        "--task-id",
        type=int,
        required=True
    )

    edit_task_parser.add_argument("--title")

    edit_task_parser.add_argument(
        "--status",
        choices=["Pending", "Completed"]
    )

    edit_task_parser.add_argument(
        "--contributors",
        nargs="*"
    )

    # Parse terminal arguments
    args = parser.parse_args()

    # Load existing data
    users, projects, tasks = load_data()

    # ---------------- COMMAND LOGIC ----------------

    # ADD USER
    if args.command == "add-user":

        existing_user = next(
            (u for u in users if u.email.lower() == args.email.lower()),
            None
        )

        if existing_user:
            console.print(
                "[red]A user with this email already exists![/red]"
            )
            return

        user = User(args.name, args.email)
        users.append(user)

        save_data(users, projects, tasks)

        console.print(
            f"[green]User {user.name} added successfully![/green]"
        )

    # LIST USERS
    elif args.command == "list-users":

        table = Table(title="Registered Users")

        table.add_column("Name")
        table.add_column("Email")
        table.add_column("Projects", justify="center")

        for user in users:
            table.add_row(
                user.name,
                user.email,
                str(len(user.projects))
            )

        console.print(table)

    # ADD PROJECT
    elif args.command == "add-project":

        user = next(
            (u for u in users if u.name.lower() == args.user.lower()),
            None
        )

        if user is None:
            console.print("[red]User not found![/red]")
            return

        project = Project(
            args.title,
            args.description,
            args.due_date,
            user
        )

        user.add_project(project)
        projects.append(project)

        save_data(users, projects, tasks)

        console.print("[green]Project added successfully![/green]")

    # LIST PROJECTS
    elif args.command == "list-projects":

        table = Table(title="Registered Projects")

        table.add_column("ID", justify="center")
        table.add_column("Title")
        table.add_column("Owner")
        table.add_column("Due Date")

        filtered_projects = projects

        if args.user:
            filtered_projects = [
                project for project in projects
                if project.user.name.lower() == args.user.lower()
            ]

        for project in filtered_projects:
            table.add_row(
                str(project.project_id),
                project.title,
                project.user.name,
                project.due_date
            )

        console.print(table)

    # EDIT PROJECT
    elif args.command == "edit-project":

        # Find the project using its ID
        project = next(
            (p for p in projects if p.project_id == args.project_id),
            None
        )

        if project is None:
            console.print("[red]Project not found![/red]")
            return

        # Check whether at least one field was provided
        if (
            args.title is None
            and args.description is None
            and args.due_date is None
        ):
            console.print(
                "[yellow]Provide at least one field to update![/yellow]"
            )
            return

        # Update the title
        if args.title is not None:
            try:
                project.title = args.title
            except ValueError as error:
                console.print(f"[red]{error}[/red]")
                return

        # Update the description
        if args.description is not None:
            project.description = args.description

        # Update the due date
        if args.due_date is not None:
            project.due_date = args.due_date

        save_data(users, projects, tasks)

        console.print("[green]Project updated successfully![/green]")

    # ADD TASK
    elif args.command == "add-task":

        project = next(
            (p for p in projects if p.title.lower() == args.project.lower()),
            None
        )

        if project is None:
            console.print("[red]Project not found![/red]")
            return

        # Validate contributors before creating the task
        contributors = []

        for name in args.contributors:
            user = next(
                (
                    u for u in users
                    if u.name.lower() == name.lower()
                    or u.email.lower() == name.lower()
                ),
                None
            )

            if user is None:
                console.print(
                    f"[red]User '{name}' not found! Task was not created.[/red]"
                )
                return

            if user not in contributors:
                contributors.append(user)

        task = Task(args.title, project)

        for user in contributors:
            task.add_contributor(user)

        project.add_task(task)
        tasks.append(task)

        save_data(users, projects, tasks)

        console.print("[green]Task added successfully![/green]")

    # LIST TASKS
    elif args.command == "list-tasks":

        table = Table(title="Registered Tasks")

        table.add_column("ID", justify="center")
        table.add_column("Title")
        table.add_column("Project")
        table.add_column("Status")
        table.add_column("Contributors")

        filtered_tasks = tasks

        if args.project:
            filtered_tasks = [
                task for task in tasks
                if task.project.title.lower() == args.project.lower()
            ]

        for task in filtered_tasks:

            contributor_names = ", ".join(
                user.name for user in task.contributors
            ) or "None"

            table.add_row(
                str(task.task_id),
                task.title,
                task.project.title,
                task.status,
                contributor_names
            )

        console.print(table)

    # COMPLETE TASK
    elif args.command == "complete-task":

        task = next(
            (t for t in tasks if t.task_id == args.task_id),
            None
        )

        if task is None:
            console.print("[red]Task not found![/red]")
            return

        task.complete_task()

        save_data(users, projects, tasks)

        console.print("[green]Task completed successfully![/green]")

            # EDIT TASK
    elif args.command == "edit-task":

        # Find the task using its ID
        task = next(
            (t for t in tasks if t.task_id == args.task_id),
            None
        )

        if task is None:
            console.print("[red]Task not found![/red]")
            return

        # Check whether at least one field was provided
        if (
            args.title is None
            and args.status is None
            and args.contributors is None
        ):
            console.print(
                "[yellow]Provide at least one field to update![/yellow]"
            )
            return

        # Update the task title
        if args.title is not None:
            try:
                task.title = args.title
            except ValueError as error:
                console.print(f"[red]{error}[/red]")
                return

        # Update task status
        if args.status is not None:
            task.status = args.status

        # Update contributors if provided
        if args.contributors is not None:

            new_contributors = []

            for name in args.contributors:
                user = next(
                    (
                        u for u in users
                        if u.name.lower() == name.lower()
                        or u.email.lower() == name.lower()
                    ),
                    None
                )

                if user is None:
                    console.print(
                        f"[red]User '{name}' not found! Task not updated.[/red]"
                    )
                    return

                if user not in new_contributors:
                    new_contributors.append(user)

            task.contributors = new_contributors

        # Save changes
        save_data(users, projects, tasks)

        console.print("[green]Task updated successfully![/green]")


if __name__ == "__main__":
    main()
