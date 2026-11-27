"""The explicit higher-order-MDS determinant at D = 4, a = 2: five chords of the moment curve with a common transversal.

Syndrome space P^3, moment points h_x = (1, x, x^2, x^3) (projectively = (x, .., x^4)); bad incidence = the line meets the
chord L_xy = span(h_x, h_y).  Pluecker vector of L_xy divided by (y - x): p_ij = (xy)^i h_{j-i-1}(x, y), i < j (complete
homogeneous h).  Four general lines have 2 transversals; a fifth is met iff the kernel m of the 5 x 6 matrix of dual
Pluecker rows lies on the Klein quadric: Delta = m01 m23 - m02 m13 + m03 m12 (m = signed 5 x 5 minors).  rank < 5 means
infinitely many transversals (four or more chords in one ruling of a quadric: an involution regulus).
Every 5-set of pairwise disjoint chords of mu_N (no shared point, so no transversal through a moment point is forced)
is evaluated modulo several primes p = 1 (mod N) at one primitive N-th root (Galois permutes the tuples, so counts do
not depend on the choice).  Zero modulo all three large primes = zero in characteristic 0 (checked again in C).
Reports: rank-deficient tuples, char-0 zeros (with their structure: max number of chords in one involution x y = c or
y = c x... i.e. orbit pairs of a dihedral involution), and accident tuples per small prime (zero mod p, not char 0).
usage: python3 transversal.py N primes(comma) [chunk]
"""
import sys, os, itertools, collections, cmath, math
import numpy as np
N = int(sys.argv[1]); SMALL = [int(t) for t in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] else []
CH = int(sys.argv[3]) if len(sys.argv) > 3 else 400000
BIG = [998244353, 754974721, 167772161]
pairs = list(itertools.combinations(range(N), 2)); pidx = {pq: k for k, pq in enumerate(pairs)}


def hcomp(k, x, y, p):
    return sum(pow(x, i, p) * pow(y, k - i, p) for i in range(k + 1)) % p


