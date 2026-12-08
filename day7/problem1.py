from enum import Enum

# Parser
parsedInput = []
with open("input.txt", "r") as puzzleInput:
    for line in puzzleInput.readlines():
        parsedInput.append(line.strip().split())

# Functions
class ConnectionType(Enum):
    Between = 0
    From = 1
    At = 2

def get_between(coordA, coordB):
    return (coordA[0] + coordB[0]) // 2, (coordA[1] + coordB[1]) // 2

def get_from(coordA, offset):
    return coordA[0] + offset[0], coordA[1] + offset[1]


def get_coord(location):
    infos = coords[location]
    match infos[0]:
        case ConnectionType.Between:
            return get_between(get_coord(infos[1]), get_coord(infos[2]))
        case ConnectionType.From:
            return get_from(get_coord(infos[1]), infos[2])
        case ConnectionType.At:
            return infos[1]

# Program
coords = {}

for line in parsedInput:
    if line[2] == "at":
        coord = line[3].split(",")
        coords[line[0]] = (ConnectionType.At, (int(coord[0]), int(coord[1])))
    elif line[2] == "between":
        coords[line[0]] = (ConnectionType.Between, line[3], line[5])
    elif line[3] == "from":
        coord = line[2].split(",")
        coords[line[0]] = (ConnectionType.From, line[-1], (int(coord[0]), int(coord[1])))

print(coords)
print(get_coord("SHOVEL"))