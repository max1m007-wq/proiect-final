from app import greet


def test_greet():
    assert greet("Git") == "Hello, Git!"
