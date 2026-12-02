# https://adventofcode.com/2026/day/2

from functools import cmp_to_key

WAYPOINTS = "roygbv"
color_priority = {'r': 6,'v': 5,'b': 4,'g': 3,'y': 2,'o': 1}

def read_input(filename="input.txt"):
    with open(f"2026/day2/{filename}", "r") as f:
        return f.read().strip()

def calc_distance(program):
    pos, result = 0, 0
    for p in program:
        wp = WAYPOINTS.index(p)
        if pos < wp:
            result += (wp-pos)
            pos = wp
        elif pos >= wp:
            result += (wp-pos) + 6
            pos = wp       
    return result

def rearrange_program(program):
    return sorted(list(program), key=cmp_to_key(compare))

def compare(a,b):
    if color_priority[a] < color_priority[b]:
        return 1
    elif color_priority[a] > color_priority[b]:
        return -1
    return 0

def part1():
    print(calc_distance(read_input()))

def part2():
    print(calc_distance(rearrange_program(read_input())))

if __name__ == "__main__":
    part1()
    part2()