import math
import g
import re
import functools
from collections import defaultdict
import networkx as nx
import sympy as sp
import itertools
import numpy as np
import pulp
ll = open("input.txt",'r').read().splitlines()
a = 0
for l in ll:
    l = l.replace('[','').replace('}','')
    l = l.split('] ')
    l[1] = l[1].split(' {')
    l = [l[0]]+l[1]
    l[1] = [eval(i) for i in l[1].split(' ')]
    l[1] = [tuple([i]) if type(i) == int else i for i in l[1]]

    r = [int(i) for i in list(l[0].replace('.','0').replace('#','1'))]
    es = []
    n = max(max(t) for t in l[1])
    for t in l[1]:
        v = [1 if i in t else 0 for i in range(n+1)]
        es.append(v)

    def solve_mod2_sparse(A, b):
        A = A.copy() % 2
        b = b.copy() % 2
        m, n = A.shape
        A_aug = np.hstack([A, b.reshape(-1,1)])

        pivot_cols = []
        row = 0

        for col in range(n):
            pivot = None
            for r in range(row, m):
                if A_aug[r, col] == 1:
                    pivot = r
                    break
            if pivot is None:
                continue

            A_aug[[row, pivot]] = A_aug[[pivot, row]]
            pivot_cols.append(col)

            for r in range(row+1, m):
                if A_aug[r, col] == 1:
                    A_aug[r] = (A_aug[r] + A_aug[row]) % 2
            row += 1

        free_vars = [i for i in range(n) if i not in pivot_cols]


        for r in range(row, m):
            if A_aug[r, n] != 0:
                raise ValueError("No solution exists")


        best_solution = None
        min_weight = n + 1
        for values in itertools.product([0,1], repeat=len(free_vars)):
            x = np.zeros(n, dtype=int)

            for idx, val in zip(free_vars, values):
                x[idx] = val

            for r in reversed(range(row)):
                col = pivot_cols[r]
                x[col] = (A_aug[r, n] - np.dot(A_aug[r, col+1:n], x[col+1:])) % 2
            weight = np.sum(x)
            if weight < min_weight:
                min_weight = weight
                best_solution = x.copy()

        return best_solution
    
    A = np.transpose(np.array(es))
    b = np.array(r)

    s = solve_mod2_sparse(A,b)
    unique, counts = np.unique(s, return_counts=True)
    a += dict(zip(unique, counts))[1]

print(a)


a = 0
for l in ll:
    l = l.replace('[','').replace('}','')
    l = l.split('] ')
    l[1] = l[1].split(' {')
    l = [l[0]]+l[1]
    l[1] = [eval(i) for i in l[1].split(' ')]
    l[1] = [tuple([i]) if type(i) == int else i for i in l[1]]

    r = [int(i) for i in l[2].split(',')]
    es = []
    n = max(max(t) for t in l[1])
    for t in l[1]:
        v = [1 if i in t else 0 for i in range(n+1)]
        es.append(v)

    A = sp.Matrix(es)
    A = A.T
    n = sp.shape(A)[1]
    A = np.array(A)
    b = sp.Matrix(r)
    b = np.array(b)
    
    prob = pulp.LpProblem("MinimizeSum", pulp.LpMinimize)
    vars = [pulp.LpVariable(f'x{i}', lowBound=0, cat='Integer') for i in range(n)]
    prob += pulp.lpSum(vars)
    for row, bi in zip(A, b):
        prob += pulp.lpSum(v*coef for v, coef in zip(vars, row)) == bi
    status = prob.solve()
    solution = [v.value() for v in vars]
    a += sum(solution)

print(a)