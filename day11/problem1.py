# Parser
parsedInput = []
with open("input.txt", "r") as puzzleInput:
    for line in puzzleInput.readlines():
        parsedInput.append(line.strip())

# Functions

# Program
acc = 2026
for line in parsedInput:
    if "if" in line:
        line += " else acc"
    exec(line)
print(acc)