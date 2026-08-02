from pathlib import Path

def join_paths(a, b): return str(Path(a) / b)

if __name__ == '__main__': print(join_paths('home', 'user'))
