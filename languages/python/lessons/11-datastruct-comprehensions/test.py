from exercise import squares, char_counts


def test_squares():
    assert squares(5) == [0, 1, 4, 9, 16]
    assert squares(0) == []

def test_char_counts():
    assert char_counts('aab') == {'a': 2, 'b': 1}
    assert char_counts('') == {}
