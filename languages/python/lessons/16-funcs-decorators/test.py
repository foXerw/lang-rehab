from exercise import shout


@shout
def greet(name):
    return f"hello {name}"


def test_shout_decorator():
    assert greet("ada") == "HELLO ADA"
    assert greet("x") == "HELLO X"
