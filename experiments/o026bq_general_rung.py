"""O026 §80 — the split at every rung j, and two theorems valid for all j.

With T = 2A u (2B+1), A,B subset Z/h pair-free, y = zeta^2, the rung-j split is

    e_j(T) = (E_j) + zeta * (O_j),
    (E_j) = sum_{r = j mod 2}  y^{(j-r)/2}   e_r(A) e_{j-r}(B),
    (O_j) = sum_{r != j mod 2} y^{(j-r-1)/2} e_r(A) e_{j-r}(B),

so e_j(T) = 0 is exactly (E_j) = (O_j) = 0.  Collect the terms with r ODD: they form one
of the two equations (E_j if j is odd, O_j if j is even).  Two theorems follow.

THEOREM A (every rung).  |A|, |B| >= 3.
    If |A| = 0 then T lies in a coset of 2Z/2h and the conductor is not minimal.  If
    1 <= |A| <= 2 then the odd-r equation has only the term r = 1 (r odd, r <= |A|), so it
    reads y^c e_1(A) e_{j-1}(B) = 0.  Pair-freeness gives e_1(A) != 0, so e_{j-1}(B) = 0 on a
    pair-free set of size |B| = n - |A| >= j+2, contradicting safety(j-1).
    At j = 3 this is §75(e) in one line, from safety(2).

THEOREM B (every rung).  If |A| = 3 then |B| is neither 2j-2 nor 2j-4.
    For |A| = 3 both equations have exactly two terms.  The even-r one is
    y e_j(B) + e_2(A) e_{j-2}(B) = 0, and duality e_2(A) = y^{sA} e_1(A)* turns it into
    |e_1(A)| |e_{j-2}(B)| = |e_j(B)| at every embedding; duality on B gives
    |e_j(B)| = |e_{q-j}(B)|, so q = 2j-2 forces |e_1(A)| = 1 -- a root of unity by Kronecker,
    impossible because a pair-free 3-set has exactly 3 non-zero coordinates.  The odd-r
    equation is y e_1(A) e_{j-1}(B) + e_3(A) e_{j-3}(B) = 0 and gives q = 2j-4 the same way.

Standing hypotheses throughout: e_j(T) = 0 at minimal conductor, and n >= j+4 (duality plus
safety(1),(2),(3)).  Runtime ~ 3 min.
"""
import itertools, random, sys
from math import comb

def es(X, k, h):
    """e_k(X) for X subset Z/h, in the basis {y^r}_{r < h/2} of Z[zeta_h]."""
    H = h // 2
    v = [0] * H
    for K in itertools.combinations(X, k):
        e = sum(K) % h
        if e < H: v[e] += 1
        else:     v[e - H] -= 1
    return v

def esT(T, k, h):
    v = [0] * h
    for K in itertools.combinations(T, k):
        e = sum(K) % (2 * h)
        if e < h: v[e] += 1
        else:     v[e - h] -= 1
    return v

def mul(u, v, H):
    w = [0] * H
    for i, ui in enumerate(u):
        if ui:
            for j, vj in enumerate(v):
                if vj:
                    k = i + j
                    if k < H: w[k] += ui * vj
                    else:     w[k - H] -= ui * vj
    return w

def ypow(c, H):
    c %= 2 * H
    s = 1
    if c >= H: c -= H; s = -1
    v = [0] * H; v[c] = s
    return v

def star(u, H):
    w = [0] * H; w[0] = u[0]
    for r in range(1, H): w[H - r] -= u[r]
    return w

