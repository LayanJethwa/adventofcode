import math
import g
import functools
from collections import defaultdict
ll = open("input.txt",'r').read().splitlines()
a = set()
s = set(g.s(ll,'^'))
cs = g.s(ll,'S')

@functools.cache
def f(x,y):
    while (x,y) not in s and y < len(ll):
        y += 1
    return y

while len(cs) > 0:
    for i in cs:
        if i[1] < len(ll)-1:
            n = f(*i)
            if (i[0],n) in s:
                if (i[0],n) not in a:
                    a.add((i[0],n))
                    if n != len(ll)-2:
                        cs.append((i[0]-1,n+1))
                        cs.append((i[0]+1,n+1))
        cs.remove(i)
print(len(a))


a = 1
cs = defaultdict(int)
cs[g.s(ll,'S')[0]] = 1
while len(cs) > 0:
    ncs = cs.copy()
    for i in cs:
        if i[1] < len(ll)-1:
            n = f(*i)
            if (i[0],n) in s:
                a += cs[i]
                if n != len(ll)-2:
                    ncs[(i[0]-1,n+1)] += cs[i]
                    ncs[(i[0]+1,n+1)] += cs[i]
        ncs.pop(i)
    cs = ncs.copy()
print(a)

