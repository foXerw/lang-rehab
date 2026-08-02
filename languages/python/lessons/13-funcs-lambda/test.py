from exercise import apply_twice


def test_apply_twice():
    assert apply_twice(lambda n: n + 1, 5) == 7
    assert apply_twice(lambda n: n * 2, 3) == 12
    assert apply_twice(lambda s: s + "!", "hi") == "hi!!"
