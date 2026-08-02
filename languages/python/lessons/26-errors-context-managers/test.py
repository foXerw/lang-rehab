from exercise import FakeFile

def test_context():
    with FakeFile('x') as f:
        assert f.opened is True
    assert f.opened is False
