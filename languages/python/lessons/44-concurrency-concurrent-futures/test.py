from exercise import run_task

def test_run_task():
    assert run_task(lambda x: x * 2, 21) == 42
