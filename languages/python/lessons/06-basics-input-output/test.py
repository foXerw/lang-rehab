from exercise import format_temperature, word_count


def test_format_temperature():
    assert format_temperature(0) == "0°C = 32°F"
    assert format_temperature(100) == "100°C = 212°F"

def test_word_count():
    assert word_count("hello world") == 2
    assert word_count("one") == 1
    assert word_count("") == 0
