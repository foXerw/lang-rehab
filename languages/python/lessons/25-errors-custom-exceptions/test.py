from exercise import validate_age, InvalidAgeError
import pytest

def test_validate_age():
    assert validate_age(25) == 25
    with pytest.raises(InvalidAgeError):
        validate_age(-1)
