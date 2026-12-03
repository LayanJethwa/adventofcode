import math
from collections import defaultdict
ll = open("input.txt",'r').read().splitlines()
a = 0
d = defaultdict(list)
for l in ll:
    l = l.split()
    for x in range(len(l)):
        if l[x].isdigit():
            d[x].append(int(l[x]))
        elif l[x]=='+':
            a += sum(d[x])
        elif l[x]=='*':
            a += math.prod(d[x])
print(a)

a = 0
g = []
for l in ll:
    g.append(list(l))

ss = []
m = ""
for x in range(len(g[0])):
    s = ""
    for i in range(len(g)):
        if g[i][x].isdigit():
            s += g[i][x]
        elif g[i][x] in "+*":
            m = g[i][x]
    if s == "":
        if m=='+':
            a += sum(ss)
        elif m=='*':
            a += math.prod(ss)
        ss = []
    else:
        ss.append(int(s))
if m=='+':
    a += sum(ss)
elif m=='*':
    a += math.prod(ss)

print(a)