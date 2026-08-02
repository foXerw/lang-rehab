def shout(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper


if __name__ == '__main__':
    @shout
    def greet(name):
        return f"hello {name}"
    print(greet("ada"))  # HELLO ADA
