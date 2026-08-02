class Counter:
    def __init__(self, count=0): self.count = count
    @classmethod
    def from_list(cls, items): return cls(len(items))

if __name__ == '__main__': print(Counter.from_list(['a','b']).count)
