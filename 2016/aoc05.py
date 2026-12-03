import math
import hashlib
ll = open("input.txt",'r').read().splitlines()
l = ll[0]
i = -1
m = 'xxxxx'
a = ''
'''
for x in range(8):
    while m[0:5] != '00000':
        i += 1
        m = hashlib.md5((l+str(i)).encode()).hexdigest()
    a += m[5]
    i += 1
    m = hashlib.md5((l+str(i)).encode()).hexdigest()
print(a)'''

i = -1
m = 'xxxxx'
a = ['','','','','','','','']
while '' in a:
    while m[0:5] != '00000':
        i += 1
        m = hashlib.md5((l+str(i)).encode()).hexdigest()
    if m[5].isdigit():
        if int(m[5]) < 8:
            if a[int(m[5])] == '':
                a[int(m[5])] = m[6]
    i += 1
    m = hashlib.md5((l+str(i)).encode()).hexdigest()
print(''.join(a))