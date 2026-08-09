"""Shared machinery: exact norms and ideal indices in Z[zeta_32].

The band conditions at (n=32, m, w) are p_k = sum_{j in S} zeta^{kj} = 0 for
k = 1..w.  Let I(S) = (p_1, ..., p_w) as an ideal of Z[zeta_32].

THEOREM (any w).  Split configurations by whether I(S) = 0.
  * I(S) = 0 means S solves the band in CHARACTERISTIC ZERO, hence at every p.
    These contribute Lambda_0 to G(0) at every prime and are not sporadic.
  * For I(S) != 0:
        S solves mod p  <=>  some place above p kills every generator
                        <=>  I(S) sits inside a prime above p
                        <=>  p | N(I(S)).
Hence  G(0) at p = Lambda_0 + #{S : I(S) != 0 and p | N(I(S))},
and p is SPORADICALLY hot exactly when p divides some NONZERO ideal norm.

By contrast gcd_k N(p_k) only asks each generator to die SOMEWHERE.  It is a
multiple of N(I(S)), so it is the necessary condition, not the sufficient one.
"""
from itertools import combinations

N16, NN = 16, 32

def isprime(k):
    if k < 2: return False
    if k % 2 == 0: return k == 2
    d = 3
    while d * d <= k:
        if k % d == 0: return False
        d += 2
    return True

def factor(k):
    f, d = {}, 2
    while d * d <= k:
        while k % d == 0:
            f[d] = f.get(d, 0) + 1
            k //= d
        d += 1
    if k > 1: f[k] = f.get(k, 0) + 1
    return f

def prim_root(n, p):
    for x in range(2, p):
        if pow(x, n, p) == 1 and all(pow(x, d, p) != 1 for d in range(1, n)):
            return x

def coeffs(S, mult):
    """Coefficient vector of sum_{j in S} zeta^{mult*j}, reduced by zeta^16 = -1."""
    c = [0] * N16
    for j in S:
        e = (mult * j) % NN
        if e < N16: c[e] += 1
        else:       c[e - N16] -= 1
    return c

def shift(c, i):
    """Coefficient vector of zeta^i * c."""
    out = [0] * N16
    for k in range(N16):
        if c[k] == 0: continue
        t = k + i
        if t < N16: out[t] += c[k]
        else:       out[t - N16] -= c[k]
    return out

def lattice_index(rows):
    """[Z^16 : L] for L spanned by rows (Hermite normal form); 0 if rank < 16.

    For a single element this is |N(x)|; for several it is the absolute norm
    N(I) of the ideal they generate."""
    M = [r[:] for r in rows]
    r = 0
    for col in range(N16):
        while True:
            nz = [i for i in range(r, len(M)) if M[i][col]]
            if not nz: return 0
            i0 = min(nz, key=lambda i: abs(M[i][col]))
            M[r], M[i0] = M[i0], M[r]
            done = True
            for i in range(r + 1, len(M)):
                if M[i][col]:
                    q = M[i][col] // M[r][col]
                    if q:
                        for j in range(col, N16): M[i][j] -= q * M[r][j]
                    if M[i][col]: done = False
            if done: break
        r += 1
        if r == N16: break
    if r < N16: return 0
    idx = 1
    for i in range(N16): idx *= abs(M[i][i])
    return idx

def norm(c):
    return lattice_index([shift(c, i) for i in range(N16)])

def ideal_norm(S, w):
    rows = []
    for k in range(1, w + 1):
        c = coeffs(S, k)
        rows.extend(shift(c, i) for i in range(N16))
    return lattice_index(rows)

# sanity
assert norm([1] + [0]*15) == 1,        "N(1) = 1"
assert norm([0,1] + [0]*14) == 1,      "N(zeta) = 1"
assert norm([1,1] + [0]*14) == 2,      "N(1+zeta) = 2"

def affine_perms():
    return [tuple((k*j + t) % NN for j in range(NN))
            for k in range(1, NN, 2) for t in range(NN)]

def orbit_reps(m):
    """One representative per orbit of m-subsets under j -> kj+t (order 512).

    Built by explicit closure: every m-subset is marked, which is the
    exhaustiveness proof.  Both N(p_k) and N(I) are affine-invariant --
    rotation multiplies each p_k by the unit zeta^{kt}, and S -> kS is the
    Galois action sigma_k, under which norms are invariant."""
    perms = affine_perms()
    seen, reps = set(), []
    for S in combinations(range(NN), m):
        v = 0
        for j in S: v |= 1 << j
        if v in seen: continue
        reps.append(S)
        for pm in perms:
            u = 0
            for j in S: u |= 1 << pm[j]
            seen.add(u)
    return reps, len(seen), perms
