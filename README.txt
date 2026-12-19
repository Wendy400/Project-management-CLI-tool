PYTHON PROJECT MANAGEMENT CLI DETAILED PROJECT DOCUMENTATION
================================

1. PROJECT OVERVIEW

The Python Project Management CLI is a command-line application that
allows users to manage users, projects, and tasks from a terminal.

The application supports: - Registering and listing users. - Creating,
viewing, and editing projects. - Creating, viewing, and editing tasks. -
Assigning multiple users as contributors to a task. - Marking tasks as
completed. - Saving application data to a JSON file and loading it when
the application runs.

The project was built to practise Python programming, object-oriented
programming, command-line application development, data persistence,
package management, and automated testing.

2. HOW THE APPLICATION IS ORGANIZED

The application is divided into modules and folders. This is called
modular programming: instead of putting every part of the application in
one large file, related code is grouped into separate files.

main.py The entry point of the application. It defines the command-line
interface, reads the user’s selected command and arguments, calls the
appropriate application logic, and displays results.

models/ Contains the classes that represent the main things managed by
the application.

    person.py
        Defines the Person parent class. It contains information shared by people,
        such as a name and email address.

    user.py
        Defines the User class. A User inherits common person information and
        can have projects associated with them.

    project.py
        Defines the Project class. A project has a title, description, due date,
        an owner, and a collection of tasks.

    task.py
        Defines the Task class. A task belongs to a project, has a title and
        status, and can have multiple contributors.

utils/ Contains supporting functions that are used by the application.

    storage.py
        Contains save_data() and load_data(). These functions convert application
        objects into JSON-compatible dictionaries, save them to a file, and
        reconstruct the objects when the application loads.

data/ Contains database.json, the file used to store application data.

tests/ Contains automated tests written with pytest. The tests check
whether the models, storage functions, and command-line operations
behave as expected.

Pipfile Lists the Python packages and development packages managed by
Pipenv.

Pipfile.lock Records the exact dependency versions resolved for the
environment, helping make installations more consistent.

.gitignore Lists files and folders Git should not track, such as Python
cache files, virtual environments, and local environment files.

README.md Gives a shorter introduction to the project and instructions
for installing and using it.

3. OBJECT-ORIENTED PROGRAMMING (OOP)

Object-oriented programming is a way of organizing software around
objects. An object combines data (attributes) and behaviour (methods).

For example, a User object can store a person’s name and email address
and can also have methods for managing that user’s projects.

CLASS A class is a blueprint used to create objects. The User class
describes what information and behaviour a user object should have.

OBJECT / INSTANCE An object is a specific instance created from a class.

    Example:
        user = User("Brian", "brian@gmail.com")

    Here, User is the class and user is an object created from that class.

ATTRIBUTES Attributes are variables that belong to an object or class.
For example, name and email are attributes of a Person or User object.

METHODS Methods are functions defined inside a class. For example,
add_project() is a method used to associate a project with a user.

4. INHERITANCE

Inheritance allows one class to reuse and extend the attributes and
methods of another class.

The class being inherited from is called the parent class or base class.
The class that inherits is called the child class or derived class.

In this project: - Person is the parent class. - User is the child
class.

Person contains common details such as name and email. User inherits
those details instead of having to define them again.

The declaration:

    class User(Person):

means that User inherits from Person.

THE super() FUNCTION The super() function gives a child class access to
methods from its parent class. In the User constructor,
super().__init__(name, email) calls the Person constructor to initialize
the shared name and email attributes.

WHY INHERITANCE IS USEFUL It reduces repeated code, encourages reuse,
and makes related classes easier to maintain. If common person
information needs to change, it can be updated in Person rather than
duplicated in several classes.

5. ENCAPSULATION, PROPERTIES, AND SETTERS

Encapsulation means keeping an object’s data and the operations that
manage that data together, while controlling how that data is accessed
or changed.

The Project and Task classes use an attribute named _title.

The single leading underscore is a Python convention. It communicates
that the attribute is intended for internal use. It does not make the
attribute completely private.

A property allows code to access a method as though it were an ordinary
attribute.

For example:

    @property
    def title(self):
        return self._title

This allows the title to be read using:

    project.title

A setter controls what happens when a value is assigned:

    @title.setter
    def title(self, new_title):
        if not new_title.strip():
            raise ValueError("Project title cannot be empty")
        self._title = new_title

This means the title can be updated using:

    project.title = "New Project Title"

but an empty or whitespace-only title is rejected.

