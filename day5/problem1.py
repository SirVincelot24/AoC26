# Parser
import re
from functools import reduce
from itertools import product
from typing import Callable

parsedInput = []
with open("input.txt", "r") as puzzleInput:
    parsedInput += puzzleInput.readline().strip().split()


# Functions
def press_button_function(button: str) -> Callable[..., int]:
    if re.fullmatch(r"[0-9]", button):
        def press_button(number: int) -> int:
            number = list(str(number))
            number.append(button)
            return int("".join(number))
        return press_button
    elif re.fullmatch(r"\*[0-9]", button):
        return lambda number: number * int(button[1:])
    elif re.fullmatch(r"/[0-9]", button):
        return lambda number:  number // int(button[1:])
    elif re.fullmatch(r"[0-9]->[0-9]", button):
        nums = button.split("->")
        def press_button(number: int) -> int:
            number = list(str(number))
            for i, n in enumerate(number):
                if n == nums[0]:
                    number[i] = nums[1]
            return int("".join(number))
        return press_button
    elif button == "oct":
        return lambda number: int(oct(number)[2:])
    elif button == "bksp":
        def press_button(number: int) -> int:
            number = list(str(number))
            number.pop()
            if not number:
                return 0
            return int("".join(number))
        return press_button
    else:
        raise ValueError(f"Unknown button: {button}")


# Program
buttons = [btn.strip("[]") for btn in parsedInput]
sequence = [0, 2, 2]
possible_numbers = {0}
print(buttons)
btn_functions = [press_button_function(button) for button in buttons]
len_3_combos = set(product(range(len(buttons)), repeat=3)) | set(product(range(len(buttons)), repeat=2)) | set(product(range(len(buttons)), repeat=1))
for combo in len_3_combos:
    possible_numbers.add(reduce(lambda num, btn: btn_functions[btn](num), combo, 0))
print(sorted(possible_numbers))
print(sum(possible_numbers))
