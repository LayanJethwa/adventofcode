import math
import g
import re
import functools
from collections import defaultdict
ll = open("input.txt",'r').read().splitlines()
a = 0
t = []
for l in ll:
    l = [int(i) for i in l.split(',')]
    t.append(l)

for x in range(len(t)):
    for y in t[x+1:]:
        r = (1+abs(t[x][0]-y[0]))*(1+abs(t[x][1]-y[1]))
        if r > a:
            a = r
print(a)


an = 0


for x in range(len(t)):
    print(x)
    for y in t[x+1:]:
        a = min(t[x][0],y[0])
        b = max(t[x][0],y[0])
        c = min(t[x][1],y[1])
        d = max(t[x][1],y[1])
        for p in range(len(t)):
            q = t[p]
            w = t[(p+1) % len(t)]
            mx = max(q[0],w[0])
            nx = min(q[0],w[0])
            my = max(q[1],w[1])
            ny = min(q[1],w[1])
            if not(mx <= a or nx >= b or my <= c or ny >= d):
                break
        else:
            r = (1+b-a)*(1+d-c)
            if r > an:
                an = r

print(an)