WHY THIS IS USEFUL Validation is placed in the model itself. This helps
prevent invalid titles regardless of which part of the application
attempts to update them.

6. POLYMORPHISM

Polymorphism means “many forms”. In object-oriented programming, it
describes the ability for objects to provide their own implementation of
a common method or interface.

For example, different classes can define methods with the same name but
return different representations of their objects.

In this project, Person, User, Project, and Task define str() and repr()
methods. Each class formats its own information in a way that makes
sense for that object.

When Python calls str() or repr() on an object, it uses the
corresponding special method defined by that object’s class.

This is an example of method overriding: a child class can provide its
own implementation of a method inherited from a parent class.

7. UNDERSTANDING str() AND repr()

These are special methods in Python, sometimes called magic methods or
dunder methods. “Dunder” means double underscore.

str() The str() method provides a readable, user-friendly representation
of an object.

    It is used when str(object) is called or when an object is displayed using
    print().

    Example:
        print(user)

    Python calls the user's __str__() method and displays a readable result,
    such as:

        User: Brian | Email: brian@gmail.com | Projects: 0

    PURPOSE:
        To make object information easy for people to read.

repr() The repr() method provides a more detailed, developer-oriented
representation of an object.

    It is used by repr(object), and it is also commonly used when objects are
    inspected in the Python interpreter or inside collections.

    Example:
        repr(user)

    It may return:

        User(name='Brian', email='brian@gmail.com', projects=0)

    PURPOSE:
        To make it easier for developers to inspect and debug objects.
        A good repr is ideally unambiguous and, where practical, informative
        enough to help recreate the object.

THE DIFFERENCE str() focuses on readability for users. repr() focuses on
clarity and detail for developers.

    If a class does not define __str__(), Python can fall back to __repr__()
    when a string representation is requested.

8. CLASS ATTRIBUTES AND OBJECT ATTRIBUTES

An instance attribute belongs to an individual object. For example, each
task has its own title and status.

A class attribute belongs to the class and is shared by its instances.

The Project class uses:

    project_count = 0

The Task class uses:

    task_count = 0

When a new project or task is created, the relevant counter increases
and its value is assigned as that object’s ID.

This provides a simple way to assign IDs while the application is
running.

The storage loader also restores the counters using the highest IDs
loaded from the JSON file. This helps prevent newly created objects from
reusing IDs that already exist in the saved data.

9. OBJECT RELATIONSHIPS

The application demonstrates two important types of relationships.

ONE-TO-MANY One user can own multiple projects, while each project has
one owner.

    One project can contain multiple tasks, while each task belongs to one
    project.

    For example:
        Brian
          |-- Ecommerce Website
          |     |-- Create product listing
          |     |-- Add checkout
          |
          |-- CLI Project
                |-- Build command parser

MANY-TO-MANY A task can have multiple contributors, and one user can
contribute to multiple tasks.

    For example:
        Task A: Brian and Wendy
        Task B: Wendy and Annet

    Wendy contributes to both tasks.

    In this application, each Task object stores a list of contributor User
    objects. The add_contributor() method prevents the same user from being
    added more than once to the same task.

10. COMMAND-LINE INTERFACE AND ARGPARSE

A command-line interface (CLI) allows a user to interact with an
application by typing commands into a terminal instead of using
graphical buttons and windows.

This project uses Python’s built-in argparse module.

ARGPARSE argparse is a standard Python library for processing
command-line arguments. It helps define commands, options, required
values, data types, and help messages.

    For example:

        python main.py add-user --name "Brian" --email "brian@gmail.com"

    In this command:
    - python runs the Python interpreter.
    - main.py is the application entry point.
    - add-user selects the command.
    - --name supplies the user's name.
    - --email supplies the user's email address.

ARGUMENTS AND OPTIONS An argument is information supplied to a command.
Options such as –name and –email identify what a supplied value
represents.

SUBPARSERS argparse subparsers allow one main application to support
several commands. This project uses them to register add-user,
list-users, add-project, list-projects, edit-project, add-task,
list-tasks, complete-task, and edit-task.

–help argparse can automatically generate help information. Running:

        python main.py --help

    displays the available commands and their descriptions.

11. JSON AND DATA PERSISTENCE

JSON stands for JavaScript Object Notation. It is a lightweight text
format used to store and exchange structured data.

Although JSON originated from JavaScript, it is commonly used with
Python and many other programming languages.

This project stores data in:

    data/database.json

DATA PERSISTENCE Persistence means keeping data after a program has
stopped running. Without persistence, objects created in memory would
normally disappear when the application exits.

    The application uses JSON files to preserve users, projects, tasks,
    statuses, IDs, and contributor relationships between runs.

