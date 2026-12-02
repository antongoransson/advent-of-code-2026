from collections import defaultdict, Counter
from itertools import combinations, permutations, product
import regex as re
import sys
sys.path.append('..')
import aoc

pattern = "roygbv"
p = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5 }

def calc_program(p):
    prev = "r"
    t = 0
    for c in p:
        n = p[c]
        p_n = p[prev]
        if n <= p_n:
            n+=6
        d = n - p_n
        t += d
        prev = c
    return t

def solve_part_1(in_data):
    return calc_program(p)
    


def solve_part_2(in_data):
    ps = Counter(in_data)
    print(ps)
    return ps['r'] * 6 + 5 + (ps['v'] - 1) * 6 + 5 + (ps['b'] - 1) * 6 + 5 + (ps['g'] - 1) * 6 + 5 + (ps['y'] - 1) * 6+ 5 + (ps['o'] - 1) * 6 



def main():
    in_f = sys.argv[1] if len(sys.argv) == 2 else 'in.txt'
    with open(in_f) as f:
       # in_data = aoc.get_ints(f.read())
        in_data = [line.strip() for line in f][0]
    sol1 = solve_part_1(in_data)
    print(f'Part 1: {sol1}')

    sol2 = solve_part_2(in_data)
    print(f'Part 2: {sol2}')


if __name__ == "__main__":
    main()
