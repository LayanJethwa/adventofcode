import math
ll = open("input.txt",'r').read().splitlines()
a = 0
i = []
x = []
v = False
for l in ll:
    if l == "":
        v = "a"
    
    if not v:
        l = l.split('-')
        i.append([int(p) for p in l])
    elif v == "a":
        v = True
    else:
        x.append(int(l))

for s in x:
    for y in i:
        if s >= y[0] and s <= y[1]:
            a += 1
            break

print(a)

a = 0
i.sort(key=lambda n: n[0])
n = [i[0]]
for c in i:
    p = n[-1]
    if c[0] <= p[1]:
        p[1] = max(p[1], c[1])
    else:
        n.append(c)
for x in n:
    a += x[1]-x[0]+1
print(a)