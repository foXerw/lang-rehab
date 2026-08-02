import os

def get_env(key, default='N/A'): return os.environ.get(key, default)

if __name__ == '__main__': print(get_env('PATH', 'not set'))