SERIALIZATION Serialization is the process of converting an object or
data structure into a format that can be stored or transmitted.

    The save_data() function converts application objects into dictionaries
    containing JSON-compatible values, then uses json.dump() to write them
    to a file.

DESERIALIZATION Deserialization is the reverse process: reading stored
data and rebuilding the data structures or objects.

    The load_data() function uses json.load() to read the JSON file. It then
    reconstructs User, Project, and Task objects and reconnects their
    relationships.

WHY STORE EMAILS AND IDS? JSON stores simple values such as strings and
numbers. Instead of attempting to store a direct Python object
reference, the application stores identifying values such as a user’s
email or a project’s ID.

    During loading, these values are used to find the corresponding objects and
    rebuild the relationships.

12. PYTHON, PIP, PIPENV, AND VIRTUAL ENVIRONMENTS

PYTHON Python is the programming language used to build the application.
It is a general-purpose language commonly used for automation, web
development, scripting, data processing, and software development.

PIP pip is Python’s package installer. It is used to install third-party
packages from the Python Package Index (PyPI) or other package sources.

    For example:

        pip install rich

    installs the Rich package into the active Python environment.

    pip can also install packages listed in a requirements file:

        pip install -r requirements.txt

    pip installs packages; it does not create or manage a project-specific
    virtual environment by itself.

PYPI PyPI stands for Python Package Index. It is the main public
repository where Python developers publish and share packages.

    Rich and pytest are examples of packages available through PyPI.

VIRTUAL ENVIRONMENT A virtual environment is an isolated Python
environment for a project. It has its own installed packages, separate
from packages used by other projects or the system Python installation.

    This is useful because two projects may need different versions of the
    same package. Isolating dependencies helps avoid conflicts.

PIPENV Pipenv is a tool that combines virtual environment management and
Python dependency management.

    It helps create and manage a virtual environment for a project, install
    packages, and record dependencies in Pipfile and Pipfile.lock.

    Pipenv uses pip behind the scenes to install packages, but provides
    additional project environment and dependency management features.

USEFUL PIPENV COMMANDS

    pipenv install
        Creates or uses the project's virtual environment and installs
        dependencies recorded in the Pipfile and lock file.

    pipenv install rich
        Installs Rich and records it as a project dependency.

    pipenv install --dev pytest
        Installs pytest as a development dependency, used for testing.

    pipenv shell
        Starts a shell inside the project's virtual environment.

    pipenv run python main.py --help
        Runs a command using the project's virtual environment without
        requiring the user to activate it first.

    pipenv run pytest
        Runs pytest using the project's virtual environment.

    pipenv --venv
        Displays the path to the virtual environment.

    pipenv --python 3.x
        Creates or configures an environment using an available Python version
        matching the specified version.

PIPFILE Pipfile describes the project’s dependencies and environment
configuration. It distinguishes normal application packages from
development packages.

PIPFILE.LOCK Pipfile.lock records exact resolved package versions and
dependency details. This improves consistency when the project is
installed on another machine.

13. TECHNOLOGIES AND LIBRARIES USED

PYTHON The main programming language. It provides the syntax, classes,
functions, file handling, exception handling, and standard library
features used by the application.

ARGPARSE A Python standard library module used to create and process the
CLI commands and their arguments.

JSON A data format used to save and reload application information.

RICH A third-party Python package used to improve terminal output. It
provides formatted text, tables, colours, and other terminal
presentation features.

    This project uses Rich tables to display information such as users,
    projects, and tasks in a clearer format.

PYTEST A third-party Python testing framework. It discovers and runs
automated tests and reports whether they pass or fail.

    Pytest supports fixtures, assertions, and other tools that make testing
    Python applications easier.

GIT Git is a version control system. It records changes to files over
time and makes it possible to review earlier versions, create branches,
and work safely on new features.

GITHUB GitHub is an online platform for hosting Git repositories. It
allows developers to store and share code, collaborate, review changes,
and manage project work.

14. AUTOMATED TESTING WITH PYTEST

Automated testing checks whether code behaves as expected without
requiring a developer to manually repeat every check.

This project uses pytest.

ASSERT The assert statement checks whether a condition is true.

    Example:

        assert user.name == "Brian"

    If the condition is false, pytest reports a failure.

FIXTURES A pytest fixture prepares reusable data or resources for tests.

    For example, a fixture can create a User object that several tests need.
    Pytest supplies the fixture to a test function when its name is included
    as a parameter.

