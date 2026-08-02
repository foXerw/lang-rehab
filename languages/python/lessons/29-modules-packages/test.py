from exercise import describe_imports

def test_describe():
    assert isinstance(describe_imports(), str)
    assert len(describe_imports()) > 0