def chord_rows(p):
    g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
    w = pow(g, (p - 1) // N, p); dom = [pow(w, i, p) for i in range(N)]
    if os.environ.get('GENERIC'):                                 # control: generic points (fixed per run seed), not mu_N
        rr = __import__('random').Random(int(os.environ['GENERIC'])); dom = rr.sample(range(2, p), N)
    idx = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    rows = []
    for (i, j) in pairs:
        x, y = dom[i], dom[j]
        P = {(u, v): pow(x * y % p, u, p) * hcomp(v - u - 1, x, y, p) % p for (u, v) in idx}
        # dual (Klein) row: <l, L> = l01 L23 - l02 L13 + l03 L12 + l12 L03 - l13 L02 + l23 L01
        rows.append([P[(2, 3)], (-P[(1, 3)]) % p, P[(1, 2)], P[(0, 3)], (-P[(0, 2)]) % p, P[(0, 1)]])
    return np.array(rows, dtype=np.int64)


def bdet(A, p):
    """batched determinant mod p of (B, n, n) int64 arrays"""
    A = A.copy() % p; B, n, _ = A.shape; det = np.ones(B, dtype=np.int64); ar = np.arange(B)
    for c in range(n):
        nz = A[:, c:, c] != 0
        has = nz.any(axis=1)
        piv = c + np.argmax(nz, axis=1)
        det[~has] = 0
        sw = has & (piv != c)
        if sw.any():
            r1 = A[ar[sw], c].copy(); A[ar[sw], c] = A[ar[sw], piv[sw]]; A[ar[sw], piv[sw]] = r1
            det[sw] = (-det[sw]) % p
        pv = A[:, c, c].copy(); pv[~has] = 1
        det = det * (pv % p) % p
        inv = np.array([pow(int(v), p - 2, p) for v in pv], dtype=np.int64) if B < 0 else modinv(pv, p)
        for r in range(c + 1, n):
            f = A[:, r, c] * inv % p
            A[:, r, c:] = (A[:, r, c:] - f[:, None] * A[:, c, c:] % p) % p
    return det


def modinv(v, p):
    res = np.ones_like(v); base = v % p; e = p - 2
    while e:
        if e & 1: res = res * base % p
        base = base * base % p; e >>= 1
    return res


def delta(T, rows, p):
    A = rows[T]                                                   # (B, 5, 6)
    m = []
    for k in range(6):
        sub = np.delete(A, k, axis=2)
        d = bdet(sub, p)
        m.append(d if k % 2 == 0 else (-d) % p)
    rankdef = np.all(np.stack(m) == 0, axis=0)
    D = (m[0] * m[5] - m[1] * m[4] % p + m[2] * m[3]) % p
    return D, rankdef


def matchings(pts):
    if not pts: yield []; return
    a = pts[0]
    for i in range(1, len(pts)):
        rest = pts[1:i] + pts[i + 1:]
        for m in matchings(rest):
            yield [(a, pts[i])] + m


def all_tuples():
    M10 = list(matchings(list(range(10))))
    for S in itertools.combinations(range(N), 10):
        for m in M10:
            yield [pidx[(S[i], S[j])] for i, j in m]


def involution_profile(T):
    """max number of chords of T that are orbit pairs of one dihedral involution: x -> c/x (xy = c: i + j = const mod N)
    or x -> -x ... (rotation by N/2: j - i = N/2); returns (best count, kind)"""
    cnt = collections.Counter()
    for k in T:
        i, j = pairs[k]
        cnt[('refl', (i + j) % N)] += 1
        if (j - i) % N == N // 2: cnt[('half', 0)] += 1
    (kind, c), v = cnt.most_common(1)[0]
    return v, kind


primes = BIG + SMALL
rows = {p: chord_rows(p) for p in primes}
tot = 0; c0 = []; rk0 = []; acc = collections.Counter(); acc_ex = collections.defaultdict(list)
buf = []
def flush(buf):
    global tot
    T = np.array(buf, dtype=np.int64); tot += len(T)
    res = {p: delta(T, rows[p], p) for p in primes}
    z0 = np.ones(len(T), dtype=bool)
    for p in BIG: z0 &= res[p][0] == 0
    rk = np.ones(len(T), dtype=bool)
    for p in BIG: rk &= res[p][1]
    for k in np.nonzero(rk)[0]: rk0.append(tuple(T[k]))
    for k in np.nonzero(z0 & ~rk)[0]: c0.append(tuple(T[k]))
    for p in SMALL:
        z = (res[p][0] == 0) & ~z0
        acc[p] += int(z.sum())
        for k in np.nonzero(z)[0][:3]: acc_ex[p].append(tuple(T[k]))
for t in all_tuples():
    buf.append(t)
    if len(buf) >= CH:
        flush(buf); buf = []
        print(f"  ... {tot} tuples", flush=True)
if buf: flush(buf)
print(f"N={N}: {tot} 5-sets of pairwise disjoint chords", flush=True)
print(f"  infinitely many transversals (rank < 5): {len(rk0)}; involution profile "
      f"{dict(collections.Counter(involution_profile(T) for T in rk0))}", flush=True)
print(f"  common transversal in characteristic 0 (Delta = 0 mod all of {BIG}): {len(c0)}; involution profile "
      f"{dict(collections.Counter(involution_profile(T) for T in c0))}", flush=True)
for p in SMALL:
    print(f"  p = {p}: accident tuples (Delta = 0 mod p only) {acc[p]}  (glass prediction tot*phi/p ~ {tot / p:.0f} per prime ideal); "
          f"examples {[[pairs[k] for k in T] for T in acc_ex[p][:2]]}", flush=True)
for T in c0[:6]:
    print(f"  char-0 example: {[pairs[k] for k in T]} profile {involution_profile(T)}", flush=True)
