from exercise import describe

def test_describe():
    assert describe(42) == 'int'
    assert describe('hi') == 'str'
    assert describe([1,2]) == 'other'
