import json

def parse_value(s): return json.loads(s)

if __name__ == '__main__': print(parse_value('[1,2,3]'))
