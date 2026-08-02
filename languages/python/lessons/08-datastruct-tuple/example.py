def swap_pair(pair):
    a, b = pair
    return (b, a)

def first_last(seq):
    return (seq[0], seq[-1])


if __name__ == '__main__':
    print(swap_pair((1, 2)))
    print(first_last([10, 20, 30]))
