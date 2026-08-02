from exercise import find_first

def test_find_first():
    assert find_first([1,2,3,2], 2) == 1
    assert find_first([1,2,3], 9) == -1
    assert find_first([], 1) == -1
