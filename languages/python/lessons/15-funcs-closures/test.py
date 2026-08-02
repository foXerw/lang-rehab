from exercise import make_adder


def test_make_adder():
    add5 = make_adder(5)
    assert add5(10) == 15
    add3 = make_adder(3)
    assert add3(7) == 10
