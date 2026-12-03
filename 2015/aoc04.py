import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
import hashlib
ll = open("input.txt",'r').read().splitlines()
a = 0
l = ll[0]
i = 1
while a == 0:
    h = hashlib.md5((l+str(i)).encode('utf-8')).hexdigest()
    if str(h)[0:5] == '00000':
        a = i
    i += 1
print(a)


a = 0
l = ll[0]
i = 1
while a == 0:
    h = hashlib.md5((l+str(i)).encode('utf-8')).hexdigest()
    if str(h)[0:6] == '000000':
        a = i
    i += 1
print(a)
