import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
ll = open("input.txt",'r').read().splitlines()
a = 0
d = defaultdict(list)
for l in ll:
    l = l.split(': ')
    d[l[0]] += l[1].split(' ')
G = nx.DiGraph(d)

@functools.cache
def num_paths(s,e):
    if s == e:
        return 1
    if s == "out":
        return 0
    
    c = 0
    for n in d[s]:
            c += num_paths(n, e)
    return c

print(num_paths("you","out"))



print(num_paths("svr","dac")*num_paths("dac","fft")*num_paths("fft","out")
      +num_paths("svr","fft")*num_paths("fft","dac")*num_paths("dac","out"))
