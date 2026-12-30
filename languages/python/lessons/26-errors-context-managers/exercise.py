class FakeFile:
    def __init__(self, name): self.name = name; self.opened = False
    def __enter__(self):
        # TODO
        return self
    def __exit__(self, *args):
        # TODO
        pass
