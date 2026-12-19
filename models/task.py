class Task:
    # Class attribute for generating task IDs
    task_count = 0

    def __init__(self, title, project):
        Task.task_count += 1

        self.task_id = Task.task_count
        self._title = title
        self.status = "Pending"
        self.project = project
        self.contributors = []

    # Property getter
    @property
    def title(self):
        return self._title

    # Property setter
    @title.setter
    def title(self, new_title):
        if not new_title.strip():
            raise ValueError("Task title cannot be empty")

        self._title = new_title

    def add_contributor(self, user):
        if user not in self.contributors:
            self.contributors.append(user)

    def complete_task(self):
        self.status = "Completed"

    def __str__(self):
        contributor_names = ", ".join(
            user.name for user in self.contributors
        )

        return (
            f"Task ID: {self.task_id} | "
            f"Title: {self.title} | "
            f"Status: {self.status} | "
            f"Contributors: {contributor_names or 'None'}"
        )

    def __repr__(self):
        return (
            f"Task(id={self.task_id}, "
            f"title={self.title!r}, "
            f"status={self.status!r})"
        )
