class InvalidAgeError(Exception): pass

def validate_age(age):
    if age < 0: raise InvalidAgeError('negative')
    return age

if __name__ == '__main__': print(validate_age(25))
