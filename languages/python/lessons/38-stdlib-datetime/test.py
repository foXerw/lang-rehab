from exercise import days_between
from datetime import date

def test_days():
    assert days_between(date(2024,1,1), date(2024,1,11)) == 10
    assert days_between(date(2024,1,1), date(2024,1,1)) == 0
