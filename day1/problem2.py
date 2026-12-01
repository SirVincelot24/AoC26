# Parser
parsedInput = []
with open("input.txt", "r") as puzzleInput:
    for line in puzzleInput.readlines():
        parsedInput.append(int(line.strip()))

# Functions

# Program
counts = {}

for item_id in parsedInput:
    if item_id in counts:
        counts[item_id] += 1
    else:
        counts[item_id] = 1
counts = sorted(list(counts.items()), key=lambda x: x[1], reverse=True)
print(counts[-1][0] * counts[-2][0] * counts[-3][0])