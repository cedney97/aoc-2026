from collections import Counter

from util.main import parse_file_to_lines

test_file = "day1/test.txt"
input_file = "day1/input.txt"
lines: list[str] = parse_file_to_lines(input_file)


def part_1():
    counter = Counter()
    for line in lines:
        counter[int(line)] += 1

    res = 1
    for x, _ in counter.most_common(3):
        res *= x

    print(res)


def part_2():
    counter = Counter()
    for line in lines:
        counter[int(line)] += 1

    res = 1
    i = 0
    for x, _ in reversed(counter.most_common()):
        if i >= 3:
            break
        res *= x
        i += 1

    print(res)


if __name__ == "__main__":
    part_2()
