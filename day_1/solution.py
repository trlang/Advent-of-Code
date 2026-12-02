from math import prod
from collections import Counter


def input_parser(file, elem_separator="\n"):
    with open(file, "r") as f:
        input = f.read()
    if elem_separator:
        return input.split(elem_separator)
    
    return input

file = "day_1/input.txt"

data = input_parser(file)

data = [int(i) for i in data]

counted_items = Counter(data)

sorted_counter = {key: value for key, value in sorted(counted_items.items(), key=lambda item: item[1])}


result_1 = prod([val for val in list(sorted_counter.keys())[-3:]])

print(f"Result part 1: {result_1}")


result_2 = prod([val for val in list(sorted_counter.keys())[:3]])

print(f"Result part 2: {result_2}")
