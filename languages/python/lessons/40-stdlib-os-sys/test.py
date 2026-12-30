from exercise import get_env

def test_get_env(monkeypatch):
    monkeypatch.delenv('NONEXISTENT_KEY', raising=False)
    monkeypatch.setenv('REHAB_SAMPLE', 'found')
    assert get_env('REHAB_SAMPLE') == 'found'
    assert get_env('NONEXISTENT_KEY') == 'N/A'
    assert get_env('NONEXISTENT_KEY', 'fallback') == 'fallback'
