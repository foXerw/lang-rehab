import sys

def is_python_312_plus(): return sys.version_info >= (3, 12)

if __name__ == '__main__': print(is_python_312_plus())
