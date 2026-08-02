from exercise import identity

def test_identity():
    assert identity(42) == 42
    assert identity('hi') == 'hi'
