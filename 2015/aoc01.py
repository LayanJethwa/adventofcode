import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
ll = open("input.txt",'r').read().splitlines()
a = 0
l = ll[0]
a += l.count('(')
a -= l.count(')')
print(a)

f = 0
for x in range(len(l)):
    i = l[x]
    if i == '(':
        f += 1
    elif i == ')':
        f -= 1
    if f < 0:
        print(x+1)
        break