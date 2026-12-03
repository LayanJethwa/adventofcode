import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
ll = open("input.txt",'r').read().splitlines()
a = 0
l = ll[0]

c = 0+0j
d = {'<':-1,'>':1,'^':1j,'v':-1j}
s = set()
for i in l:
    s.add(c)
    c += d[i]

print(len(s))


c = 0+0j
c1 = 0+0j
d = {'<':-1,'>':1,'^':1j,'v':-1j}
s = set()
a = 0
for i in l:
    s.add(c)
    s.add(c1)
    if a%2 == 0:
        c += d[i]
    else:
        c1 += d[i]
    a += 1

print(len(s))