from exercise import sum_positive, evens


def test_sum_positive():
    assert sum_positive([-1, 2, 3, -4, 5]) == 10
    assert sum_positive([]) == 0

def test_evens():
    assert evens([1, 2, 3, 4, 5, 6]) == [2, 4, 6]
    assert evens([]) == []
