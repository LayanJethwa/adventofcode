import math
import regex as re
ll = open("input.txt",'r').read().splitlines()
a = 0
#ll = ['aba[bab]xyz','xyx[xyx]xyx','aaa[kek]eke','zazbz[bzb]cdb', 'bzb[zazbz]cdb']
for l in ll:
    d = len(re.findall(r'(.)(?!\1)(.)\2\1',l)) != 0
    h = re.findall(r'\[.+?\]',l)
    for i in h:
        if len(re.findall(r'(.)(?!\1)(.)\2\1',i)) != 0:
            d = 0
    a += d
print(a)



a = 0
for l in ll:
    o = d = 0
    h = re.findall(r'\[.+?\]',l)
    s = l
    e = []
    for i in h:
        s = s.replace(i,'[]')
        f = re.findall(r'(.)(?!\1)(.)\1',i.replace('[','').replace(']',''), overlapped=True)
        if len(f) > 0:
            d = 1
        e += [f]
    for f in e:
        for x in f:
            if x[1]+x[0]+x[1] in s:
                o = 1
                print(s)
    if d and o:
        a += 1
print(a)