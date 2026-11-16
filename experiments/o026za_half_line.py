#!/usr/bin/env python3
"""O026 §243: half-domain lines for degree 1, and the degree fence above them.

[P] Even N, k=N/2+1, |A|>=N/2+1: if each challenge in A has a value taken
by at least k of N affine symbols, one symbol equals at least k of them and
is the curve on A. Surplus delta=2k-N is 2; a second de Bruijn-Erdos line
would cost at least N+2 positions.
[T] The one-line Gram matrix is singular; the near-pencil and the Fano
plane are positive definite. Sharpness: multiplicity k-1 meets load k on
exactly N/2 challenges, for (N,q) in {(4,5),(8,17),(16,17),(8,5)}.
[T] Degree <2 on mu_8 in F_17: five challenges have agreement 5, and every
codeword line matches (u0,u1) in at most 4 positions. Same (N,k,|A|) fails
as soon as the degree is 2.
[P] If t<=floor((N-d)/3) and |A|>=3, pairwise intersections have size
>=N-2t and triple intersections have size >=d, so every challenge uses one
codeword line. The degree-2 witness has N-3t=-1<d, so it sits strictly
outside this hypothesis.
Place: finite-field interpolation. Even length is used for the degree-1
half-domain statement. Smoothness of the domain is not used. No
archimedean or ramified estimates. Not a general proximity-gap theorem.
Runtime about 1 second. The prize is not proved.
"""
from collections import Counter
from itertools import combinations

def pd_pivots(G):
    M = [row[:] for row in G]
    pivots = []
    n = len(M)
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c]), None)
        if piv is None:
            return False, pivots
        M[c], M[piv] = M[piv], M[c]
        pivots.append(M[c][c])
        inv = M[c][c]
        for i in range(c + 1, n):
            f = M[i][c]
            if f:
                M[i] = [inv * M[i][j] - f * M[c][j] for j in range(n)]
    return all(p > 0 for p in pivots), pivots

def gram(lines, q):
    r = [0] * q
    for L in lines:
        for x in L:
            r[x] += 1
    G = [[0] * q for _ in range(q)]
    for x, y in combinations(range(q), 2):
        both = sum(x in L and y in L for L in lines)
        G[x][y] = G[y][x] = both
    for x in range(q):
        G[x][x] = r[x]
    return G

single = pd_pivots(gram([set(range(5))], 5))
assert single[0] is False
near = [set(range(4))] + [{4, i} for i in range(4)]
ok, piv = pd_pivots(gram(near, 5))
assert ok and piv == [2, 3, 8, 60, 9216]
fano = [{0, 1, 2}, {0, 3, 4}, {0, 5, 6}, {1, 3, 5}, {1, 4, 6}, {2, 3, 6}, {2, 4, 5}]
assert pd_pivots(gram(fano, 7))[0]

def loads(points, q):
    out = {}
    for alpha in range(q):
        vals = [(b + alpha * a) % q for a, b in points]
        out[alpha] = max(Counter(vals).values())
    return out

def sharpness(N, q):
    k = N // 2 + 1
    pts = [(0, 0)] * (N // 2)
    for i in range(N // 2):
        pts.append((1, (-i) % q))
    ld = loads(pts, q)
    hit = [a for a, v in ld.items() if v >= k]
    assert max(Counter(pts).values()) == k - 1
    assert hit == list(range(N // 2))
    assert all(ld[i] == k for i in hit)

for N, q in ((4, 5), (8, 17), (16, 17), (8, 5)):
    sharpness(N, q)
    k = N // 2 + 1
    pts = [(0, 0)] * k + [(1, i) for i in range(N - k)]
    assert min(loads(pts, q).values()) >= k

# Degree-2 witness on mu_8 in F_17.
p, N = 17, 8
w = next(z for z in range(2, p) if pow(z, N, p) == 1 and len({pow(z, i, p) for i in range(N)}) == N)
dom = [pow(w, j, p) for j in range(N)]
U0 = lambda x: x % p
U1 = lambda x: 1
M, extras, B, gamma = list(range(4)), list(range(4, 8)), [0, 1, 2, 3], 4
x0, c = dom[0], 1
u0, u1 = [0] * N, [0] * N
for j in M:
    u0[j], u1[j] = U0(dom[j]), U1(dom[j])
for e, alpha in zip(extras, B):
    s = c * (dom[e] - x0) * pow(gamma - alpha, p - 2, p) % p
    assert s != 0
    u1[e] = (U1(dom[e]) + s) % p
    u0[e] = (U0(dom[e]) - alpha * s) % p

def evline(P, Q, alpha, x):
    # P,Q are (const, lin)
    return (P[0] + P[1] * x + alpha * (Q[0] + Q[1] * x)) % p

P, Q = (0, 1), (1, 0)  # U0=X, U1=1
for alpha in B:
    got = sum((u0[j] + alpha * u1[j] - evline(P, Q, alpha, dom[j])) % p == 0 for j in range(N))
    assert got == 5
# W = L(gamma) + (X - x0) = (gamma + (X - x0), and U1 contributes gamma*1)
# L(gamma)= U0+gamma U1 = X+gamma, plus c(X-x0)= X-x0, so const = gamma - x0, lin = 2? 
# U0+gamma*U1 = X + gamma, plus (X - x0) = 2X + (gamma - x0). Degree 1, coefficient 2.
Wx = lambda x: (U0(x) + gamma * U1(x) + c * (x - x0)) % p
assert sum((u0[j] + gamma * u1[j] - Wx(dom[j])) % p == 0 for j in range(N)) == 5
assert sum((u0[j] + gamma * u1[j] - evline(P, Q, gamma, dom[j])) % p == 0 for j in range(N)) == 4

best = 0
for a0, a1, b0, b1 in ((i, j, k, l) for i in range(p) for j in range(p) for k in range(p) for l in range(p)):
    m = sum(u0[t] == (a0 + a1 * dom[t]) % p and u1[t] == (b0 + b1 * dom[t]) % p for t in range(N))
    if m > best:
        best = m
assert best == 4

per = []
for alpha in range(p):
    vals = [(u0[j] + alpha * u1[j]) % p for j in range(N)]
    per.append(max(sum(vals[j] == (a0 + a1 * dom[j]) % p for j in range(N))
                   for a0 in range(p) for a1 in range(p)))
assert per[:5] == [5, 5, 5, 5, 5]
assert max(per[5:]) == 4

# The general-degree fence: N-3t >= d is required, and the witness violates it.
assert 8 - 3 * 3 < 2
assert 8 - 3 * 2 >= 2

def proof_fires(N, k, A):
    t = N - k
    delta = 2 * k - N
    return (N % 2 == 0 and k >= N // 2 + 1 and delta >= 2
            and A >= N // 2 + 1 and delta * A > N and (A * k - N) / (A - 1) > k - 1)

for N in (4, 8, 16, 32, 64):
    k = N // 2 + 1
    assert proof_fires(N, k, N // 2 + 1)
    assert not proof_fires(N, k, N // 2)

print("o026za ok")
