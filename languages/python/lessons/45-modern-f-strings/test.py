from exercise import format_info

def test_format():
    assert format_info('Ada', 36) == 'Ada is 36 years old'
    assert format_info('X', 0) == 'X is 0 years old'
