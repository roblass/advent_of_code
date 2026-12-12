import sys 

from collections import Counter

# find the distance between all pairs

waypoints = "roygbv"

# compute distance between all pairs

distance = {a + b: (j - i - 1) % len(waypoints) + 1 for i, a in enumerate(waypoints) for j, b in
            enumerate(waypoints)}

c = Counter(open(sys.argv[1], 'r').read()[:-1])

# sort so matching letters are in order rvbgyo
program = '' 
for l in "rvbgyo":
    program += l * c[l]

print(program)
program = 'r' + program

total = 0
for i in range(len(program) - 1):
    total += distance[program[i] + program[i + 1]]

print(total)
