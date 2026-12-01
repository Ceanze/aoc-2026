def part1():
    with open("input.txt") as f:
        data = f.read()

    data = data.splitlines()

    counts = {}

    for line in data:
        if line not in counts:
            counts[line] = 0
        counts[line] += 1

    top_three_keys = sorted(counts, key=counts.get, reverse=True)[:3]

    result = 1
    for key in top_three_keys:
        result *= int(key)
    print(result)

def part2():
    with open("input.txt") as f:
        data = f.read()

    data = data.splitlines()

    counts = {}

    for line in data:
        if line not in counts:
            counts[line] = 0
        counts[line] += 1

    top_three_keys = sorted(counts, key=counts.get, reverse=False)[:3]

    result = 1
    for key in top_three_keys:
        result *= int(key)
    print(result)
    

if __name__ == "__main__":
    part1()