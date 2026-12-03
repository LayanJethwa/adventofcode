import math
ll = open("input.txt",'r').read().split(',')
a = 0
for l in ll:
    l = l.split('-')
    for i in range(int(l[0]),int(l[1])+1):
        c = str(i)
        if c[0:len(c)//2] == c[len(c)//2:]:
            a += i
print(a)

a = 0
for l in ll:
    l = l.split('-')
    for i in range(int(l[0]),int(l[1])+1):
        c = str(i)
        for x in range(len(c)//2):
            if c==c[0:x+1]*(len(c)//(x+1)):
                a += i
                break
print(a)