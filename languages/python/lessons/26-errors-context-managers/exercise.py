class FakeFile:
    def __init__(self, name): self.name = name; self.opened = False
    def __enter__(self): self.opened = True; return self
    def __exit__(self, *args): self.opened = False
