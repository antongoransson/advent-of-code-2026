from collections import Counter
import sys
sys.path.append('..')
import aoc


def solve_part_1(x):
    return x[-1][0]* x[-2][0]*x[-3][0]


def solve_part_2(x):
    return x[0][0]* x[1][0]*x[2][0]


def main():
    in_f = sys.argv[1] if len(sys.argv) == 2 else 'in.txt'
    with open(in_f) as f:
        in_data = aoc.get_ints(f.read())
    l = sorted([(k,v) for k,v in Counter(in_data).items()], key = lambda p: p[1])
    sol1 = solve_part_1(l)
    print(f'Part 1: {sol1}')

    sol2 = solve_part_2(l)
    print(f'Part 2: {sol2}')


if __name__ == "__main__":
    main()
