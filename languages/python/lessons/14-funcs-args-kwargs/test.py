from exercise import count_all


def test_count_all():
    assert count_all(1, 2, 3) == 3
    assert count_all(a=1, b=2) == 2
    assert count_all(1, a=2) == 2
    assert count_all() == 0
