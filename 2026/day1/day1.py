# https://adventofcode.com/2026/day/1

from functools import reduce

def read_lines(filename="input.txt"):
    with open(f"2026/day1/{filename}", "r") as f:
        countMap = dict()
        for line in f.readlines():
            num = int(line.strip())
            countMap[num] = countMap[num] + 1 if num in countMap else 1
        return countMap

def part1():
    data = read_lines()
    print(f"Part 1:", reduce(lambda a,b: a*b, [num for num, ct in list(sorted(data.items(), key=lambda item: item[1], reverse=True))[0:3]]))

def part2():
    data = read_lines()
    print(f"Part 2:", reduce(lambda a,b: a*b, [num for num, ct in list(sorted(data.items(), key=lambda item: item[1]))[0:3]]))

if __name__ == "__main__":
    part1()
    part2()
