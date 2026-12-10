import math
import sys
from collections import Counter


with open(sys.argv[1], 'r') as file:
    data = file.read().split('\n')
    c = Counter(data)
    #print(math.prod([int(count[0]) for count in c.least_common(3)]))
    print(math.prod([int(count[0]) for count in c.most_common()[-4:-1]]))
