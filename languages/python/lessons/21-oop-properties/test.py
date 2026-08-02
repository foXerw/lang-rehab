from exercise import Temperature

def test_fahrenheit():
    assert Temperature(0).fahrenheit == 32.0
    assert Temperature(100).fahrenheit == 212.0
