waypoint_distance = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def calc_distance(program):
    current = "r"
    distance = 0
    for instruction in program:
        step_distance = waypoint_distance[instruction] - waypoint_distance[current]
        if step_distance <= 0:
            step_distance += 6

        distance += step_distance
        current = instruction

    return distance;

def part1():
    with open("input.txt") as f:
        program = [char for char in f.read()]
    
    print(calc_distance(program))

def part2():
    with open("input.txt") as f:
        program = [char for char in f.read()]

    weighted_distance = waypoint_distance.copy()
    weighted_distance["r"] = 6

    ans = sorted(program, key=lambda x: weighted_distance[x], reverse=True)
    print(ans)
    print(calc_distance(ans))
    pass

if __name__ == "__main__":
    # part1()
    part2()