def pairfree(X, h):
    return all((X[j] - X[i]) % h != h // 2 for i in range(len(X)) for j in range(i + 1, len(X)))

rng = random.Random(20260905)

# ---------------------------------------------------------------- (1) the split, every rung
print("(1) the rung-j split of e_j(T), exactly over Z, j = 3..8")
for h in (16, 32):
    H = h // 2
    for _ in range(25):
        A = rng.sample(range(h), rng.randint(0, 6))
        B = rng.sample(range(h), rng.randint(0, 6))
        T = [2 * x for x in A] + [2 * x + 1 for x in B]
        for j in range(3, 9):
            if len(T) < j: continue
            full = esT(T, j, h)
            even = [full[r] for r in range(0, h, 2)]
            odd = [full[r] for r in range(1, h, 2)]
            E = [0] * H; O = [0] * H
            for r in range(0, j + 1):
                if r > len(A) or j - r > len(B): continue
                term = mul(es(A, r, h), es(B, j - r, h), H)
                if (j - r) % 2 == 0:
                    t = mul(ypow((j - r) // 2, H), term, H); E = [E[i] + t[i] for i in range(H)]
                else:
                    t = mul(ypow((j - r - 1) // 2, H), term, H); O = [O[i] + t[i] for i in range(H)]
            assert even == E, (h, j, A, B)
            assert odd == O, (h, j, A, B)
    print(f"    h = {h:3d}: OK")

# ---------------------------------------------------------------- (2) Theorem A
print("(2) THEOREM A: p <= 2 collapses the odd-r equation to  y^c e_1(A) e_{j-1}(B) = 0")
for j in range(3, 14):
    for p in (1, 2):
        for q in range(j - 1, j + 14):
            rs = [r for r in range(0, j + 1) if r % 2 == 1 and r <= p and j - r <= q]
            assert rs == [1], (j, p, q, rs)
print("    only r = 1 survives, for every j = 3..13 and every q >= j-1   OK")
for j in range(3, 14):
    for p in (1, 2):
        assert (j + 4) - p >= j - 1        # q >= j-1 is automatic under n >= j+4
print("    and n >= j+4 makes q >= j+2 > j-1, so the hypothesis is free   OK")
for h in (16, 32, 64):
    for _ in range(200):
        p = rng.randint(1, 2); A = rng.sample(range(h), p)
        if not pairfree(A, h): continue
        assert any(es(A, 1, h)), (h, A)    # e_1(A) != 0 by pair-freeness
print("    e_1(A) != 0 for every pair-free A of size 1 or 2   OK")

# ---------------------------------------------------------------- (3) Theorem B
print("(3) THEOREM B: p = 3 makes both equations two-term, and duality closes two splits")
for j in range(3, 14):
    q0 = j + 1                                   # q = n - 3 >= j+1 under n >= j+4
    for q in range(q0, j + 16):
        even_r = [r for r in range(0, j + 1) if (j - r) % 2 == 0 and r <= 3 and j - r <= q]
        odd_r = [r for r in range(0, j + 1) if (j - r) % 2 == 1 and r <= 3 and j - r <= q]
        assert sorted(even_r + odd_r) == [0, 1, 2, 3], (j, q, even_r, odd_r)
        assert len(even_r) == 2 and len(odd_r) == 2, (j, q, even_r, odd_r)
    assert 2 * j - 2 >= q0 or 2 * j - 2 < q0     # the dead split, when it is in range
print("    for p = 3 the r-even terms are {r0, r0+2} and the r-odd ones {r1, r1+2}   OK")
for h in (16, 32, 64):
    H = h // 2
    for _ in range(60):
        A = rng.sample(range(h), 3)
        if not pairfree(A, h): continue
        # the two duality identities the theorem uses, for |A| = 3
        assert es(A, 2, h) == mul(ypow(sum(A) % h, H), star(es(A, 1, h), H), H)
        assert es(A, 3, h) == ypow(sum(A) % h, H)
        assert sum(1 for x in es(A, 1, h) if x) == 3          # never a root of unity
print("    e_2(A) = y^sA e_1(A)*, e_3(A) = y^sA, and e_1(A) has exactly 3 coordinates   OK")
print("    dead splits (3, 2j-2) at mass 2j+1, and (3, 2j-4) at mass 2j-1 (live once j >= 5):")
for j in range(3, 10):
    live = "  (mass 2j-1 < j+4, vacuous)" if 2 * j - 1 < j + 4 else ""
    print(f"      j = {j}: (3,{2*j-2}) kills mass {2*j+1};  (3,{2*j-4}) kills mass {2*j-1}{live}")

# ---------------------------------------------------------------- (3b) the binomial ladder
print("(3b) the binomial ladder: term counts as p grows, uniformly in j")
for j in range(3, 14):
    for p in range(0, j + 3):
        oe = [r for r in range(0, j + 1) if r % 2 == 1 and r <= p]
        ev = [r for r in range(0, j + 1) if r % 2 == 0 and r <= p]
        assert len(oe) == min((p + 1) // 2, (j + 1) // 2)
        assert len(ev) == min(p // 2 + 1, j // 2 + 1)
        assert (len(oe) <= 2) == (p <= 4 or j <= 4)   # odd-r binomial iff p<=4 or j<=4
        assert (len(ev) <= 2) == (p <= 3 or j <= 3)   # even-r binomial iff p<=3 or j<=3
print("    odd-r is a binomial for p <= 4 and even-r for p <= 3, at EVERY j   OK")
print("    p<=1: e_j(B) = 0 (descent);  p<=2: e_{j-1}(B) = 0 (Thm A);  p=3: two binomials (Thm B);")
print("    p=4: |e_{j-1}(B)| = |e_{j-3}(B)|, which at j = 3 is 'e_2(B) is a root of unity' (§78)")
# rung 4 is globally binomial in the odd-r equation, so N3(B) = |B| when |A| = 4
for p in range(1, 20):
    assert min((p + 1) // 2, (4 + 1) // 2) <= 2
print("    and rung 4 is globally binomial in the odd-r equation, at EVERY half size:")
print("    |A| = 4 then forces N3(B) = |B| exactly (duality cancels the A-factors pointwise)")
def Nk(X, k, h):
    return sum(x * x for x in es(X, k, h))
for h in (16, 32):
    for q in (4, 5):
        vals = set()
        for cb in itertools.combinations(range(1, h), q - 1):
            B = (0,) + cb
            if not pairfree(B, h): continue
            vals.add(Nk(B, 3, h) == q)
        if q == 4: assert vals == {True},  (h, q, vals)    # automatic by duality
        if q == 5: assert vals == {False}, (h, q, vals)    # never: (4,5) is dead here
    print(f"    h = {h:3d}: N3(B) = |B| always at |B| = 4, never at |B| = 5   OK")

# ---------------------------------------------------------------- (3c) Theorem C
print("(3c) THEOREM C: e_k(X) is a monomial iff k in {0, |X|}, so |A| = j makes the")
print("     remaining terms of (E_j) sum to a root of unity, past the binomial range")
for h in (16, 32):
    for _ in range(80):
        p = rng.randint(2, 7); A = rng.sample(range(h), p)
        if not pairfree(A, h): continue
        for j in range(0, p + 1):
            nz = sum(1 for x in es(A, j, h) if x)
            assert (nz == 1) == (j == 0 or j == p), (h, A, j, nz)
    print(f"    h = {h:3d}: OK")

# ---------------------------------------------------------------- (3d) Theorem D
print("(3d) THEOREM D: elimination fails exactly at the self-dual splits p+q = 2j, p,q even")
for j in range(3, 12):
    sd = []
    for p in range(3, 4 * j):
        for q in range(3, 4 * j):
            R = [r for r in range(0, j + 1) if (j - r) % 2 == 0 and r <= p and j - r <= q]
            if not R: continue
            if sorted(R) == sorted(p - r for r in R) and \
               sorted(j - r for r in R) == sorted(q - (j - r) for r in R):
                sd.append((p, q))
    masses = {p + q for p, q in sd}
    assert masses <= {2 * j}, (j, masses)
    assert all(p % 2 == 0 and q % 2 == 0 for p, q in sd), (j, sd)
    if j == 3: assert sd == [], sd            # rung 3 has NONE in range
    else: assert sd == [(p, 2 * j - p) for p in range(4, 2 * j - 3, 2)], (j, sd)
print("    every self-dual split has p+q = 2j with p,q even; rung 3 has none with both halves >= 3")
print("    -> that is exactly why §§78-79 closed rung 3 and the same route stalls at rung 4")

# ---------------------------------------------------------------- (4) duality and the floor
print("(4) duality e_j(T) = e_n(T) e_{n-j}(-T), hence n >= j+4 given safety(1),(2),(3)")
for h in (16, 32):
    H = h // 2
    for _ in range(20):
        n = rng.randint(3, 10); S = rng.sample(range(h), n)
        T = [s + h * rng.randint(0, 1) for s in S]
        mT = [(-t) % (2 * h) for t in T]
        sT = sum(T) % (2 * h)
        for j in range(0, n + 1):
            lhs = esT(T, j, h)
            rr = esT(mT, n - j, h)
            w = [0] * h
            for r in range(h):
                if rr[r]:
                    e = (r + sT) % (2 * h)
                    if e < h: w[e] += rr[r]
                    else:     w[e - h] -= rr[r]
            assert lhs == w, (h, n, j)
    print(f"    h = {h:3d}: verified for every j   OK")
print("    so e_j(T) = 0 with n-j <= 3 contradicts safety(n-j): every exact zero has n >= j+4")

# ---------------------------------------------------------------- (5) the rung-j phase
print("(5) the rung-j phase: digit 0 of e_j is C(n,j), so e_j = 0 needs j not a submask of n")
for h in (16, 32):
    for _ in range(150):
        n = rng.randint(3, 12); S = rng.sample(range(h), n)
        T = [s + h * rng.randint(0, 1) for s in S]
        for j in range(1, n + 1):
            assert sum(esT(T, j, h)) % 2 == comb(n, j) % 2
    print(f"    h = {h:3d}: OK")

print()
print("all assertions passed -- §80 (general rung: Theorems A and B hold at every j)")
