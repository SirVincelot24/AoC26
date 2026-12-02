import itertools

# Parser
parsedInput = []
with open("input.txt", "r") as puzzleInput:
    for line in puzzleInput.readlines():
        parsedInput.append(line.strip())

# Functions

# Program
waypoints = itertools.cycle("roygbv")
current_position = 0
current_waypoint = next(waypoints)
sequence = parsedInput[0]

for instr in sequence:
    if current_waypoint == instr:
        current_waypoint = next(waypoints)
        current_position += 1
    while current_waypoint != instr:
        current_waypoint = next(waypoints)
        current_position += 1

print(sequence)
print(current_position)


