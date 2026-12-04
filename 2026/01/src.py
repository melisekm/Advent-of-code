from collections import Counter
from math import prod

from utils import aoc_part


def load_input(file_name="in.txt"):
    with open(file_name) as f:
        return [int(line) for line in f.readlines()]


@aoc_part(1)
def solve_pt1():
    return prod([x[0] for x in Counter(load_input()).most_common(3)])


@aoc_part(2)
def solve_pt2():
    return prod([x[0] for x in Counter(load_input()).most_common()[-3:]])


if __name__ == '__main__':
    solve_pt1()
    solve_pt2()
