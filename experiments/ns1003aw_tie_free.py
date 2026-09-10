"""NS1003 §82 — THE TIE-FREE COORDINATES: v(e_j(T)) = min_i (i + h·v_2(r_i)) EXACTLY, AND DEPTH IS THE NUMBER OF
LOW-ORDER BITS ON WHICH THE ANTIPODAL SUBSET-SUM COUNTS AGREE.

For T ⊂ ℤ/n (n = 2h) let N_j(c) = #{J ⊆ T : |J| = j, ΣJ ≡ c (mod n)} and Δ_j(c) = N_j(c) − N_j(c+h), 0 ≤ c < h.
Then e_j(T) = Σ_{c<h} Δ_j(c) ζ^c = Σ_{i<h} r_i π^i with π = ζ − 1 and INTEGERS r_i = Σ_c Δ_j(c)·binom(c, i) (the Hasse
derivatives at 1 of the antipodal-difference polynomial).  Since v(r_i π^i) = h·v_2(r_i) + i are pairwise distinct
(distinct residues mod h), the ultrametric inequality is an equality: NO TIES.  Because the Pascal matrix is
unimodular, 2^a | r ⟺ 2^a | Δ_j, so depth ⌊v/h⌋ = max{a : N_j(c) ≡ N_j(c+h) (mod 2^a) for all c}, and
  (K1)   ⟺ Δ_j ≠ 0 — the antipodal counts are not all equal;
  (K1⁺⁺) ⟺ 8 ∤ Δ_j — the antipodal counts are not all congruent modulo 8.
Checks: the exact law on every pair-free set with m ≤ 6 at n = 16 and on random sets at n = 16, 32, 64 (pair-free or
not — the law holds for every T); the depth law; the rigid family [0,h)∖{0,h/2} at the middle layer at h ≤ 64
(counts agree mod 4 and not mod 8 from h = 32; the first index with v_2(r_i) = 2 is h/2 − 6 at h = 64, giving 5h/2 − 6).
Runs in ≈ 10 s."""
import sys, os, random, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec, val, v2
from math import comb
CAP = 10 ** 6
def counts(T, n, j):
    N = [[0] * n for _ in range(j + 1)]; N[0][0] = 1
    for s in T:
        for jj in range(j, 0, -1):
            row = N[jj]; prev = N[jj - 1]
            for c in range(n):
                if prev[c]: row[(c + s) % n] += prev[c]
    return N[j]
def law(T, n, j, L):
    h = n // 2; N = counts(T, n, j); D = [N[c] - N[c + h] for c in range(h)]
    r = [sum(D[c] * comb(c, i) for c in range(h)) for i in range(h)]
    vals = [(i + h * v2(r[i])) if r[i] else CAP for i in range(h)]
    assert len(set(x for x in vals if x < CAP)) == len([x for x in vals if x < CAP])   # pairwise distinct: no ties
    a = 0
    while any(D) and all(d % 2 ** (a + 1) == 0 for d in D): a += 1
    return min(vals), (a if any(D) else CAP), D, r
rng = random.Random(3); t0 = time.time()
n = 16; h = 8; L = 8; tot = 0
for m in range(2, 7):
    for V in itertools.combinations(range(h), m):
        for bits in itertools.product((0, 1), repeat=m):
            T = sorted(v + h * b for v, b in zip(V, bits)); E = erec(T, L)
            for j in range(1, m):
                pred, a, D, r = law(T, n, j, L); v = val(E[j], L); tot += 1
                assert v == pred and (v // h == a if v < CAP else a >= CAP), ("law", T, j, v, pred, a)
print(f"n=16: all pair-free sets m ≤ 6: {tot} records, v = min_i(i + h v_2(r_i)) and depth = max{{a : 2^a | Δ}} exact  [{time.time()-t0:.0f}s]", flush=True)
for n, trials in ((16, 200), (32, 200), (64, 80)):
    h = n // 2; L = h; tot = 0; deep = 0
    for _ in range(trials):
        m = rng.randint(2, h); T = sorted(rng.sample(range(n), m))          # arbitrary T, antipodal pairs allowed
        E = erec(T, L)
        for j in range(1, m):
            pred, a, D, r = law(T, n, j, L); v = val(E[j], L); tot += 1
            assert v == pred and (v // h == a if v < CAP else a >= CAP), ("law", n, T, j, v, pred, a); deep += (v >= CAP)
    print(f"n={n}: {tot} records of arbitrary sets: exact ({deep} vanishing records, all with Δ ≡ 0)  [{time.time()-t0:.0f}s]", flush=True)
rows = []
for h in (8, 16, 32, 64):
    n = 2 * h; T = [s for s in range(h) if s not in (0, h // 2)]; j = h // 2 - 1
    pred, a, D, r = law(T, n, j, h); i0 = min(i for i in range(h) if r[i] and v2(r[i]) == a)
    rows.append((h, a, i0, a * h + i0)); print(f"rigid family h={h}, middle layer: antipodal counts agree mod 2^{a}, not mod 2^{a+1}; first index with v_2(r_i) = {a} is {i0}; v = {a*h+i0}")
assert rows[-1] == (64, 2, 26, 154) and rows[-2] == (32, 2, 0, 64)
print(f"PASS ns1003aw_tie_free  [{time.time()-t0:.0f}s]")
