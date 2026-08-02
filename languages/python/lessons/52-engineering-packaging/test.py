from exercise import validate_package_name

def test_validate():
    assert validate_package_name('mypackage') is True
    assert validate_package_name('123bad') is False
    assert validate_package_name('my_package') is True
