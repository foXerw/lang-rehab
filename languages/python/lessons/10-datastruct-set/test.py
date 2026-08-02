from exercise import unique_sorted, common


def test_unique_sorted():
    assert unique_sorted([3, 1, 2, 3, 1]) == [1, 2, 3]
    assert unique_sorted([]) == []

def test_common():
    assert common([1, 2, 3], [2, 3, 4]) == [2, 3]
    assert common([], [1]) == []
