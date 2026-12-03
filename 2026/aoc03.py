import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
ll = open("input.txt",'r').read().splitlines()
a = 0
r = len(ll)
c = len(ll[0])

for y in range(r):
    for x in range(c):
        if g.c(ll,x,y) == '#':
            for i in range(1,r-x):
                if g.c(ll,i+x,y) == '#':
                    if g.c(ll,x,i+y) == '#' and g.c(ll,x+i,y+i) == '#':
                        a += 1

print(a)

a = 0
for y in range(r):
    for x in range(c):
        if g.c(ll,x,y) == '#':
            for i1 in range(1,r-x):
                for i2 in range(0,c-y):
                    if g.c(ll,x+i1,y+i2) == '#':
                        if g.c(ll,x-i2,y+i1) == '#':
                            if g.c(ll,x+i1-i2,y+i2+i1) == '#':
                                a += 1
print(a)