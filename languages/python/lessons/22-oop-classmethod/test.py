from exercise import Counter

def test_from_list():
    assert Counter.from_list(['a','b','c']).count == 3
    assert Counter.from_list([]).count == 0
