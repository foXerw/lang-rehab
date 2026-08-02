from exercise import filter_positive

def test_filter():
    assert filter_positive([-1, 2, -3, 4]) == [2, 4]
    assert filter_positive([]) == []
