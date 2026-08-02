from exercise import assert_positive
import pytest

def test_assert_positive():
    assert assert_positive(5) == 5
    with pytest.raises(AssertionError):
        assert_positive(-1)
