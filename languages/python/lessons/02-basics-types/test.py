from exercise import type_name


def test_type_name():
    assert type_name(42) == "int"
    assert type_name(3.14) == "float"
    assert type_name("hi") == "str"
    assert type_name(True) == "bool"
    assert type_name([1, 2]) == "other"
