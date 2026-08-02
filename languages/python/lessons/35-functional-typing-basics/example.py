def find_first(lst, target):
    for i, v in enumerate(lst):
        if v == target: return i
    return -1

if __name__ == '__main__': print(find_first([1,2,3], 2))
