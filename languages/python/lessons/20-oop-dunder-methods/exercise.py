class Stack:
    def __init__(self): self._items = []
    def push(self, x): self._items.append(x)
    def __len__(self): return len(self._items)
    def __str__(self): return f'Stack({len(self._items)})'
