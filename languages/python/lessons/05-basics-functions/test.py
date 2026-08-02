from exercise import power, safe_divide


def test_power():
    assert power(2, 3) == 8
    assert power(5) == 25       # 默认 exp=2
    assert power(10, 0) == 1

def test_safe_divide():
    assert safe_divide(10, 2) == 5.0
    assert safe_divide(10, 0) is None
