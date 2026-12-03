import math
ll = open("input.txt",'r').read().splitlines()
for l in ll:
    l = l.split(', ')

p = (0,0)
d = 0
ps = []
for i in l:
    if i[0] == "L":
        d -= 1
    elif i[0] == "R":
        d += 1
    d %= 4
    m = int(i[1:])
    op = p
    if d == 0:
        p = (p[0],p[1]+m)
    elif d == 1:
        p = (p[0]+m,p[1])
    elif d == 2:
        p = (p[0],p[1]-m)
    else:
        p = (p[0]-m,p[1])

    if op[0] != p[0]:
        x = op[0]
        if op[0]<p[0]:
            n = 1
        else:
            n = -1
        for i in range(abs(op[0]-p[0])):
            t = (x+i*n, p[1])
            if t in ps:
                print(sum([abs(i) for i in t]))
            ps += [t]
    elif op[1] != p[1]:
        x = op[1]
        if op[1]<p[1]:
            n = 1
        else:
            n = -1
        for i in range(abs(op[1]-p[1])):
            t = (p[0], x+i*n)
            if t in ps:
                print(sum([abs(i) for i in t]))
            ps += [t]





