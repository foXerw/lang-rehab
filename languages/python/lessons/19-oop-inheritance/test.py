from exercise import Dog, Animal

def test_inheritance():
    assert Dog().speak() == 'Woof'
    assert Animal().speak() == '...'
    assert isinstance(Dog(), Animal)
