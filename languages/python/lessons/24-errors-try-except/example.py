def safe_int(s, default=0):
    try: return int(s)
    except ValueError: return default

if __name__ == '__main__': print(safe_int('42'), safe_int('abc'))
