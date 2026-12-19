import sys
import main


def test_add_user_command(monkeypatch, capsys):
    users = []
    projects = []
    tasks = []

    # Replace database loading with empty lists
    monkeypatch.setattr(
        main, "load_data",
        lambda: (users, projects, tasks)
    )

    # Prevent changes to the actual JSON database
    monkeypatch.setattr(
        main, "save_data",
        lambda u, p, t: None
    )

    # Simulate the terminal command
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "add-user",
            "--name", "Brian",
            "--email", "brian@gmail.com"
        ]
    )

    main.main()

    captured = capsys.readouterr()

    assert len(users) == 1
    assert users[0].name == "Brian"
    assert users[0].email == "brian@gmail.com"
    assert "successfully" in captured.out.lower()


def test_list_users_command(monkeypatch, capsys):
    from models.user import User

    users = [
        User("Brian", "brian@gmail.com"),
        User("Wendy", "wendy@gmail.com")
    ]

    monkeypatch.setattr(
        main, "load_data",
        lambda: (users, [], [])
    )

    monkeypatch.setattr(
        sys,
        "argv",
        ["main.py", "list-users"]
    )

    main.main()

    captured = capsys.readouterr()

    assert "Brian" in captured.out
    assert "Wendy" in captured.out


def test_add_user_rejects_duplicate_email(monkeypatch, capsys):
    from models.user import User

    users = [
        User("Brian", "brian@gmail.com")
    ]

    monkeypatch.setattr(
        main, "load_data",
        lambda: (users, [], [])
    )

    monkeypatch.setattr(
        main, "save_data",
        lambda u, p, t: None
    )

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "add-user",
            "--name", "Another Brian",
            "--email", "brian@gmail.com"
        ]
    )

    main.main()

    captured = capsys.readouterr()

    assert len(users) == 1
    assert "already exists" in captured.out.lower()