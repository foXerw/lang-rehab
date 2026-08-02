from exercise import safe_int

def test_safe_int():
    assert safe_int('42') == 42
    assert safe_int('abc') == 0
    assert safe_int('abc', -1) == -1
