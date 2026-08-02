from exercise import get_python_version

def test_version():
    v = get_python_version()
    assert isinstance(v, str)
    assert v[0].isdigit()
