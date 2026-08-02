from exercise import get_names, flatten


def test_get_names():
    assert get_names([{'name': 'Ada'}, {'name': 'Linus'}]) == ['Ada', 'Linus']
    assert get_names([]) == []

def test_flatten():
    assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]
    assert flatten([]) == []
