from typing import Counter

from util.main import parse_file_to_lines

test_file = "day2/test.txt"
input_file = "day2/input.txt"
lines: list[str] = parse_file_to_lines(input_file)

waypoints = "roygbv"


def part_1(instr: str = lines[0]):
    instr_ind = 0
    dist = 0
    curr_ind = 1

    while instr_ind < len(instr):
        if waypoints[curr_ind] == instr[instr_ind]:
            instr_ind += 1
        dist += 1
        curr_ind += 1
        curr_ind %= len(waypoints)

    print("Instr Ind:", instr_ind)
    print("Curr Ind:", curr_ind)
    print("Distance:", dist)


def part_2():
    instr = lines[0]
    counted = Counter(instr)

    order = []
    list_waypoints = list(waypoints)
    waypoint = list_waypoints.pop(0)
    order.append((waypoint, counted[waypoint]))

    while list_waypoints:
        waypoint = list_waypoints.pop()
        order.append((waypoint, counted[waypoint]))

    order = [o for o in order if o[1] != 0]

    instr_ind = 0
    dist = 0
    curr_ind = 1

    while instr_ind < len(order):
        if waypoints[curr_ind] == order[instr_ind][0]:
            order[instr_ind] = (order[instr_ind][0], order[instr_ind][1] - 1)
        if order[instr_ind][1] == 0:
            order.pop(0)
        curr_ind += 1
        curr_ind %= len(waypoints)
        dist += 1

    print(dist)


if __name__ == "__main__":
    part_2()
