import math
ll = open("input.txt",'r').read().splitlines()
s = 50
a = 0
for l in ll:
    d=l[0]
    n=int(l[1:])
    if d == "L":
        s -= n
    elif d == "R":
        s += n
    s %= 100
    if s == 0:
        a += 1

print(a)


s = 50
a = 0
for l in ll:
    d=l[0]
    n=int(l[1:])
    if d == "L":
        for i in range(n):
            s -= 1
            s %= 100
            if s == 0:
                a += 1
    elif d == "R":
        for i in range(n):
            s += 1
            s %= 100
            if s == 0:
                a += 1
    

print(a)
