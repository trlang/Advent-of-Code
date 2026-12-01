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

counter = Counter(data)

sorted_counter = {k: v for k, v in sorted(counter.items(), key=lambda item: item[1])}

result = prod([val for val in list(sorted_counter.keys())[:3]])

print(f"Result: {result}")
