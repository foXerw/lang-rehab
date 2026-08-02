def check_indentation(line):
    # TODO: return True if line uses spaces (not tabs) for indentation
    return line[:len(line) - len(line.lstrip())].count(' ') > 0 or line.lstrip() == line
