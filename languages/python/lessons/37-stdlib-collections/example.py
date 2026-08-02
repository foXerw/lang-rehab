from collections import Counter

def top_char(s):
    if not s: return None
    return Counter(s).most_common(1)[0][0]

if __name__ == '__main__': print(top_char('aabbb'))
