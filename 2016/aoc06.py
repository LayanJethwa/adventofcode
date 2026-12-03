import math
ll = open("input.txt",'r').read().splitlines()
a = ''
for x in range(8):
    l = [i[x] for i in ll]
    a += max(set(l), key=l.count)

print(a)

a = ''
for x in range(8):
    l = [i[x] for i in ll]
    a += min(set(l), key=l.count)
print(a)