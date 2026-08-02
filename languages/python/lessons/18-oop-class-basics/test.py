from exercise import Greeter


def test_greet():
    assert Greeter('Ada').greet() == 'Hello, Ada!'
    assert Greeter('Linus').greet() == 'Hello, Linus!'