pytest.raises() This checks that a particular exception is raised.

    Example:

        with pytest.raises(ValueError):
            project.title = ""

    This test passes when assigning an empty title raises ValueError.

tmp_path tmp_path is a built-in pytest fixture that supplies a temporary
directory for a test. It is useful for testing file operations without
changing the application’s real database.json file.

monkeypatch monkeypatch is a pytest fixture that temporarily replaces
attributes, functions, environment variables, or other values during a
test.

    In the CLI tests, it is used to replace load_data() and save_data() so
    tests do not modify the real application database.

capsys capsys captures output written to the terminal. A test can
inspect this output to check whether the application displayed the
expected message.

RUNNING THE TESTS

    pipenv run pytest

    Runs all tests.

    pipenv run pytest -v

    Runs all tests and displays the individual test names and results.

    pipenv run pytest tests/test_user.py -v

    Runs only the user model tests.

A passing test is reported as PASSED. A failing test is reported as
FAILED, along with information that helps identify the problem.

The project currently has 29 automated tests covering: - User model
behaviour. - Project model behaviour. - Task model behaviour. - JSON
saving and loading. - CLI operations.

15. GIT AND VERSION CONTROL

Git is a distributed version control system. It tracks changes in a
project’s files and helps developers manage different stages of
development.

A repository (repo) is a project tracked by Git.

A branch is a separate line of development. It allows a developer to
work on a feature without making changes directly to the main branch.

This project uses a feature branch named:

    feature-argparse

COMMON GIT COMMANDS

    git status
        Displays changed, staged, and untracked files.

    git add .
        Stages changes in the current directory for the next commit.

    git commit -m "Add CLI functionality"
        Saves a snapshot of the staged changes with a descriptive message.

    git branch
        Lists local branches.

    git checkout -b feature-argparse
        Creates and switches to a new branch. If the branch already exists,
        use git checkout feature-argparse to switch to it.

    git push -u origin feature-argparse
        Pushes the branch to the remote repository named origin and sets
        its upstream tracking branch.

Git manages the local repository. GitHub hosts the remote repository
online.

16. IMPORTANT PYTHON CONCEPTS USED IN THE PROJECT

LISTS A list is an ordered, changeable collection of items. The
application uses lists to hold users, projects, tasks, and contributors.

DICTIONARIES A dictionary stores information as key-value pairs. The
storage module uses dictionaries to represent objects in a
JSON-compatible structure.

FUNCTIONS Functions are reusable blocks of code that perform a
particular operation. save_data() and load_data() are examples.

CONDITIONALS Conditional statements such as if and else allow the
application to make decisions based on data or user input.

LOOPS Loops repeat operations over a collection. The application uses
loops to process users, projects, tasks, and contributors.

EXCEPTIONS Exceptions represent errors or unusual conditions during
program execution. The application handles conditions such as a missing
database file, invalid JSON, and invalid titles.

IMPORTS Import statements allow one Python module to use code defined in
another module or package. For example:

        from models.user import User

    makes the User class available in the file containing that statement.

17. HOW THE APPLICATION WORKS WHEN IT RUNS

A typical application run follows this general sequence:

1.  The user enters a command in the terminal.
2.  Python runs main.py.
3.  argparse identifies the command and reads its arguments.
4.  The application loads users, projects, and tasks from database.json.
5.  The relevant command logic performs the requested operation.
6.  The application displays a result in the terminal.
7.  When data has been changed, save_data() writes the updated
    information back to database.json.

This allows the user to close the application and return later without
losing previously saved information.

18. LIMITATIONS AND POSSIBLE FUTURE IMPROVEMENTS

The current project is a learning-focused CLI application. Possible
future improvements include:

-   Stronger validation of email addresses and dates.
-   More detailed handling of corrupted or incomplete JSON records.
-   Search and filtering by additional fields.
-   Deleting users, projects, and tasks safely.
-   More advanced task statuses and due-date reminders.
-   User authentication and access control.
-   A database such as SQLite or PostgreSQL instead of a JSON file.
-   More comprehensive tests for every CLI command and error condition.
-   A graphical user interface or web-based version.

19. CONCLUSION

This project demonstrates how Python can be used to build a structured,
modular command-line application.

It brings together object-oriented programming, inheritance,
encapsulation, polymorphism, file handling, JSON persistence,
command-line argument parsing, third-party packages, virtual
environments, version control, and automated testing.

The main learning outcome is understanding how separate Python concepts
and tools work together to create a practical application that can be
maintained, tested, and extended.
