# Parser
parsedInput = []
with open("input.txt", "r") as puzzleInput:
    for line in puzzleInput.readlines():
        parsedInput.append(line.strip())

# Functions
def check_for_square(x: int, y: int, size: int) -> bool:
    try:
        if parsedInput[x][y] != "#": return False
        if parsedInput[x + size - 1][y] != "#": return False
        if parsedInput[x][y + size - 1] != "#": return False
        if parsedInput[x + size - 1][y + size - 1] != "#": return False
    except IndexError:
        return False
    return True
# Program
squareCount = 0
field_size = len(parsedInput[0]), len(parsedInput)

for y in range(field_size[0]):
    for x in range(field_size[1]):
        for size in range(2, (max(*field_size) + 1)):
            print(f"x: {x}, y: {y}, size: {size}")
            squareCount += check_for_square(x, y, size)

print(squareCount)
