from exercise import check_indentation

def test_check():
    assert check_indentation('    code') is True
    assert check_indentation('no indent') is True
