from exercise import is_main

def test_is_main():
    assert is_main() == (__name__ == '__main__')
