r"""The fold-closed invariant: the half-octave law.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 106.
Absolute depth w = v / v(2)  (w(2) = 1, w(1+i) = 1/2: the DIAGONAL).  Graeffe: e_j(T^2) = +-(e_j(T)^2 + 2 C_j), hence EXACTLY, for every multiset T,
      min(w(e_j(T^2)), 1) = 2 min(w(e_j(T)), 1/2):        the fold doubles every depth below the diagonal and saturates at 1.
Layer cake:   D_{<=1}(T) := sum_j min(w(e_j(T)), 1) = sum_{k>=0} 2^-k H(T^(k)),    H(M) := sum_j [min(w_j(M), 1) - min(w_j(M), 1/2)]   (depth of M inside the half-octave [1/2, 1]),   T^(k) = k-fold folded multiset.
Energy:       Omega(T)/h = sum_{a<b} w(x_a + x_b) = sum_{k>=0} 2^-k * (1/2) q(T^(k)),    q(M) := number of quarter-turn pairs of M (pairs with w(x+y) = 1/2), with multiplicity.
So the first-digit part of (TD) follows TERM BY TERM from the single-scale statement
      (HO)   H(M) <= (1/2) q(M)        for every multiset M = T^(k), T pair-free:     'depth in the half-octave above the diagonal is paid for by quarter-turn pairs'.
  O1  the saturation identity (exact)          O2  the two geometric series (exact)          O3  (HO): violations, equality cases, on all pair-free sets of mu_16 and random ones in mu_32, mu_64"""
import sys, itertools, random, collections
from fractions import Fraction
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val, INF
from ns1006ar_parity_grading import mul, mono, lifts
def recs(n, T):
    h = n // 2; E = [[1] + [0] * (h - 1)] + [[0] * h for _ in T]
    for i, e in enumerate(T):
        x = mono(h, e)
        for j in range(i + 1, 0, -1): E[j] = [a + b for a, b in zip(E[j], mul(h, E[j - 1], x))]
    return E
def depths(n, T):
    """absolute depths w_j, 0 < j < |T|, of the multiset T of exponents mod n (n >= 4); INF for a vanishing record"""
    h = n // 2; E = recs(n, T); out = []
    for j in range(1, len(T)):
        v = val(n, E[j]); out.append(None if v >= INF else Fraction(v, h))
    return out
def cap(w, s): return s if w is None else min(w, s)
def H(n, T): return sum(cap(w, Fraction(1)) - cap(w, Fraction(1, 2)) for w in depths(n, T))
def q(n, T): return sum(1 for a, b in itertools.combinations(T, 2) if (a - b) % (n // 2) == n // 4)
def fold(n, T): return n // 2, [e % (n // 2) for e in T]                     # exponents of the squares, as a multiset mod n/2
if __name__ == "__main__":
    rng = random.Random(17); o1 = o2 = True; viol = collections.Counter(); eq = 0; cnt = 0; worst = None
    def run(n, T):
        global o1, o2, eq, cnt, worst
        w0 = depths(n, T); n1, T1 = fold(n, T)
        if n1 >= 4:
            w1 = depths(n1, T1); o1 &= all(cap(b, Fraction(1)) == 2 * cap(a, Fraction(1, 2)) for a, b in zip(w0, w1))
        # geometric series
        lhs = sum(cap(w, Fraction(1)) for w in w0); rhs = Fraction(0); om = Fraction(0); nn, TT, k = n, list(T), 0
        while nn >= 8:
            hk = H(nn, TT); qk = q(nn, TT); rhs += Fraction(hk, 2 ** k); om += Fraction(qk, 2 ** (k + 1)); cnt += 1
            if hk > Fraction(qk, 2):
                viol[(n, k)] += 1
                if worst is None: worst = (n, k, sorted(T), sorted(TT), hk, qk)
            eq += hk == Fraction(qk, 2) and qk > 0
            nn, TT = fold(nn, TT); k += 1
        # remaining levels (n = 4: mu_4) contribute the tail exactly
        tail_l = sum(cap(w, Fraction(1)) for w in depths(nn, TT)) if nn >= 4 else 0
        o2 &= lhs == rhs + Fraction(tail_l, 2 ** k)
    for k in range(2, 9):
        for A in itertools.combinations(range(8), k):
            for T in lifts(16, list(A)): run(16, T)
    print(f"mu_16: all pair-free sets done; O1 {o1}, O2 {o2}; (HO) checks {cnt}, violations {dict(viol)}, equalities with q > 0: {eq}")
    for n, reps in ((32, 1500), (64, 500)):
        c0 = cnt
        for _ in range(reps):
            T = sorted(a + (n // 2) * rng.randrange(2) for a in rng.sample(range(n // 2), rng.randrange(2, min(n // 2, 12) + 1))); run(n, T)
        print(f"mu_{n}: {reps} random pair-free sets; O1 {o1}, O2 {o2}; (HO) checks so far {cnt}, violations {dict(viol)}")
    if worst: print("first violation:", worst)
