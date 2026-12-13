import sys

from functools import lru_cache
from itertools import product

MAX_PRESSES = 3

@lru_cache(maxsize=None)
def dfs(path, buttons, value, values=[]):
    if value > 9999:
        return value
    for button in buttons:
        path.append(button)
        value = decode_presse(button, value)
        dfs(path, buttons, value)


def decode_press(button, value):
    if button == 'oct':
        value = int(f"{value:o}")
    elif button == 'bksp':
        if value == 0:
            pass
        elif len(str(value)) == 1:
            value = 0
        else:
            value = int(str(value)[:-1])
    elif len(button) == 1 and button.isdigit():
        value = int(str(value) + button)
    elif button[0] == "*":
        value *= int(button[1:])
    elif button[0] == "/":
        value = value // int(button[1:])
    elif "->" in button:
        source = button[:button.find("->")]
        target = button[button.find("->")+2:]
        value = int(str(value).replace(source, target))
    return value


with open(sys.argv[1], 'r') as file:
    data = file.read()

buttons = []
in_button = False
button_chars = ''
for datum in data:
    if datum == '[':
        in_button = True
    elif datum == ']':
        in_button = False
        buttons.append(button_chars)
        button_chars = ''
    elif in_button:
        button_chars += datum



