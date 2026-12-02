import itertools

# Parser
parsedInput = []
with open("input.txt", "r") as puzzleInput:
    for line in puzzleInput.readlines():
        parsedInput.append(line.strip())

# Functions
def next_longest_waypoint(previous_waypoint):
    waypoints = "roygbv"
    if previous_waypoint is None:
        new_waypoint = "r"
    else:
        prev_wp_index = waypoints.index(previous_waypoint)
        i = 1
        new_waypoint = waypoints[(prev_wp_index - i) % len(waypoints)]
        while new_waypoint not in counts:
            i += 1
            new_waypoint = waypoints[(prev_wp_index - i) % len(waypoints)]

    longest_sequence.append(counts[new_waypoint] * new_waypoint)
    del counts[new_waypoint]
    return new_waypoint
# Program
waypoints = itertools.cycle("roygbv")
current_position = 0
current_waypoint = next(waypoints)
sequence = parsedInput[0]
# Longest sequence
longest_sequence: list[str] = []
counts = {}
for instr in sequence:
    if instr in counts:
        counts[instr] += 1
    else:
        counts[instr] = 1
print(counts)

previous_waypoint = next_longest_waypoint(None)
for _ in range(len(counts)):
    previous_waypoint = next_longest_waypoint(previous_waypoint)


# step counts
for instr in "".join(longest_sequence):
    if current_waypoint == instr:
        current_waypoint = next(waypoints)
        current_position += 1
    while current_waypoint != instr:
        current_waypoint = next(waypoints)
        current_position += 1

print("".join(longest_sequence))
print(current_position)


