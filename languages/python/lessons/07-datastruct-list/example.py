def sum_positive(lst):
    return sum(x for x in lst if x > 0)

def evens(lst):
    return [x for x in lst if x % 2 == 0]


if __name__ == "__main__":
    print(sum_positive([-1, 2, 3, -4, 5]))
    print(evens([1, 2, 3, 4, 5, 6]))
