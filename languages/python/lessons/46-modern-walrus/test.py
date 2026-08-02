from exercise import first_positive

def test_first_positive():
    assert first_positive([-1, -2, 3, 4]) == 3
    assert first_positive([-1]) is None
