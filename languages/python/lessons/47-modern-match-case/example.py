def describe(x):
    match x:
        case int(): return 'int'
        case str(): return 'str'
        case _: return 'other'

if __name__ == '__main__': print(describe(42), describe('hi'))
