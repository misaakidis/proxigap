"""The trigonometry of the signs: the second digit of h_2 is a LINEAR system over F_2 in the chirality bits.
T = {a_i + eps_i h} in Z/n, h = n/2, a_i in Z/h distinct (pair-free).  The direction of the chord/tangent (i,j) is zeta^(a_i+a_j) up to the sign
      sigma_ij = (-1)^(carry(a_i,a_j) + eps_i + eps_j),     carry(a,b) = [a + b >= h]   (the 2-cocycle of 0 -> Z/2 -> Z/n -> Z/h -> 0),
so the signs are (coboundary of the chirality cochain eps) + (the carry cocycle).  h_2(T) = 0 iff in every class c (an unoriented direction) the two
orientations occur equally often: R_+(c) = R_-(c) = R(c)/2.  First digit: R(c) even (the characteristic-2 shadow).  SECOND DIGIT: R_-(c) = R(c)/2 (mod 2), i.e.
      sum_{i : c - a_i in A, c != 2 a_i} eps_i  =  R(c)/2 + (number of carrying pairs in class c)      (mod 2),   one equation per class c.
For the four shadow classes at h = 32 (the only subsets of Z/32 passing the first digit): is the F_2-linear system solvable?  (h_2 != 0 for all lifts is known.)"""
import itertools, sys
import numpy as np
h = 32
CLASSES = [(0, 1, 2, 4, 6, 8, 9, 10, 17, 20, 22, 25), (0, 1, 3, 5, 7, 8, 11, 16, 17, 23, 24, 29), (0, 1, 3, 5, 8, 9, 15, 16, 19, 21, 23, 24), (0, 1, 3, 7, 8, 11, 13, 16, 17, 21, 23, 24)]
def solve_f2(M, b):
    M = [row[:] + [bb] for row, bb in zip(M, b)]; r = 0; cols = len(M[0]) - 1
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]: M[i] = [x ^ y for x, y in zip(M[i], M[r])]
        r += 1
    consistent = not any(row[-1] and not any(row[:-1]) for row in M)
    return r, consistent
for A in CLASSES:
    t = len(A); M = []; b = []
    for c in range(h):
        pairs = [(i, j) for i in range(t) for j in range(i, t) if (A[i] + A[j]) % h == c]
        R = len(pairs); assert R % 2 == 0
        row = [0] * t
        for i, j in pairs:
            if i != j: row[i] ^= 1; row[j] ^= 1
        carr = sum(1 for i, j in pairs if A[i] + A[j] >= h)
        M.append(row); b.append((R // 2 + carr) % 2)
    rank, ok = solve_f2(M, b)
    # brute force: minimum over lifts of the number of classes violating the second digit, and of the l1 size of h_2
    best = None
    for eps in itertools.product((0, 1), repeat=t - 1):
        e = (0,) + eps; m = [0] * h
        for i in range(t):
            for j in range(i, t):
                s = A[i] + A[j]; sg = (-1) ** ((s >= h) + e[i] + e[j]); m[s % h] += sg
        viol4 = sum(1 for x in m if x % 4); l1 = sum(abs(x) for x in m)
        best = (viol4, l1) if best is None else min(best, (viol4, l1))
    print(f"A = {A}: second-digit system over F_2: rank {rank} of {t} unknowns, consistent = {ok};  best lift: {best[0]} classes fail mod 4, |h_2|_1 = {best[1]}")
