from exercise import top_char

def test_top_char():
    assert top_char('aabbb') == 'b'
    assert top_char('') is None
