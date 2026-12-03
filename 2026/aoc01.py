import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
from collections import Counter
ll = open("input.txt",'r').read().splitlines()
a = 0
d = []
for l in ll:
    l = int(l)
    d.append(l)

counter = Counter(d)
top_3 = counter.most_common(3)


a = 1
for i in top_3:
    a *= i[0]
print(a)


top_3 = counter.most_common()[-3:]
a = 1
for i in top_3:
    a *= i[0]
print(a)