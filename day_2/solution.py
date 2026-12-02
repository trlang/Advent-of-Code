file = "day_2/test_input.txt"

with open("day_2/input.txt", "r") as f:
    program = f.read()


waypoints = "rvbgyo"

def calc_distance(program):
    total_distance = 0
    prev_i = 0

    for point in program:
        curr_i = waypoints.index(point)
        
        if curr_i > prev_i:
            distance = curr_i-prev_i

        else:
            distance = 6-prev_i + curr_i

        prev_i = curr_i
        total_distance += distance

    return total_distance


print("1:", calc_distance(program))

program2 = ''.join(sorted(program, key=waypoints.index))
print("2:", calc_distance(program2))