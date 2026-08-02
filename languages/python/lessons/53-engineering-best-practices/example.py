def check_indentation(line):
    leading = line[:len(line) - len(line.lstrip())]
    return '\t' not in leading

if __name__ == '__main__': print(check_indentation('    code'))
