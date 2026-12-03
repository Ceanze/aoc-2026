def count_squares(grid, x, y):
    count = 0
    for d in range(1, min(len(grid) - x, len(grid[0]) - y)):
        if (grid[x][y] == grid[x+d][y] == grid[x][y+d] == grid[x+d][y+d]):
            count += 1

    return count

def count_squares_rotated(grid, x, y):
    count = 0
    height, width = len(grid), len(grid[0])

    # The perpendicular side to (dx, dy) is (-dy, dx).
    for dx in range(1, min(width - x, height - y)):
        for dy in range(min(x, height - y - dx - 1) + 1):
            if (grid[y + dy][x + dx] == grid[y][x]
                    and grid[y + dy + dx][x + dx - dy] == grid[y][x]
                    and grid[y + dx][x - dy] == grid[y][x]):
                print(f"Found rotated square at ({x}, {y}) with vector ({dx}, {dy})")
                count += 1
                
    return count


def part1():
    with open("input.txt") as f:
        grid = [[char for char in line.strip()] for line in f.readlines()]

    count = 0
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            if grid[x][y] == "#":
                count += count_squares(grid, x, y)
            
    print(f"Total squares found: {count}")

def part2():
    with open("input.txt") as f:
        grid = [[char for char in line.strip()] for line in f.readlines()]

    count = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "#":
                print(f"Checking rotated squares at ({x}, {y})")
                count += count_squares_rotated(grid, x, y)
            
    print(f"Total squares found: {count}")
    pass

if __name__ == "__main__":
    # part1()
    part2()