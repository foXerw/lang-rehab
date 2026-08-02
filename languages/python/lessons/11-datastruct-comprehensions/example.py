def squares(n):
    return [i ** 2 for i in range(n)]

def char_counts(s):
    return {c: s.count(c) for c in set(s)}


if __name__ == '__main__':
    print(squares(5))
    print(char_counts('aab'))
