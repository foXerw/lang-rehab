def validate_package_name(name): return name.isidentifier()

if __name__ == '__main__': print(validate_package_name('mypackage'))
