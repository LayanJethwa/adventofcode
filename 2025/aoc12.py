import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
ll = open("input.txt",'r').read().splitlines()
a = 0
p = {}
r = []
for l in ll:
    if 'x' in l:
        l = l.split(': ')
        l[0] = [int(i) for i in l[0].split('x')]
        l[1] = [int(i) for i in l[1].split()]
        r.append([l[0],l[1]])
    elif ':' in l:
        d = int(l.replace(':',''))
        q = []
    elif l == "":
        p[d] = q
    else:
        q.append(l)

for x in r:
    if 8*sum(x[1]) < math.prod(x[0]):
        a += 1
print(a)