#!/usr/bin/env python3
"""Round note section 221: the singles lemma for pull-back lines. Exact identities checked over finite fields F_q (q = 1 mod 32, q <= 577),
as instances of polynomial identities; and the counting data of the scratch run notes/o026_scripts/gcd_by_s_20261021/ (recomputed here for
the decisive case). Runtime about 1 min.

Setting: N = 32, redundancy R = 16 (rate 1/2), margin a, t = R - a; the level-2 pull-back coordinate line u = delta_{p1},
w = delta_{p1 + 2 delta}, rows (e_{m+j})_{j<a} and (e_{m-2delta+j})_{j<a} with m = t - p1. T = S + pairs(U) with s antipodal-free singles S
and pairs over U in mu_16; X~(w) = prod_{u in U}(1 - u w), E_S(z) = A(z^2) + z B(z^2). Note a = s (mod 2) since R is even.

CLAIMS (each an assert):
 V1 [P] for every s <= a, every delta in {1, 2} and every challenge gamma in F_q: the window of T vanishes for gamma
        (e_{m+j} = gamma e_{m-2delta+j}, j < a) iff G(w) = X~(w)(1 - gamma w^delta) vanishes on the aligned range R_L, |R_L| = (a + s)/2.
        The singles drop out. Checked for all gamma at 600 random (T, prime) pairs over a in {3, 4, 5, 6}.
 V2 [P] the Sylvester lemma behind V1: the a conditions on g|R_L are the rows of a generalized Sylvester matrix of A and B, of column rank
        (a + s)/2 whenever A, B are coprime, which holds because S has no antipodal pair (a common root would be a pair {x, -x}).
        Checked: full column rank at 600 random S; rank deficient exactly when S contains an antipodal pair (control).
 V3 [T] the effective number of conditions min(a - 1, (a + s)/2 - 1) is visible in the gcd tail: at (32, 13, a = 3), line (5, 7), s = 1,
        505 of 2000 sets have a degree-one prime >= 2^6 in their minor ideal (random margin-3 tail 7.5), recomputed here.
The prize is not proved.
"""
import random, sys, math, time
T0 = time.time()
def stamp(): return "%.0fs" % (time.time() - T0)
N, R = 32, 16
PRIMES = [97, 193, 257, 353, 449, 577]

