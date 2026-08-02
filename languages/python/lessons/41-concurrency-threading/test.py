from exercise import run_in_thread

def test_run_in_thread():
    result = []
    run_in_thread(lambda: result.append(42))
    assert result == [42]
