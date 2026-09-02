"""O026f -- THE ODD-ODD PINCER: the base of the induction, two laws, and the conditional proof of the even-split law.

Odd-odd halves (|A|, |B| odd, both pair-free in Z/h; a, b units, gamma(a), gamma(b) in (w^4) by Lemma A with alpha=0):
   dark/phase to depth m  <=>  E2 = gamma(a) = y gamma(b)  (mod w^m),  E2 = e2(A) + y e2(B)
                          <=>  gamma(a) = y gamma(b)  AND  e2(B) = y^{-1} rho(A),   rho(X) := e3(X)/e1(X) = gamma(x) + e2(X)
   ("compatible defects" + "mutual reflection": each pair record is the other's normalized triple record, twisted).
The matching depth m(A,B) := min( v(E2 + gamma(a)), v(E2 + y gamma(b)) ).  Phase <=> m >= h/2.

 (1) THE FIRST RUNG [P, finite]: m >= 6  =>  e2(A), e2(B) in (w^4).  (Conductor-8 patterns: the images of
     A -> (xi(A), e2(A)) and B -> (y e2(B), y xi(B)) mod w^6 meet only where both components vanish mod w^4.)
 (2) NEGATIVE: m <= 5 is NOT universal (h=16 exhaustive max is 5, but m = 8 occurs at h = 32, 64); deep pairs are not
     symmetry images of each other.
 (3) LAW L1 [M]:  m(A,B) <= min(v(e2(A)), v(e2(B))) + 2.   Exhaustive at h = 16 (10.7M pairs), random h = 32, 64, 128.
 (4) LAW L2 [M + derivation of the extremal family]:  v(e2(A)) <= h/2 - 4  for odd pair-free A with |A| >= 3.
     Exhaustive at h = 16 (spectrum {0, 2, 4}).  Via the recursion  e2(A) = F(E2' + a'a'') + w F(a'a'')  (A = 2A' u (2A''+1)),
     v(e2(A)) = min(2 v'(E2' + a'a''), 2 v'(a'a'') + 1), the family {point} u (2*[0,h/4)+1) attains exactly h/2 - 4.
 (5) THEOREM (conditional on L1, L2).  No phase member has odd-odd halves:  m <= (h/2 - 4) + 2 < h/2.
     This is THE_BOOLEAN_CHART 6's even-split law; with O026 11 the born bound is then open only in case I.
 (6) THE TOWER [T]: R_h = R_{h/2}[w]/(w^2 - w') and every record splits, f = F(f_e) + w F(f_o), v(f) = min(2v'(f_e), 2v'(f_o)+1):
     a = F(a'+a'') + w F(a''),  e2(A) = F(E2'+a'a'') + w F(a'a''),  e3bar(T) = F(EE+OO) + w F(OO).

Run: python3 experiments/o026f_odd_odd.py   (~8 minutes)
"""
import os, sys, random, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026b_spine_defect import ek, depth, add, mul, ymul, superset_zeta, gamma, wmul, winv