def omega(q):
    for g in range(2, q):
        r = pow(g, (q - 1) // N, q)
        if pow(r, N // 2, q) == q - 1: return r
def esyms_q(vals, q, mmax):
    e = [1] + [0] * mmax
    for x in vals:
        for k in range(mmax, 0, -1): e[k] = (e[k] + x * e[k - 1]) % q
    return e
def coef(seq, i): return seq[i] if 0 <= i < len(seq) else 0
def polymul(A, B, q):
    out = [0] * (len(A) + len(B) - 1)
    for i, x in enumerate(A):
        for j, y in enumerate(B): out[i + j] = (out[i + j] + x * y) % q
    return out

def check_case(a, s, delta, rnd):
    t = R - a; qp = (t - s) // 2
    p1 = rnd.randrange(0, R - 2 * delta); m = t - p1
    pr = rnd.sample(range(16), qp + s); P, Sidx = pr[:qp], pr[qp:]
    S = [x + 16 * rnd.randrange(2) for x in Sidx]; T = sorted(P + [x + 16 for x in P] + S)
    q = rnd.choice(PRIMES); w = omega(q) * 0 + pow(omega(q), rnd.choice(range(1, N, 2)), q)   # a random primitive 32nd root mod q
    pw = [pow(w, i, q) for i in range(N)]
    eT = esyms_q([pw[x] for x in T], q, t)
    U = [pw[2 * x] for x in P]                                   # squares: points of mu_16
    eU = esyms_q(U, q, qp); xt = [((-1) ** i * eU[i]) % q for i in range(qp + 1)]
    eS = esyms_q([pw[x] for x in S], q, s)
    A = [eS[2 * i] for i in range(s // 2 + 1)]; B = [eS[2 * i + 1] for i in range((s + 1) // 2)]
    # aligned range R_L
    Ce = [n // 2 for n in range(m, m + a) if n % 2 == 0]; Co = [(n - 1) // 2 for n in range(m, m + a) if n % 2 == 1]
    lo = min([c - (len(A) - 1) for c in Ce] + [c - (len(B) - 1) for c in Co]); hi = max(Ce + Co); RL = list(range(lo, hi + 1))
    assert len(RL) == (a + s) // 2, (a, s, len(RL))
    for gam in range(q):
        win = all((coef(eT, m + j) - gam * coef(eT, m - 2 * delta + j)) % q == 0 for j in range(a))
        gap = all((coef(xt, k) - gam * coef(xt, k - delta)) % q == 0 for k in RL)
        assert win == gap, (a, s, delta, q, gam, T)
    return 1

def sylvester_rank(a, s, rnd, with_pair=False):
    q = rnd.choice(PRIMES); w = omega(q); pw = [pow(w, i, q) for i in range(N)]
    if with_pair:
        x = rnd.randrange(16); rest = rnd.sample([y for y in range(16) if y != x], s - 2); S = [x, x + 16] + [y + 16 * rnd.randrange(2) for y in rest]
    else:
        S = [y + 16 * rnd.randrange(2) for y in rnd.sample(range(16), s)]
    eS = esyms_q([pw[x] for x in S], q, s)
    A = [eS[2 * i] for i in range(s // 2 + 1)]; B = [eS[2 * i + 1] for i in range((s + 1) // 2)]
    m = rnd.randrange(2 * delta_max + s, 40); L = (a + s) // 2
    Ce = [n // 2 for n in range(m, m + a) if n % 2 == 0]; Co = [(n - 1) // 2 for n in range(m, m + a) if n % 2 == 1]
    lo = min([c - (len(A) - 1) for c in Ce] + [c - (len(B) - 1) for c in Co]); cols = list(range(lo, lo + L))
    rows = [[coef(A, c - k) for k in cols] for c in Ce] + [[coef(B, c - k) for k in cols] for c in Co]
    # rank mod q
    M = [r[:] for r in rows]; rk = 0
    for c in range(L):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % q), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], q - 2, q); M[rk] = [x * inv % q for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % q:
                f = M[i][c]; M[i] = [(x - f * y) % q for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk, L
delta_max = 2

# ---- exact gcd-tail helpers (from notes/o026_scripts/gcd_by_s_20261021/within_gcd.py)

import itertools, math, random, sys, json, time
from sympy import factorint

def mul(a, b, H):
    r = [0] * H
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < H: r[k] += x * y
                    else: r[k - H] -= x * y
    return r
def sub(a, b): return [x - y for x, y in zip(a, b)]
def zeta(e, N):
    H = N // 2; e %= N; v = [0] * H
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
def esyms(T, N, mmax):
    H = N // 2; E = [[1] + [0] * (H - 1)] + [[0] * H for _ in range(mmax)]
    for x in T:
        z = zeta(x, N)
        for m in range(mmax, 0, -1):
            E[m] = [p + q for p, q in zip(E[m], mul(z, E[m - 1], H))]
    return E
def norm(a, N):
    H = N // 2
    M = []                                    # multiplication-by-a matrix in the power basis
    col = a[:]
    for i in range(H):
        M.append(col[:]); col = mul(col, zeta(1, N), H)
    # Bareiss determinant
    n = H; A = [row[:] for row in M]; prev = 1; sign = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if A[i][k] != 0), None)
            if sw is None: return 0
            A[k], A[sw] = A[sw], A[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]
def evalmod(a, w, q):
    s = 0; pw = 1
    for c in a:
        s = (s + c * pw) % q; pw = pw * w % q
    return s
def roots_of_unity(N, q):
    g = 2
    while True:
        r = pow(g, (q - 1) // N, q)
        if pow(r, N // 2, q) != 1: break
        g += 1
    return [pow(r, i, q) for i in range(1, N, 2)]       # primitive N-th roots: zeta -> r^odd

def analyse(N, t, a, p1, p2, sets):
    rows = []
    z0 = 0; qmax = []
    for T in sets:
        E = esyms(T, N, t)
        def ent(p, j):
            m = t - p + j
            if 0 <= m <= t:
                v = E[m]; return v if (t - m) % 2 == 0 else [-x for x in v]
            return [0] * (N // 2)
        U = [ent(p1, j) for j in range(a)]; W = [ent(p2, j) for j in range(a)]
        if not any(any(x) for x in W): continue
        minors = []
        for j, k in itertools.combinations(range(a), 2):
            d = sub(mul(U[j], W[k], N // 2), mul(U[k], W[j], N // 2))
            if any(d): minors.append(d)
        if not minors: z0 += 1; continue
        G = 0
        for d in minors:
            G = math.gcd(G, abs(norm(d, N)))
            if G == 1: break
        best = 1
        if G > 1:
            while G % 2 == 0: G //= 2
            if G > 1:
                for q in sorted(factorint(G), reverse=True):
                    if q % N != 1: continue
                    if any(all(evalmod(d, w, q) == 0 for d in minors) for w in roots_of_unity(N, q)):
                        best = q; break
        qmax.append(best)
    return z0, qmax

def run(N, t, a, lines, nsamp, seed):
    rnd = random.Random(seed); out = []
    total = math.comb(N, t)
    for (p1, p2) in lines:
        if nsamp is None: sets = list(itertools.combinations(range(N), t))
        else: sets = [tuple(sorted(rnd.sample(range(N), t))) for _ in range(nsamp)]
        t0 = time.time(); z0, qm = analyse(N, t, a, p1, p2, sets); n = len(qm)
        tail = {}
        for e in (4, 6, 8, 10, 12, 14, 16, 20, 24):
            P = 2 ** e; obs = sum(1 for q in qm if q >= P)
            heur = n * P ** (-(a - 2)) / ((a - 2) * math.log(P)) if a > 2 else None
            tail[e] = (obs, None if heur is None else round(heur, 3))
        rec = dict(N=N, t=t, a=a, line=(p1, p2), sets=len(sets), z0=z0, nonzero=n, qmax_top=sorted(qm)[-3:], tail=tail, secs=round(time.time() - t0))
        print(json.dumps(rec)); sys.stdout.flush(); out.append(rec)
    return out



if __name__ == "__main__":
    rnd = random.Random(2026); n = 0
    for _ in range(600):
        a = rnd.choice([3, 4, 5, 6]); s = rnd.choice([x for x in range(a % 2, a + 1, 2)]); delta = rnd.choice([1, 2])
        n += check_case(a, s, delta, rnd)
    print("V1 window gap <=> quotient G-gap for every challenge: %d cases, all challenges" % n, stamp()); sys.stdout.flush()
    full = defic = 0
    for _ in range(600):
        a = rnd.choice([4, 5, 6]); s = rnd.choice([x for x in range(a % 2, a + 1, 2) if x >= 2]); rk, L = sylvester_rank(a, s, rnd)
        assert rk == L, (a, s, rk, L); full += 1
        rk2, L2 = sylvester_rank(a, s, rnd, with_pair=True); defic += (rk2 < L2)
    assert defic == 600, defic
    print("V2 generalized Sylvester matrix: full column rank at %d antipodal-free defects, deficient at all %d defects with a pair" % (full, defic), stamp())
    sys.stdout.flush()
    rs = random.Random(5); sets = set()
    while len(sets) < 2000:
        pr = rs.sample(range(16), 7); P, Sg = pr[:6], pr[6:]
        sets.add(tuple(sorted(P + [x + 16 for x in P] + [x + 16 * rs.randrange(2) for x in Sg])))
    z0, qm = analyse(32, 13, 3, 5, 7, sorted(sets)); hits = sum(1 for x in qm if x >= 64)
    assert hits >= 400, hits
    print("V3 gcd tail, (32, 13, 3), line (5, 7), s = 1: %d of %d sets with a degree-one prime >= 2^6 (random tail 7.5)" % (hits, len(qm)), stamp())
    print("ALL CHECKS PASSED. The prize is not proved.")
