# R661 -- THE GAUSSIAN-PAIR FAMILY, CLOSED IN CLOSED FORM AT EVERY CONDUCTOR.
#
#  THEOREM.  Let h = 2^k, 1 <= i <= k-2, n = 2^i, C = H_i = nZ/h (so q = |C| = h/n >= 4),
#  u = n/2, and  S = C u {u, u + h/2}.  Then S is in the Boolean phase, and
#        F is NOT in Psi(V_S) -- so e_3(U) != 0 for EVERY sign vector on S.
#
#  PROOF (each step asserted below).
#  (1) THE FOLD KILLS THE COSET.  pi: R_h -> R_{h/2} is ANF-digit truncation (R659).  Every fibre
#      of C is doubly covered (h/2 in H_i), so pi(e1(S)) = 0; and pi(e2(S)) = c^2 with
#      c = e1(Sbar), Sbar = H_i' u {ubar} -- the Gaussian normal form of R658.
#  (2) THE LEVEL-1 ROWS ARE TWO MONOMIALS ON nZ.  gamma' = w^{h/2-n} is the H_i'-coset sum and
#      gamma'^2 = w^{h-2n} = 0 in R_{h/2} because n <= h/4.  Hence
#            Psi'(x^t) = x^t (gamma'^2 + x^{2 ubar} + x^{2t}) = x^{t + 2 ubar} + x^{3t},
#      and since 2*ubar = n and t in nZ, BOTH exponents lie in nZ/(h/2):
#            every level-1 row is supported on the subgroup nZ/(h/2).
#  (3) THE TARGET ESCAPES THAT SUBGROUP.  In e_3(S) = e_3(C) + (x^u+x^v) e_2(C) + x^{u+v} e_1(C),
#      the first and third terms are supported on nZ and h/2 + nZ respectively, and u = n/2 lies in
#      neither, so only the middle term reaches x^u:
#            (e_3 S)_u = (e_2 C)_0 - (e_2 C)_{h/2} = (1 - q/2) - 1 = -q/2,
#      whence F_u = (q/4 mod 2) and F_{u+h/2} = 1 - F_u, so  (pi F)_u = 1.
#  (4) CONCLUDE.  u = n/2 is NOT in nZ, so pi F is not in the span of the level-1 rows; the fold is
#      linear, so F is not in Psi(V_S).  QED
#
#  Verified below for every (h, i) in the family, h = 16 ... 256.
from collections import Counter

def rot(a, k, n): k %= n; return ((a << k) | (a >> (n - k))) & ((1 << n) - 1) if k else a
def mul2(a, b, n):
    o = 0
    for i in range(n):
        if (b >> i) & 1: o ^= rot(a, i, n)
    return o
def sig3(a, n):
    o = 0
    for i in range(n):
        if (a >> i) & 1: o ^= 1 << ((3 * i) % n)
    return o
def dig(g, k, n): return sum(1 for s in range(n) if (g >> s) & 1 and (s & k) == k) % 2
def pi(g, n):
    m = n // 2; o = 0
    for s in range(n):
        if (g >> s) & 1: o ^= 1 << (s % m)
    return o
def zmul(a, b, h):
    o = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < h: o[k] += ai * bj
                    else:     o[k - h] -= ai * bj
    return o
def zadd(*xs):
    h = len(xs[0]); o = [0] * h
    for x in xs:
        for i, v in enumerate(x): o[i] += v
    return o
def zmono(s, h):
    o = [0] * h; s %= 2 * h
    if s < h: o[s] = 1
    else:     o[s - h] = -1
    return o
def zelems(S, h, J=3):
    e = [[0] * h for _ in range(J + 1)]; e[0][0] = 1
    for s in S:
        u = zmono(s, h)
        for i in range(J, 0, -1):
            t = zmul(e[i - 1], u, h); e[i] = [p + q for p, q in zip(e[i], t)]
    return e
def m2(z): return sum(1 << i for i, c in enumerate(z) if c % 2)
def in_span(vs, t):
    B = {}
    for v in vs:
        cur = v
        for p in sorted(B, reverse=True):
            if (cur >> p) & 1: cur ^= B[p]
        if cur: B[cur.bit_length() - 1] = cur
    x = t
    for p in sorted(B, reverse=True):
        if (x >> p) & 1: x ^= B[p]
    return x == 0

