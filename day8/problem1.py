# Parser
parsedInput = []
with open("input.txt", "r") as puzzleInput:
    for line in puzzleInput.readlines():
        parsedInput.append(line.strip())

# Functions

# Program
seed = list(parsedInput[0].split()[-1])
password_start = int(parsedInput[1].split()[-1])# + 100_000_000_000_000 = 100 * 10^12
password_length = int(parsedInput[2].split()[-1])
extended_string = seed
step = 0
while len(extended_string) < (password_length + password_start):
    tmp = extended_string[step:2*step + 1]
    tmp.reverse()
    extended_string += tmp
    step += 1
print("".join(extended_string)[password_start - 1:password_start + password_length - 1])