def get_names(people):
    return [p['name'] for p in people]

def flatten(matrix):
    return [x for row in matrix for x in row]


if __name__ == '__main__':
    print(get_names([{'name': 'Ada'}, {'name': 'Linus'}]))
    print(flatten([[1, 2], [3, 4]]))
