import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
ll = open("input.txt",'r').read().splitlines()
a = 0
j = []
for l in ll:
    l = [int(i) for i in l.split(',')]
    j.append(l)

def e(x,y):
    return ((x[0]-y[0])**2)+((x[1]-y[1])**2)+((x[2]-y[2])**2)

d = []
for x in range(len(j)):
    m = []
    for y in range(x+1,len(j)):
        m.append((x, y,e(j[x],j[y])))
    d += m

d.sort(key=lambda x:x[2])

G=nx.Graph()
for i in range(1000):
    G.add_nodes_from(d[i][0:2])
    G.add_edge(*d[i][0:2])

a = [len(x) for x in list(nx.connected_components(G))]
a.sort(reverse=True)
print(math.prod(a[0:3]))



while not (nx.is_connected(G) and G.number_of_nodes() == len(j)):
    i += 1
    G.add_nodes_from(d[i][0:2])
    G.add_edge(*d[i][0:2])

print(j[d[i][0]][0]*j[d[i][1]][0])