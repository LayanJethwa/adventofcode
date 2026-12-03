import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
ll = open("input.txt",'r').read().splitlines()
a = 0
n = ["ab", "cd", "pq", "xy"]
v = 'aeiou'
s = 'qwertyuiopasdfghjklzxcvbnm'
for l in ll:
    c = 0
    for i in l:
        if i in v:
            c += 1
    q = False
    for i in s:
        if i+i in l:
            q = True
    w = False
    for i in n:
        if i in l:
            w = True
    if c >= 3 and q and not w:
        a += 1
print(a)


a = 0
for l in ll:
    c = False
    w = False
    for i in range(len(l)):
        x = l[i]
        if i < len(l)-1:
            if ((x+l[i+1] in l[0:i]) or (x+l[i+1] in l[i+2:])):
                c = True
        for p in s:
            for j in s:
                if p+j+p in l:
                    w = True
    if c and w:
        a += 1
print(a)