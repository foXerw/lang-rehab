from exercise import reverse_string, shout


def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("abc") == "cba"
    assert reverse_string("") == ""

def test_shout():
    assert shout("hi") == "HI!"
    assert shout("hello") == "HELLO!"
