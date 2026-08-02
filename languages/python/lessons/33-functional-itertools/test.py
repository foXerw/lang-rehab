from exercise import take_five

def test_take_five():
    assert take_five(range(100)) == [0,1,2,3,4]
    assert take_five(range(3)) == [0,1,2]
