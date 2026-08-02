from typing import TypeVar
T = TypeVar('T')

def identity(x: T) -> T: return x

if __name__ == '__main__': print(identity(42))