print("=" * 78); print("R661  the Gaussian-pair family, closed at every conductor"); print("=" * 78)
print("\n   h    i    n    q   (e3S)_u  -q/2   (piF)_u   rows on nZ   u in nZ   F not in Psi(V_S)")
count = 0
for h in (16, 32, 64, 128, 256):
    k = h.bit_length() - 1
    for i in range(1, k - 1):                       # i <= k-2 guarantees n <= h/4
        n = 1 << i; C = list(range(0, h, n)); q = len(C); m = h // 2
        u = n // 2; v = (u + h // 2) % h
        EC = zelems(C, h, 3)
        c1, c2, c3 = m2(EC[1]), m2(EC[2]), m2(EC[3])
        # --- the Boolean phase
        P2 = (1 << u) ^ (1 << v)
        assert c3 ^ mul2(P2, c2, h) ^ mul2(1 << ((u + v) % h), c1, h) == 0, "Boolean phase"
        e1 = c1 ^ P2; e2 = c2 ^ mul2(P2, c1, h) ^ (1 << ((u + v) % h))
        S = C + [u, v]
        rows = [sig3(1 << s, h) ^ mul2(e1, 1 << ((2 * s) % h), h) ^ mul2(e2, 1 << s, h) for s in S]
        # --- (1) the fold kills the coset
        assert pi(e1, h) == 0, "(1) pi(e1) = 0"
        ub = u % m
        gp = sum(1 << j for j in range(0, m, n))                 # gamma' = H_i'-coset sum
        assert mul2(gp, gp, m) == 0, "(2) gamma'^2 = 0"
        c = gp ^ (1 << ub)                                        # c = e1(Sbar)
        assert pi(e2, h) == mul2(c, c, m), "(1) pi(e2) = c^2"
        # --- (2) the level-1 rows are two monomials on nZ
        prow = [pi(r, h) for r in rows]
        simple = [(1 << ((t + 2 * ub) % m)) ^ (1 << ((3 * t) % m)) for t in range(0, m, n)]
        assert set(prow) <= set(simple) | {0}, "(2) row form"
        on_nZ = all(all(p % n == 0 for p in range(m) if (r >> p) & 1) for r in prow)
        assert on_nZ, "(2) rows supported on nZ"
        # --- (3) the target escapes
        xu, xv, xuv = zmono(u, h), zmono(v, h), zmono(u + v, h)
        E3 = zadd(EC[3], zmul(zadd(xu, xv), EC[2], h), zmul(xuv, EC[1], h))
        assert EC[3][u] == 0 and zmul(xuv, EC[1], h)[u] == 0, "(3) terms 1 and 3 miss x^u"
        assert EC[2][0] == 1 - q // 2 and EC[2][h // 2] == 1, "(3) the two e2(C) coefficients"
        assert E3[u] == -q // 2, "(3) (e3 S)_u = -q/2"
        F = sum(1 << j for j, t in enumerate(E3) if (t // 2) % 2)
        assert ((F >> u) & 1) == (q // 4) % 2, "(3) F_u = q/4 mod 2"
        assert ((F >> u) & 1) ^ ((F >> ((u + h // 2) % h)) & 1) == 1, "(3) (pi F)_u = 1"
        pF = pi(F, h)
        assert (pF >> u) & 1 == 1
        # --- (4) conclude, and cross-check against the direct span test
        assert u % n != 0, "(4) u = n/2 is not in nZ"
        assert not in_span(prow, pF), "(4) pi F outside the level-1 span"
        assert not in_span(rows, F), "(4) cross-check: F outside Psi(V_S)"
        count += 1
        print(f"{h:5d} {i:4d} {n:4d} {q:4d} {E3[u]:9d} {-q//2:6d} {(pF>>u)&1:8d}"
              f"   {str(on_nZ):>9}   {str(u%n!=0):>7}   {str(not in_span(rows,F)):>16}")
print(f"\n   {count}/{count} members of the family verified at h = 16 ... 256.")
print("   Every step of the proof is asserted; the last column is an independent span test.")
print("\n   SCOPE: this is the GAUSSIAN-PAIR slice (v = u + h/2).  The non-Gaussian pairs")
print("   (v != u + h/2) are killed by eps at level 0 in most cases but a growing number")
print("   (2 / 8 / 22 at h = 32 / 64 / 128) still need the level-1 rank test -- not closed here.")
print("\n" + "=" * 78); print("all assertions passed"); print("=" * 78)
