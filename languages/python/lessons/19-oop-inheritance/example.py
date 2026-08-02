class Animal:
    def speak(self): return '...'
class Dog(Animal):
    def speak(self): return 'Woof'

if __name__ == '__main__': print(Dog().speak())
