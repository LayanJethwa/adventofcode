import math
import g
ll = open("input.txt",'r').read().splitlines()
a = 0
for i in range(len(ll)):
    for j in range(len(ll[0])):
        if ll[i][j] == "@":
            if len([i for i in g.a(ll,i,j,'.') if i == "@"]) < 4:
                a += 1
print(a)


aa = 0
g = True
while g:
    a = 0
    l = []
    for i in range(len(ll)):
        for j in range(len(ll[0])):
            if ll[i][j] == "@":
                if len([i for i in g.a(ll,i,j,'.') if i == "@"]) < 4:
                    a += 1
                    l.append((i,j))
    if len(l) > 0:
        for x in l:
            ll[x[0]] = ll[x[0]][0:x[1]]+"."+ll[x[0]][x[1]+1:]
        aa += a
    else:
        g = False

print(aa)