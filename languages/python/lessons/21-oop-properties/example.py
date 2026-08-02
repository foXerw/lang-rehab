class Temperature:
    def __init__(self, celsius): self._celsius = celsius
    @property
    def fahrenheit(self): return self._celsius * 9 / 5 + 32

if __name__ == '__main__': print(Temperature(0).fahrenheit)
