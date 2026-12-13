import sys

from itertools import product

MAX_PRESSES = 3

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

values = []
# all button presses up to some number
for i in range(1, MAX_PRESSES + 1):
    # iterate over the cartesian product of the set of buttons
    for presses in product(buttons, repeat=MAX_PRESSES):
        value = 0
        for press in presses:
            if press == 'oct':
                value = int(f"{value:o}")
            elif press == 'bksp':
                if value == 0:
                    pass
                elif len(str(value)) == 1:
                    value = 0
                else:
                    value = int(str(value)[:-1])
            elif len(press) == 1 and press.isdigit():
                value = int(str(value) + press)
            elif press[0] == "*":
                value *= int(press[1:])
            elif press[0] == "/":
                value = value // int(press[1:])
            elif "->" in press:
                source = press[:press.find("->")]
                target = press[press.find("->")+2:]
                value = int(str(value).replace(source, target))
        values.append(value)

# sum only the unique numbers that can be reached
total = sum(set(values))
print(total)
