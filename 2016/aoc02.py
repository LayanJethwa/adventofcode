import math
ll = open("input.txt",'r').read().splitlines()
p = (1,1)
def u(p):
    if p[0] >= 0 and p[0] < 3 and p[1] >= 0 and p[1] < 3:
        return True
for l in ll:
    for c in l:
        if c == 'U':
            x = (p[0],p[1]-1)
            if u(x):
                p = x
        elif c == 'L':
            x = (p[0]-1,p[1])
            if u(x):
                p = x
        elif c == 'D':
            x = (p[0],p[1]+1)
            if u(x):
                p = x
        elif c == 'R':
            x = (p[0]+1,p[1])
            if u(x):
                p = x
    print(p)
print('\n')

p = (0,2)

def u2(p):
    if p in [(2,0),(1,1),(2,1),(3,1),(0,2),(1,2),(2,2),(3,2),(4,2),(1,3),(2,3),(3,3),(2,4)]:
        return True

for l in ll:
    for c in l:
        if c == 'U':
            x = (p[0],p[1]-1)
            if u2(x):
                p = x
        elif c == 'L':
            x = (p[0]-1,p[1])
            if u2(x):
                p = x
        elif c == 'D':
            x = (p[0],p[1]+1)
            if u2(x):
                p = x
        elif c == 'R':
            x = (p[0]+1,p[1])
            if u2(x):
                p = x
    print(p)