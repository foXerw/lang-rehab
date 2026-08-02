from exercise import fizzbuzz, sum_evens


def test_fizzbuzz():
    assert fizzbuzz(1) == "1"
    assert fizzbuzz(3) == "Fizz"
    assert fizzbuzz(5) == "Buzz"
    assert fizzbuzz(15) == "FizzBuzz"

def test_sum_evens():
    assert sum_evens(10) == 20   # 0+2+4+6+8
    assert sum_evens(0) == 0
    assert sum_evens(1) == 0
