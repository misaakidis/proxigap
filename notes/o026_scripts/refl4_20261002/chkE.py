# Is the non-even hit at (64,4) a characteristic-zero certificate or an accident of one prime?
# For the index set E, test whether some gamma admits a polynomial c of degree <= N-M agreeing with r_gamma off E,
# over several primes q = 1 mod 64 and every primitive 64th root of unity (all primes above q).
import sys
n, M = 64, 4; N = n//2; D = N-M; npr = n//M; mp_ = npr//2-1
E = [1, 4, 5, 7, 10, 12, 13, 16, 18, 19, 20, 24, 26, 27, 28, 33, 34, 36, 40, 41, 45, 47, 48, 53, 54, 55, 57, 61, 62, 63]
def isp(m):
    i = 2
    while i*i <= m:
        if m % i == 0: return False
        i += 1
    return True
def rank(rows, q):
    rows = [r[:] for r in rows]; rk = 0; nc = len(rows[0])
    for c in range(nc):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]; iv = pow(rows[rk][c], q-2, q); rows[rk] = [v*iv % q for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [(u - f*v) % q for u, v in zip(rows[i], rows[rk])]
        rk += 1
    return rk
def test(q, g):
    z = [pow(g, a, q) for a in range(n)]; x = z[M//2]; zj = pow(x, mp_, q)
    A = [a for a in range(n) if a not in E]; rows = []
    for a in A:
        w = pow(z[a], M, q); chi = pow(z[a], N, q)
        r0 = chi*sum(pow(x, i, q)*pow(w, mp_-i, q) for i in range(mp_+1)) % q; r1 = chi*(pow(w, mp_, q)+zj) % q
        rows.append([pow(z[a], k, q) for k in range(D+1)] + [(-r1) % q, (-r0) % q])
    return rank(rows, q), len(rows[0])
q0, g0 = 1000000321, 921814036
print("found at q =", q0, ": rank, columns =", test(q0, g0))
hits = 0; tot = 0
for k in range(1, 64, 2):
    r, c = test(q0, pow(g0, k, q0)); tot += 1; hits += r < c
print("same prime number, all 32 primitive roots: certificate at", hits, "of", tot)
q = 10**9 - (10**9 % 64) + 1; cnt = 0
while cnt < 6:
    q += 64
    if not isp(q) or q == q0: continue
    g = next(pow(a, (q-1)//n, q) for a in range(2, 200) if pow(pow(a, (q-1)//n, q), N, q) != 1)
    h = sum(test(q, pow(g, k, q))[0] < D+3 for k in range(1, 64, 2)); print("q =", q, ": certificate at", h, "of 32 primitive roots"); cnt += 1
