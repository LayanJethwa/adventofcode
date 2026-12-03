import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
ll = open("input.txt",'r').read().splitlines()
a = 0
l = ll[0]
p = 0
c = 'roygbv'
for i in l:
    s = c.index(i)
    if s > p:
        a += s-p
        p = s
    else:
        a += 6
        a -= (p-s)
        p = s
print(a)

w = 'r'
q = ''
cs = list(l)
while cs:
    d = False
    k = c[c.index(w)::-1]+c[-1:c.index(w):-1]
    while not d:
        for x in k:
            if x in cs:
                q += x
                cs.remove(x)
                w = x
                d = True
                break
a = 0
p = 0
for i in q:
    s = c.index(i)
    if s > p:
        a += s-p
        p = s
    else:
        a += 6
        a -= (p-s)
        p = s
print(a)