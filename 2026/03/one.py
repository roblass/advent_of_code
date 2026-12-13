import sys

territory = open(sys.argv[1], 'r').read().split()

num_boxes = 0
# subtract one, because the start will never be in the last row
for i in range(len(territory)-1):
    row = territory[i]
    for tl in range(len(row)):
        # find top left potential corner
        if row[tl] == '#':
            # find top right potential corner
            for tr in range(len(row) - tl - 1):
                if row[tl + tr + 1] == '#':
                    # check if the square is complete
                    length = tr + 1
                    try:
                        if territory[i + length][tl] == '#' and territory[i + length][tl + tr + 1] == '#':
                            num_boxes += 1
                    except IndexError:
                        continue

print(num_boxes)
