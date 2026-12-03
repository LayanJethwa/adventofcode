import math
import re
ll = open("input.txt",'r').read().splitlines()
a = 0

def f(l):
    for d in "987654321":
        if d in l:
            nl = l[l.find(d)+1:]
            for e in "987654321":
                if e in nl:
                    return d+e

for l in ll:
    a += int(f(l))
    
print(a)


a = 0

def f2r(l,nl,c=0,a="",e=0):
    for d in "987654321":
        if d in nl:
            if e == 0:
                if c == 11:
                    return a+d
                if len(nl[nl.find(d)+1:]) >= 11-c:
                    return f2r(nl,nl[nl.find(d)+1:],c=c+1,a=a+d,e=0)
            else:
                e -= 1
    return f2r(l,l,c=c-1,a=a[0:-1],e=e+1)

def f2(l):
    for d in "987654321":
        if d in l:
            nl = l[l.find(d)+1:]
            for e in "987654321":
                if e in nl:
                    ol = nl[nl.find(e)+1:]
                    for f in "987654321":
                        if f in ol:
                            pl = ol[ol.find(f)+1:]
                            for g in "987654321":
                                if g in pl:
                                    ql = pl[pl.find(g)+1:]
                                    for h in "987654321":
                                        if h in ql:
                                            rl = ql[ql.find(h)+1:]
                                            for i in "987654321":
                                                if i in rl:
                                                    sl = rl[rl.find(i)+1:]
                                                    for j in "987654321":
                                                        if j in sl:
                                                            tl = sl[sl.find(j)+1:]
                                                            for k in "987654321":
                                                                if k in tl:
                                                                    ul = tl[tl.find(k)+1:]
                                                                    for m in "987654321":
                                                                        if m in ul:
                                                                            vl = ul[ul.find(m)+1:]
                                                                            for n in "987654321":
                                                                                if n in vl:
                                                                                    wl = vl[vl.find(n)+1:]
                                                                                    for o in "987654321":
                                                                                        if o in wl:
                                                                                            xl = wl[wl.find(o)+1:]
                                                                                            for p in "987654321":
                                                                                                if p in xl:
                                                                                                    return d+e+f+g+h+i+j+k+m+n+o+p
        
for l in ll:
    a += int(f2r(l,l))
    #a += int(f2(l))
    
print(a)