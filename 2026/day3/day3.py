# https://adventofcode.com/2026/day/3

def read_lines(filename="input.txt"):
    with open(f"2026/day3/{filename}", "r") as f:
        return [list(line.strip()) for line in f.readlines()]

def in_bounds(x,y,max_x,max_y):
    return x >= 0 and x < max_x and y >= 0 and y < max_y

def calc_squares(data, max_x, max_y):
    result = 0
    for y in range(max_y):
        for x in range(max_x):
            if data[y][x] == '#':
                size = 1
                while x + size < max_x and y + size < max_y:
                    if data[y][x+size] == '#' and data[y+size][x] == '#' and data[y+size][x+size] == '#':
                        result += 1
                    size += 1
    return result

def calc_squares_with_rotation(data, max_x, max_y):
    result = 0
    for y in range(max_y):
        for x in range(max_x):
            if data[y][x] == '#':
                for y2 in range(y, max_y):
                    for x2 in range(x+1, max_x):
                        if y2 == y and x2 == x:
                            continue
                        if data[y2][x2] == '#':
                            v1x, v1y = (x,y)
                            v2x, v2y = (x2, y2)
                            v3x, v3y = (x2-(y2-y),y2+(x2-x)) # (x2 - delta y, y2 + delta x)
                            v4x, v4y = (x-(y2-y), y+(x2-x)) # (x1 - delta y, y1 + delta x)
                            if in_bounds(v3x, v3y, max_x, max_y) and \
                                in_bounds(v4x, v4y, max_x, max_y) and \
                                data[v2y][v2x] == '#' and data[v3y][v3x] == '#' and data[v4y][v4x] == '#':
                                result += 1
    return result

def part1():
    data = read_lines()
    print(f"Part 1: {calc_squares(data, len(data), len(data[0]))}")

def part2():
    data = read_lines()
    print(f"Part 2: {calc_squares_with_rotation(data, len(data), len(data[0]))}")

if __name__ == "__main__":
    part1()
    part2()
