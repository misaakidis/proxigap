"""o026ye: Conjecture P' (pair-free non-vanishing) and the closing structure of Conjecture A (notes/CONDITIONAL_THEOREM_20261022.md 9.44).

P': no pair-free subset T of mu_(2^n) (one element per antipodal class) is a zero of any two-column window D_{j,j'} = e_j e_{j'} - e_{j-1} e_{j'+1},
1 <= j <= j' <= t-1.  With P' the pair-free core of every zero has a nonzero window element, so the pair polynomial of 9.43 is a nonzero polynomial
in the elementary symmetric functions of the pair squares, and the sporadic zeros of A are its isolated torsion points one level down.

Claims (exact arithmetic in Z[zeta_N]).
  1. [T] N = 16: all 6544 pair-free sets of sizes 2..8 (the whole range), every window: 0 exact zeros among 81648 (set, window) incidences.
     N = 32: all pair-free sets of sizes 2..4, every window: 0 exact zeros among 188640 incidences (t = 5..7: 0 zeros numerically, 1.4e6 and
     more incidences, harness lemmaP.py; t = 8..16 census in notes/o026_scripts).
  2. [T] The 2-adic depth v_pi(D(T)) is finite throughout, with maximum 15 at N = 16 and 16 at N = 32 for t <= 4 (26 at t = 5): the window
     elements of pair-free sets are deep but never zero, the record-depth phenomenon of the fold/unfold note (its HR levels), and P' is the
     statement (K1)_FI of that lane, fold-injective sets have no accident, at the infinite place.
  3. [P] The Lucas shadow: D(T) mod pi depends only on (t, j, j'): D = C(t,j) C(t,j') - C(t,j-1) C(t,j'+1) mod 2, so depth 0 occurs iff that
     number is odd (checked against the data at N = 16: the windows with depth 0 are exactly those with the odd binomial expression).

Runtime: about 15 s.
"""
import itertools, math, sys, time
from collections import Counter

def make(N):
    d = N // 2
    def zadd(x, y): return [a + b for a, b in zip(x, y)]
    def zneg(x): return [-a for a in x]
    def zmul(x, y):
        out = [0] * d
        for i, xi in enumerate(x):
            if xi:
                for j, yj in enumerate(y):
                    if yj:
                        k = i + j
                        if k < d: out[k] += xi * yj
                        else: out[k - d] -= xi * yj
        return out
    def zeta_pow(e):
        v = [0] * d; e %= N
        if e < d: v[e] = 1
        else: v[e - d] = -1
        return v
    ONE = [1] + [0] * (d - 1)
    def div_pi(a):
        b = [0] * d; b[0] = (a[0] - sum(a[1:])) // 2
        for j in range(1, d): b[j] = b[j - 1] + a[j]
        return b
    def vpi(x, cap=200):
        if not any(x): return math.inf
        v = 0
        while sum(x) % 2 == 0 and v < cap:
            x = div_pi(x); v += 1
            if not any(x): return math.inf
        return v
    def esf(T):
        E = [ONE]
        for e in T:
            x = zeta_pow(e)
            new = [[0] * d for _ in range(len(E) + 1)]
            for k, ek in enumerate(E):
                new[k] = zadd(new[k], ek)
                new[k + 1] = zadd(new[k + 1], zmul(ek, x))
            E = new
        return E
    return d, zadd, zneg, zmul, esf, vpi

t0 = time.time()
results = {}
for N, tmax in ((16, 8), (32, 4)):
    d, zadd, zneg, zmul, esf, vpi = make(N)
    for t in range(2, tmax + 1):
        hist = Counter(); zeros = 0; sets = 0; depth0_windows = set(); nonzero_windows = set()
        for cls in itertools.combinations(range(d), t):
            for signs in itertools.product((0, 1), repeat=t):
                T = [c + d * s for c, s in zip(cls, signs)]
                E = esf(T); sets += 1
                for j in range(1, t):
                    for jp in range(j, t):
                        D = zadd(zmul(E[j], E[jp]), zneg(zmul(E[j - 1], E[jp + 1])))
                        v = vpi(D)
                        if v == math.inf: zeros += 1
                        hist[v] += 1
                        (depth0_windows if v == 0 else nonzero_windows).add((j, jp))
        results[(N, t)] = (sets, sum(hist.values()), zeros, max(k for k in hist if k != math.inf))
        # Lucas shadow: depth 0 iff the binomial expression is odd, for every window
        for (j, jp) in set(depth0_windows) | set(nonzero_windows):
            lucas_odd = (math.comb(t, j) * math.comb(t, jp) - math.comb(t, j - 1) * math.comb(t, jp + 1)) % 2 == 1
            assert lucas_odd == ((j, jp) in depth0_windows), (N, t, j, jp)
            if lucas_odd:
                assert (j, jp) not in nonzero_windows                       # depth exactly 0 for every T
        print("N = %d, t = %d: pair-free sets %d, incidences %d, exact zeros %d, max depth %d   [%.0f s]"
              % (N, t, sets, sum(hist.values()), zeros, results[(N, t)][3], time.time() - t0)); sys.stdout.flush()
assert all(z == 0 for (_, _, z, _) in results.values())
assert sum(s for (N, t), (s, _, _, _) in results.items() if N == 16) == 6544
assert sum(i for (N, t), (_, i, _, _) in results.items() if N == 16) == 81648
assert max(m for (N, t), (_, _, _, m) in results.items() if N == 16) == 15
print("claims 1-3: no pair-free zero at N = 16 (all t) or N = 32 (t <= 4); depths finite; Lucas shadow decides depth 0 window by window")
print("o026ye: all claims hold")
