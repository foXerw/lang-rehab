from exercise import swap_pair, first_last


def test_swap_pair():
    assert swap_pair((1, 2)) == (2, 1)
    assert swap_pair(('a', 'b')) == ('b', 'a')

def test_first_last():
    assert first_last([10, 20, 30]) == (10, 30)
    assert first_last('hello') == ('h', 'o')
    assert first_last([42]) == (42, 42)
