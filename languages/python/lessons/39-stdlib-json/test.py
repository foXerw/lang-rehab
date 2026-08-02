from exercise import parse_value

def test_parse():
    assert parse_value('42') == 42
    assert parse_value('[1,2,3]') == [1,2,3]
    assert parse_value('{"a":1}') == {'a':1}
