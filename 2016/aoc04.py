import math
ll = open("input.txt",'r').read().splitlines()
a = 0
r = []
for l in ll:
    #l = l.replace('
    l = l.split('[')
    e = [i for i in l[0] if i.isalpha()]
    d = int(''.join([i for i in l[0] if i.isdigit()]))
    l[1] = l[1].replace(']','')
    s = []
    w = []
    for n in set(e):
        s += [(n,e.count(n))]
    for z in list(sorted(list(set([x[1] for x in s])),reverse=True)):
        y = [i for i in s if i[1] == z]
        q = list(sorted([i[0] for i in y]))
        w += q
    if ''.join(w[0:5]) == l[1]:
        a += d
        r += [l[0]]

print(a)

t = 'abcdefghijklmnopqrstuvwxyz'

for i in r:
    s = ''
    d = int(''.join([x for x in i if x.isdigit()]))
    for c in i:
        if c.isalpha():
            s += t[(t.find(c)+d)%26]
    print(s,d)
