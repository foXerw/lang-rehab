from exercise import join_paths

def test_join():
    r = join_paths('home', 'user')
    assert 'home' in r and 'user' in r
