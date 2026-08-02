class Stack:
    def __init__(self): self._items = []
    def push(self, x): self._items.append(x)
    def __len__(self): return len(self._items)
    def __str__(self): return f'Stack({len(self._items)})'

if __name__ == '__main__':
    s = Stack(); s.push(1); print(len(s), str(s))
