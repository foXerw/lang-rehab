from exercise import Stack

def test_stack_dunders():
    s = Stack(); s.push(1); s.push(2)
    assert len(s) == 2
    assert str(s) == 'Stack(2)'
