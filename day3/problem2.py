# Parser
parsedInput = []
with open("input.txt", "r") as puzzleInput:
    for line in puzzleInput.readlines():
        parsedInput.append(line.strip())

# parsedInput = [".#...",
#                "....#",
#                ".....",
#                "#....",
#                "...#."
#                ]

# Functions
def check_for_square(x: int, y: int, size: int, offset_vert: int = 0) -> bool:
    corners = ((y,                          x), # top left
               (y + offset_vert,            x + size - 1), # top right
               (y + size - 1,               x - offset_vert), # bottom left
               (y + size - 1 + offset_vert, x + size - 1 - offset_vert), # bottom right
               )
    try:
        for coordY, coordX in corners:
            if coordY < 0 or coordX < 0: return False
            if parsedInput[coordY][coordX] != "#": return False
    except IndexError:
        return False

    print(f"square with corners: {corners}")
    return True
# Program
squareCount = 0
field_size = len(parsedInput[0]), len(parsedInput)

for y in range(field_size[0]):
    for x in range(field_size[1]):
        for size in range(2, (max(*field_size) + 1)):
            for offset_vert in range(max(*field_size) + 1):
                squareCount += check_for_square(x, y, size, offset_vert)


print(squareCount)