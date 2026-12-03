import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
ll = open("input.txt",'r').read().splitlines()
a = 0
for l in ll:
    #l = l.replace('
    l = l.split('x')
    l = [int(i) for i in l]
    s = [l[0]*l[1], l[1]*l[2], l[0]*l[2]]
    a += 2*sum(s)
    a += min(s)
print(a)

a = 0
for l in ll:
    #l = l.replace('
    l = l.split('x')
    l = [int(i) for i in l]
    m = max(l)
    a += 2*sum(l)
    a -= 2*m
    a += math.prod(l)
print(a)