def dep(z): return next((j for j in range(len(z)) if z[j]), len(z))
def pf(n, p, rng):
    X = [x for x in range(n) if rng.random() < p]
    return [x for x in X if (x + n // 2) % n not in X or x < (x + n // 2) % n]
def prep(A, n, yw):
    e2 = superset_zeta(ek(A, 2, n), n); g = gamma(ek(A, 1, n), n)
    return (tuple(A), e2, g, wmul(yw, e2, n), wmul(yw, g, n), dep(e2))
def mm(P, Q):
    E2 = add(P[1], Q[3]); return min(dep(add(E2, P[2])), dep(add(E2, Q[4])))

if __name__ == "__main__":
    rng = random.Random(0)
    # (1) first rung, finite at conductor 8
    N = 8
    def z8(b):
        F = list(b); s = 1
        while s < N:
            for i in range(N):
                if not (i & s): F[i] ^= F[i | s]
            s <<= 1
        return F
    def w8(u, v):
        r = [0] * N
        for i, x in enumerate(u):
            if x:
                for j, y in enumerate(v):
                    if y and i + j < N: r[i + j] ^= 1
        return r
    def inv8(u):
        nil = list(u); nil[0] = 0; inv = [1] + [0] * 7; p = inv[:]
        for _ in range(N):
            p = w8(p, nil)
            if not any(p): break
            inv = add(inv, p)
        return inv
    Y8 = z8([0, 1, 0, 0, 0, 0, 0, 0]); img1 = set(); img2 = set()
    for m in itertools.product(range(4), repeat=N):
        if sum(m) % 2 == 0: continue
        e1 = [c % 2 for c in m]; e2 = [0] * N
        for c in range(N):
            if (m[c] * (m[c] - 1) // 2) % 2: e2[(2 * c) % N] ^= 1
            for d in range(c + 1, N):
                if (m[c] * m[d]) % 2: e2[(c + d) % N] ^= 1
        s3 = [0] * N
        for i, x in enumerate(e1):
            if x: s3[(3 * i) % N] ^= 1
        aw = z8(e1); g = add(w8(aw, aw), w8(z8(s3), inv8(aw))); e2w = z8(e2); xi = add(e2w, g)
        img1.add((tuple(xi[:6]), tuple(e2w[:6]))); img2.add((tuple(w8(Y8, e2w)[:6]), tuple(w8(Y8, xi)[:6])))
    inter = img1 & img2
    assert all(not any(p[0][:4]) and not any(p[1][:4]) for p in inter)
    print(f"(1) first rung: conductor-8 images meet in {len(inter)} points, all with xi, e2 = 0 mod w^4  =>  m >= 6 forces e2(A), e2(B) in (w^4)")
    # (3)+(4) exhaustive h = 16
    n = 16; yw = superset_zeta([0, 1] + [0] * (n - 2), n); odd = []
    for mask in range(1, 1 << n):
        A = [i for i in range(n) if mask >> i & 1]
        if len(A) % 2 == 0 or any((x + n // 2) % n in A for x in A): continue
        odd.append(prep(A, n, yw))
    exc = Counter(); mspec = Counter()
    for P in odd:
        for Q in odd:
            if len(P[0]) + len(Q[0]) < 3: continue
            m = mm(P, Q); exc[m - min(P[5], Q[5])] += 1; mspec[m] += 1
    assert max(exc) <= 2 and max(mspec) < n // 2
    print(f"(3) L1 at h=16, exhaustive {sum(exc.values())} pairs: m - min(v(e2A), v(e2B)) spectrum {dict(sorted(exc.items()))}; m spectrum {dict(sorted(mspec.items()))}")
    v2 = Counter(P[5] for P in odd if len(P[0]) >= 3)
    assert max(v2) <= n // 2 - 4
    print(f"(4) L2 at h=16, exhaustive: v(e2(A)) over odd pair-free A, |A| >= 3: {dict(sorted(v2.items()))}  (bound h/2-4 = {n//2-4})")
    # (2)+(3) random at larger h
    for h in (32, 64, 128):
        n = h; yw = superset_zeta([0, 1] + [0] * (n - 2), n); exc = Counter(); mmax = 0; tries = 0
        while tries < 500:
            A = pf(n, rng.choice([0.1, 0.3, 0.5]), rng); B = pf(n, rng.choice([0.1, 0.3, 0.5]), rng)
            if len(A) % 2 == 0 or len(B) % 2 == 0 or len(A) + len(B) < 3: continue
            tries += 1; P = prep(A, n, yw); Q = prep(B, n, yw); m = mm(P, Q); exc[m - min(P[5], Q[5])] += 1; mmax = max(mmax, m)
        assert max(exc) <= 2
        S = [0] + [2 * j + 1 for j in range(h // 4)]
        print(f"    h={h}: L1 excess spectrum {dict(sorted(exc.items()))}, max m seen {mmax} (h/2 = {h//2}); L2 extremal family v(e2) = {depth(ek(S, 2, n), n)} = h/2-4")
    # (6) the tower: record recursions
    ok = Nn = 0
    for h in (16, 32):
        m2 = h // 2
        for _ in range(200):
            A = pf(h, 0.4, rng)
            if not A: continue
            A1 = sorted((x // 2) % m2 for x in A if x % 2 == 0); A2 = sorted(((x - 1) // 2) % m2 for x in A if x % 2)
            e2A = ek(A, 2, h); ev = [e2A[2 * i] for i in range(m2)]; od = [e2A[2 * i + 1] for i in range(m2)]
            a1, a2 = ek(A1, 1, m2), ek(A2, 1, m2)
            E2p = add(ek(A1, 2, m2), ymul(ek(A2, 2, m2), m2)); pr = mul(a1, a2, m2)
            e2w = superset_zeta(e2A, h); we = [e2w[2 * i] for i in range(m2)]; wo = [e2w[2 * i + 1] for i in range(m2)]
            Nn += 1; ok += (ev == E2p and od == pr and depth(e2A, h) == min(2 * dep(we), 2 * dep(wo) + 1))
    assert ok == Nn
    print(f"(6) tower recursion e2(A) = F(E2' + a'a'') + w F(a'a''), v = min(2v'(even), 2v'(odd)+1): {ok}/{Nn}")
    print("(5) L1 + L2  =>  odd-odd matching depth <= h/2 - 2 < h/2: the even-split law, conditional on L1, L2.")
    print("Safety(3) is not proved; the prize is not proved.")
