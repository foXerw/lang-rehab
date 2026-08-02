class FakeFile:
    def __init__(self, name): self.name = name; self.opened = False
    def __enter__(self): self.opened = True; return self
    def __exit__(self, *args): self.opened = False

if __name__ == '__main__':
    with FakeFile('x') as f: print(f.name, f.opened)
