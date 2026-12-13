# >8000

import sys

from itertools import permutations

with open(sys.argv[1], 'r') as file:
    barcodes = [list(bc) for bc in file.read().split('\n')[:-1]]


cost = 0
for barcode in barcodes:
    # handle all ?
    if len(set(barcode)) == 1:
        print(f"cost 1: {barcode}")
        cost += 1
        continue

    # handle everything else
    # need at least this many instructions
    length = len(set([b for b in barcode if b != '?']))

    # can we find one shorter than the barcode
    while length < len(barcode):
        conflict = False
        candidates = list('?' * length)
        for i in range(len(barcode)):
            print(candidates)
            candidate = candidates[i%len(candidates)]
            print(f"{candidate} =? {barcode[i]}")
            if candidate == barcode[i] or candidate == '?':
                candidates[i%len(candidates)] = barcode[i]
            elif barcode[i] == '?':
                pass
            else: # found a conflict
                conflict = True
                break
        if not conflict:
            break
        length += 1
    cost += length
    print(f"cost {length}: {barcode}")

print(cost)
