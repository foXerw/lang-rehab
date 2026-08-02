from exercise import greet


def test_greet():
    assert greet("World") == "Hello, World!"
    assert greet("Python") == "Hello, Python!"
