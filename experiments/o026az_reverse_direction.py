"""O026 §60 -- THE REVERSE DIRECTION: an exact zero over Z, its Newton eigen-form, the exact
split into signed halves, and where it meets the forward (2-adic) chain.

Objects.  T subset Z/2h pair-free (no t, t+h both), zeta = zeta_{2h} (zeta^h = -1); over Z the
signed points are zeta^t.  Newton: 6 e3 = f^3 - 3 f p2 + 2 p3 with f = e1 = sum zeta^t,
p_k = sum zeta^{kt} = sigma_k(f) (Galois for k odd).  Writing y = zeta^2 (a primitive h-th root),
T = 2A u (2B+1), a = e1(A)(y), b = e1(B)(y):
      e3(T) = [e3(A) + y a e2(B)] + zeta [e2(A) b + y e3(B)]           (exact, over Z[zeta_h]),
and {1, zeta} is a Z[zeta_h]-basis, so e3(T) = 0 iff both brackets vanish.

WHAT THIS HARNESS ASSERTS (h = 8, 16; exhaustive pair-free T at h = 8, random at h = 16)
 (1) the exact split identity above, coefficientwise over Z (negacyclic arithmetic);
 (2) e3(T) = 0  <=>  sigma_3(f) = f (f^2 - 3 e2)  <=>  the triple-sum count M_u is h-periodic;
 (3) no pair-free T with |T| >= 3 at h = 8 has e3(T) = 0 (the census fact), and every T has
     v(e3) < 2h (no dark T) -- the forward chain's [T] reduction, re-read from the zero side.
Run: python3 experiments/o026az_reverse_direction.py      (~20 s)
"""
import os, sys, itertools, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def negmul(p, q, H):
    """product in Z[x]/(x^H + 1)"""
    r = np.zeros(H, dtype=np.int64)
    for i, c in enumerate(p):
        if c == 0: continue
        for j, d in enumerate(q):
            if d == 0: continue
            k = i + j
            if k >= H: r[k - H] -= c * d
            else: r[k] += c * d
    return r
def mono(t, H):
    v = np.zeros(H, dtype=np.int64); q, r = divmod(t, H); v[r] = (-1) ** q; return v
def esym(pts, k, H):
    """e_k of the points x^t (t in pts) in Z[x]/(x^H + 1)"""
    tot = np.zeros(H, dtype=np.int64)
    for cc in itertools.combinations(pts, k):
        m = np.zeros(H, dtype=np.int64); m[0] = 1
        for t in cc: m = negmul(m, mono(t, H), H)
        tot += m
    return tot
def val2(v):
    if not v.any(): return 10 ** 9
    q = 0
    while all(c % 2 == 0 for c in v): v = v // 2; q += 1
    return q
def check(T, h):
    H = h                          # ring Z[zeta_{2h}] = Z[x]/(x^h + 1)
    A = [t // 2 for t in T if t % 2 == 0]; B = [t // 2 for t in T if t % 2]
    # halves live in Z[y]/(y^{h/2} + 1), y = x^2: embed y^k -> x^{2k}
    def emb(p):
        r = np.zeros(H, dtype=np.int64)
        for k, c in enumerate(p):
            r += c * mono(2 * k, H)
        return r
    Hy = h // 2
    e3A, e1A, e2A = (emb(esym(A, k, Hy)) for k in (3, 1, 2)); e3B, e1B, e2B = (emb(esym(B, k, Hy)) for k in (3, 1, 2))
    y = mono(2, H); x = mono(1, H)
    Pe = e3A + negmul(negmul(y, e1A, H), e2B, H); Po = negmul(e2A, e1B, H) + negmul(y, e3B, H)
    e3 = esym(T, 3, H); f = esym(T, 1, H); e2 = esym(T, 2, H)
    assert np.array_equal(e3, Pe + negmul(x, Po, H))                               # (1)
    p3 = sum((mono(3 * t, H) for t in T), np.zeros(H, dtype=np.int64))
    lhs = p3; rhs = negmul(f, negmul(f, f, H) - 3 * e2, H)
    assert (not e3.any()) == np.array_equal(lhs, rhs)                             # (2) Newton eigen-form
    M = [0] * (2 * h)
    for cc in itertools.combinations(T, 3): M[sum(cc) % (2 * h)] += 1
    assert (not e3.any()) == all(M[u] == M[u + h] for u in range(h))              # (2) elementary form
    return e3
def main():
    h = 8; n0 = 0; zeros = 0; dark = 0
    for T in itertools.product(*[(None, s, s + h) for s in range(h)]):
        T = [t for t in T if t is not None]
        if len(T) < 3: continue
        e3 = check(T, h); n0 += 1
        if not e3.any(): zeros += 1
        elif val2(e3) * h >= 2 * h: dark += 1
    assert zeros == 0 and dark == 0
    print(f"h = 8: {n0} pair-free T with |T| >= 3: exact split and Newton eigen-form hold; zeros {zeros}, dark {dark}")
    random.seed(60); h = 16; cnt = 0
    for _ in range(300):
        T = [s + h * random.randint(0, 1) for s in range(h) if random.random() < 0.5]
        if len(T) < 3: continue
        check(T, h); cnt += 1
    print(f"h = 16: exact split and eigen-form on {cnt} random pair-free T")
    print("Safety(3) is not proved; the prize is not proved.")

if __name__ == '__main__':
    main()
