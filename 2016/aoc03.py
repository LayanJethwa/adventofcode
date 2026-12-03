import math
ll = open("input.txt",'r').read().splitlines()
a = 0
for l in ll:
    #l = l.replace('
    l = list(sorted([int(i) for i in l.split()]))
    if l[0]+l[1] > l[2]:
        a += 1
print(a)

c1 = []
c2 = []
c3 = []
a = 0

for l in ll:
    l = [int(i) for i in l.split()]
    c1 += [l[0]]
    c2 += [l[1]]
    c3 += [l[2]]

for n in range(0,len(c1),3):
    s1 = list(sorted(c1[n:n+3]))
    s2 = list(sorted(c2[n:n+3]))
    s3 = list(sorted(c3[n:n+3]))
    if s1[0]+s1[1] > s1[2]:
        a += 1
    if s2[0]+s2[1] > s2[2]:
        a += 1
    if s3[0]+s3[1] > s3[2]:
        a += 1
print(a)
