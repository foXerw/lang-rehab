# 完整可运行示例：照着读。
def fizzbuzz(n):
    if n % 15 == 0: return "FizzBuzz"
    if n % 3 == 0: return "Fizz"
    if n % 5 == 0: return "Buzz"
    return str(n)

def sum_evens(limit):
    return sum(i for i in range(limit) if i % 2 == 0)


if __name__ == "__main__":
    for i in range(1, 6):
        print(fizzbuzz(i))    # 1, 2, Fizz, 4, Buzz
    print(sum_evens(10))      # 20
