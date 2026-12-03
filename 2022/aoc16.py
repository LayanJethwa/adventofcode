input_text = open('test.txt', 'r')
lines = input_text.readlines()
valves = {}
for line in lines:
    valve_name = (line.split(' has flow rate')[0].replace('Valve ',''))
    flow = int((line.split('flow rate=')[1].split(';'))[0])
    tunnel = (line.split('to ')[1].replace('\n','').replace('valves ','').replace('valve ','')).split(', ')
    valves[valve_name] = [flow,tunnel]

valves = dict(sorted(valves.items(), key=lambda item: item[1], reverse=True))

distances = {}
for i in [i for i in valves if valves[i][0] > 0]+['AA']:
    for valve in [x for x in valves[i][1] if valves[x][0] > 0]:
        distances[i] = dict(distances.get(i,{}), **{valve:1})

for x in range(len(valves)):
    for i in [i for i in valves if valves[i][0] > 0]:
        for j in distances:
            if i in distances[j]:
                for valve in valves[i][1]:
                    if valve != j and valve not in distances[j]:
                        distances[j][valve] = distances[j][i]+1

cv = 'AA'
t = 30
f = 0
for x in distances[cv]:
    None
