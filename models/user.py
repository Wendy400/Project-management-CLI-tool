from models.person import Person

class User(Person):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []


    def add_project(self, project):
        self.projects.append(project)

    def __str__(self):
        return f"User: {self.name} | Email: {self.email} | Projects: {len(self.projects)}"  

    def __repr__(self):
     return (
        f"User(name={self.name!r}, "
        f"email={self.email!r}, "
        f"projects={len(self.projects)})"
    )       

