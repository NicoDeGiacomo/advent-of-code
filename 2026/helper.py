import requests
from secrets import SESSION

def get_data(day: int):
    r = requests.get(f"https://adventofcode.com/2026/day/{day}/input", headers = {'Cookie': f'session={SESSION}'})
    r.raise_for_status()
    return r.text.strip()

def data_to_int_list(data):
    return list(map(int, data.strip().split("\n")))

def data_to_str_list(data):
    return list(data)

def print_matrix(matrix):
    for l in matrix:
        for c in l:
            print(c, end="")
        print()
    print()

# todo: make helper one outside file and _secrets a explicit template of secrets.py that is not commited
