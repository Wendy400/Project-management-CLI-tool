from datetime import date


class Project:
    # Class attribute: keeps track of project IDs
    project_count = 0

    def __init__(self, title, description, due_date, user):
        Project.project_count += 1

        self.project_id = Project.project_count
        self._title = title
        self.description = description
        self.due_date = due_date
        self.user = user
        self.tasks = []

    # Property getter
    @property
    def title(self):
        return self._title

    # Property setter
    @title.setter
    def title(self, new_title):
        if not new_title.strip():
            raise ValueError("Project title cannot be empty")

        self._title = new_title

    def add_task(self, task):
        self.tasks.append(task)

    def __str__(self):
        return (
            f"Project ID: {self.project_id} | "
            f"Title: {self.title} | "
            f"Owner: {self.user.name} | "
            f"Tasks: {len(self.tasks)}"
        )

    def __repr__(self):
        return (
            f"Project(id={self.project_id}, "
            f"title={self.title!r}, "
            f"owner={self.user.name!r})"
        )
