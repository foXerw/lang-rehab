from exercise import get_env

def test_get_env():
    assert get_env('NONEXISTENT_KEY') == 'N/A'
    assert get_env('NONEXISTENT_KEY', 'fallback') == 'fallback'
