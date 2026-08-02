from exercise import merge_dicts, value_list


def test_merge_dicts():
    assert merge_dicts({'a': 1}, {'b': 2}) == {'a': 1, 'b': 2}
    assert merge_dicts({'a': 1}, {'a': 2}) == {'a': 2}

def test_value_list():
    assert value_list({'x': 3, 'y': 1, 'z': 2}) == [3, 2, 1]
    assert value_list({}) == []
