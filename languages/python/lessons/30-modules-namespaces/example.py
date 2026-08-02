__all__ = ['visible']
def visible(): return 'exported'
def hidden(): return 'internal'
def get_visible(): return visible()

if __name__ == '__main__': print(get_visible())
