from exercise import even_gen


def test_even_gen():
    assert list(even_gen(6)) == [0, 2, 4]
    assert list(even_gen(0)) == []
    assert list(even_gen(1)) == [0]
    assert list(even_gen(7)) == [0, 2, 4, 6]
