"""The obstruction to the generic count is a shortened tensor code (scroll note, section 40).  Exact; mu_16, p = 97.

Gluing system: unknowns P_i (degree < k, i = 1..M) and a line (alpha_x, beta_x) at each point; one equation
P_i(x) = alpha_x + z_i beta_x per incidence x in A_i.  With h0 = dim of solutions and h1 = dim of the cokernel:
Claims asserted (300 random configurations, k = 4, M = 4..6, |A_i| = 9..12, random challenges):
  [P] h0 - h1 = M k + 2N - #incidences                                  (Euler characteristic);
  [P] non-trivial dimension = h0 - 2k - sum_x (2 - delta_x)^+ = (M - 2) k - cross + h1;
  [P] h1 = dim { lambda on the incidences : every row is a dual codeword of RS[k], every column lies in
      GRS_{M-2}(z) }, the tensor code RS-dual (x) GRS_{M-2}(z) shortened to the agreement pattern.
Runtime: a few seconds.
"""
import random
random.seed(5); p, N, k = 97, 16, 4
g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); om = pow(g, (p - 1) // N, p)
X = [pow(om, i, p) for i in range(N)]
def rank(Mx):
    Mx = [r[:] for r in Mx]; rk = 0
    for col in range(len(Mx[0]) if Mx else 0):
        pr = next((i for i in range(rk, len(Mx)) if Mx[i][col] % p), None)
        if pr is None: continue
        Mx[rk], Mx[pr] = Mx[pr], Mx[rk]; iv = pow(Mx[rk][col], -1, p); Mx[rk] = [v * iv % p for v in Mx[rk]]
        for i in range(len(Mx)):
            if i != rk and Mx[i][col] % p: f = Mx[i][col]; Mx[i] = [(a - f * b) % p for a, b in zip(Mx[i], Mx[rk])]
        rk += 1
    return rk
pos = 0
for _ in range(300):
    M = random.randint(4, 6); zs = random.sample(range(p), M); A = [set(random.sample(range(N), random.randint(9, 12))) for _ in range(M)]
    inc = [(i, x) for i in range(M) for x in sorted(A[i])]
    # gluing system: columns = M k coefficients, then alpha_x, beta_x
    G = []
    for i, x in inc:
        row = [0] * (M * k + 2 * N)
        for e in range(k): row[i * k + e] = pow(X[x], e, p)
        row[M * k + 2 * x] = p - 1; row[M * k + 2 * x + 1] = (-zs[i]) % p; G.append(row)
    R = rank(G); h0 = M * k + 2 * N - R; h1 = len(inc) - R
    delta = [sum(x in A[i] for i in range(M)) for x in range(N)]; cross = sum(max(0, d - 2) for d in delta)
    nontriv = h0 - 2 * k - sum(max(0, 2 - d) for d in delta)
    assert h0 - h1 == M * k + 2 * N - len(inc) and nontriv == (M - 2) * k - cross + h1 and nontriv >= 0
    # tensor code shortened to the incidences: constraints = rows in the dual of RS[k], columns orthogonal to 1 and z
    C = []
    for i in range(M):
        for e in range(k): C.append([pow(X[x], e, p) if j == i else 0 for (j, x) in inc])
    for x in range(N):
        C.append([1 if y == x else 0 for (j, y) in inc]); C.append([zs[j] if y == x else 0 for (j, y) in inc])
    assert len(inc) - rank(C) == h1
    pos += h1 > 0
assert pos > 0
print(f"300 configurations, obstruction non-zero in {pos}"); print("PASS")
