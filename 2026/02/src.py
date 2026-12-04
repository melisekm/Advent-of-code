from functools import cache

from utils import aoc_part


def load_input(file_name="in.txt"):
    with open(file_name) as f:
        return list(f.read().strip())


waypoints = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'


@cache
def run(instruction: str, position: int):
    distance = 0
    while True:
        distance += 1
        position = (position + 1) % len(waypoints)
        char = waypoints[position]
        if char == instruction:
            return distance, position


@aoc_part(1)
def solve_pt1():
    program = load_input()
    position = 0
    res = 0
    for instruction in program:
        distance, position = run(instruction, position)
        res += distance
    return res


@aoc_part(2)
def solve_pt2():
    program = load_input()
    real_pos = 0
    out = 0
    while program:
        max_pos = res = max_dis = 0
        for i in set(program):
            dis, new_pos = run(i, real_pos)
            if dis > max_dis:
                max_dis = dis
                max_pos = new_pos
                res = i
        real_pos = max_pos
        program.remove(res)
        out += max_dis
    return out


if __name__ == '__main__':
    solve_pt1()
    solve_pt2()
