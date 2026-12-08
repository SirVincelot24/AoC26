from math import sqrt

# Parser
parsedInput = set()
with open("input.txt", "r") as puzzleInput:
    for line in puzzleInput.readlines():
        line = line.strip().split("-")
        for i in line[-1].split(","):
            parsedInput.add((int(i), int(line[0])))

# Functions

# Program
count = set()
connections = {}
for i in parsedInput:
    for j in range(len(i)):
        if i[j] not in connections:
            connections[i[j]] = 1
        else:
            connections[i[j]] += 1
    for j in i:
        count.add(j)
size = int(sqrt(len(count)))
print(f"{size=}")
print("initial:")
print(connections)
print(parsedInput)
print()

while len(parsedInput) > 4:
    newConnections = {}
    lenBefore = len(parsedInput)
    for key in connections:
        if not (connections[key] <= 3):
            newConnections[key] = connections[key]
        else:
            # remove border lights
            for connection in parsedInput.copy():
                if key in connection:
                    # remove connections and update connections dict accordingly
                    for i in connection:
                        if i not in newConnections:
                            newConnections[i] = connections[i] - 1
                        else:
                            newConnections[i] -= 1
                    parsedInput.remove(connection)
            if newConnections[key] == 0: del newConnections[key]

    connections = newConnections
    del newConnections

    print(connections)
    print(parsedInput)

    print(f"before: {lenBefore}, after: {len(parsedInput)}\n")
    if lenBefore == len(parsedInput):
        break