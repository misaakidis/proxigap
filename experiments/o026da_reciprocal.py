"""O026 §117 — the reciprocal lines, the silent middle record, and the vanishing-sum principle.

(a) [P] Duality collapse.  For the line X^m + eps X^{hi-m} (hi = n-k = t+a) the window rows i = 1..a-1 satisfy
        row_i = eps (-1)^t e_t(T) conj(row_{a-i})        (e_{t-u} = e_t conj(e_u), |e_t| = 1),
    so rows i and a-i vanish together and the line imposes only ceil((a-1)/2) independent conditions.  At rung 3 that is ONE
    equation, e_{m-1}(T) = -eps (-1)^t e_t conj(e_{m-2}(T)), which is why X^5 ± X^6, X^3 ± X^8, X^4 ∓ X^7 (pairs summing to hi = 11)
    are the runners-up of the ternary census at n = 32 (§116(e)).
(b) [P] The (m, m+1) line is the augmentation X^m E_{{n/2}}: pierced by T iff the coordinate line X^{m+1} is pierced by T ⊎ {n/2},
    i.e. e_m(T') = e_{m-1}(T') = 0 for the odd multiset T' of size t+1; at m = t/2 + 1 duality makes these one condition — THE
    MIDDLE RECORD OF T' IS SILENT.  Main subfamily: T' = P' ∪ {x}, P' mu_2-periodic with base Y' (0 in Y', |Y'| = t/2), e_{t/4}(Y') = 0,
    x free (the certificate does not depend on x): at n = 32 there are 13 base sets, 13 x 24 = 312 of the 400 pierced sets.
(c) [T] Growth: base sets 13 (n = 32) -> 2797 (n = 64), distinct certificates 13 -> 2601, against the two-term line's 113 -> 277,537:
    the silent-middle-record family sits one bracket below the two-term family (it is the coordinate staircase 3^{n/8} with a cut).
    Every base set with a silent record contains an antipodal pair (none is pair-free): a vanishing sum of 2-power roots of unity
    is a sum of antipodal pairs (Lam–Leung), the ramified-place reading; for pair-free sets this is §99's non-lacunarity.
"""
import numpy as np, itertools, random
random.seed(5)
def records(T, w):
    E = [1+0j] + [0j]*len(T)
    for x in T:
        for i in range(len(T), 0, -1): E[i] = E[i] + E[i-1]*w**x
    return np.array(E)
# (a)
n = 32; w = np.exp(2j*np.pi/n)
for a in (3, 4, 5):
    t = 8; k = n-t-a; hi = n-k
    for m in range(1, hi//2+1):
        if hi-m >= hi or hi-m == m: continue
        for eps in (1, -1):
            for _ in range(20):
                T = sorted(random.sample(range(n), t)); E = records(T, w)
                c = np.zeros(hi); c[m] = 1; c[hi-m] = eps
                rows = [sum(((-1)**u)*c[i+u]*E[u] for u in range(t+1) if i+u < hi) for i in range(a)]
                for i in range(1, a):
                    assert abs(rows[i] - eps*((-1)**t)*E[t]*np.conj(rows[a-i])) < 1e-9, (a, m, eps, i)
print("(a) reciprocal lines X^m + eps X^{hi-m}: row_i = eps(-1)^t e_t conj(row_{a-i}) — ceil((a-1)/2) independent conditions [P, checked n=32, a=3,4,5]")
# (b),(c)
out = {}
for n, r in ((32, 4), (64, 8)):
    h = n//2; w = np.exp(2j*np.pi/h); cnt = 0; certs = set(); pairfree = 0
    for rest in itertools.combinations(range(1, h), r-1):
        Y = (0,) + rest; E = records(Y, w)
        if abs(E[r//2]) < 1e-9:
            cnt += 1; S = set(Y)
            if all(((y + h//2) % h) not in S for y in Y): pairfree += 1
            certs.add((round(E[r//2+1].real, 6), round(E[r//2+1].imag, 6)))
    out[n] = (cnt, len(certs), pairfree)
    print(f"    n={n}: base sets with silent middle record {cnt}, distinct certificates {len(certs)}, pair-free among them {pairfree}")
assert out[32] == (13, 13, 0) and out[64] == (2797, 2601, 0)
print("(b)(c) silent-middle-record family: 13 -> 2797 base sets (two-term line: 113 -> 277,537), one bracket below; every solution has an antipodal pair [T]")
print("OK")
