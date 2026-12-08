"""Round note §385: 3-swap poles are cyclotomic phases; per-pole multiplicities and the fold dichotomy (about ten seconds).

Setting: disjoint triples A, B of mu_n with prod A = prod B = 1; the swap pole is the root beta of (V_A - V_B)/X.
Claims.
 (a) [P] Phase formula.  e_3 cancels and e_2(A) = sum_{y in A} y^{-1}, so beta = Delta*/Delta with
     Delta = sum_A y - sum_B y and Delta* = sum_A y^{-1} - sum_B y^{-1}; in characteristic 0 beta = conj(Delta)/Delta
     lies on the unit circle.  Checked exactly modulo a 61-bit prime for every swap at n = 32 and 64.
 (b) [P] Coincidence criterion.  Two swaps share a pole iff Delta'/Delta lies in the real subfield K+ of Q(zeta_n)
     (Hilbert 90: beta ranges over the norm-1 torus).
 (c) [T]+[X] Per-pole multiplicity.  Off mu_{2n}, at most 5 swaps share one pole at n = 32 and n = 64.  The "50" of
     §§382-383 counts swaps over the rotation class (key beta^n, 24 poles); as a per-pole count it is [X] (as an
     upper bound it stands).
 (d) [T] Fold dichotomy.  With sigma: zeta -> zeta^{n/2+1}, a pole's swap set is sigma-stable iff every swap at it
     lives one level down (even labels or antipodal pairs).  Exhaustive at n = 32, 64.
 (e) [T]+[X] No symmetry for the rest.  At n = 64, 448 non-descended poles carry 3 or 4 swaps, and no map
     x -> zeta^s x^u (u odd or negative) preserves their swap set: "excess = stabiliser" is [X] as a complete account.
     The residue solves Delta'/Delta in K+ \\ Q with sparse Delta (example ratios 0.5738, 0.7103, 0.2840).
"""
import itertools, collections, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from o026zzzzzy19_fibre_recursion_and_chirality import isprime


def census(n):
    p = 2 ** 61 + 1
    while not (isprime(p) and ((p - 1) & -(p - 1)) == n): p += 2
    g = next(g for g in range(2, 10 ** 6) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1)
    z = pow(g, (p - 1) // n, p); mu = [pow(z, i, p) for i in range(n)]
    T = [t for t in itertools.combinations(range(n), 3) if sum(t) % n == 0]
    E1 = [sum(mu[a] for a in t) % p for t in T]
    E2 = [(mu[t[0]] * mu[t[1]] + mu[t[0]] * mu[t[2]] + mu[t[1]] * mu[t[2]]) % p for t in T]
    Ei = [sum(mu[-a % n] for a in t) % p for t in T]
    byroot = collections.defaultdict(list)
    for i in range(len(T)):
        for k in range(i + 1, len(T)):
            if set(T[i]) & set(T[k]): continue
            de, nu = (E1[i] - E1[k]) % p, (E2[i] - E2[k]) % p
            assert nu == (Ei[i] - Ei[k]) % p                       # (a): Delta e2 = Delta*
            if de and nu: byroot[nu * pow(de, p - 2, p) % p].append((T[i], T[k]))
    h = n // 2
    act = lambda u, s, A: tuple(sorted((u * a + s) % n for a in A))
    def low(A):
        odd = [a for a in A if a % 2]; return all((a + h) % n in odd for a in odd)
    tab = collections.Counter(); sym = collections.Counter()
    for b, sw in byroot.items():
        if pow(b, 2 * n, p) == 1: continue
        S = {frozenset(x) for x in sw}
        stable = all(frozenset([act(h + 1, 0, A), act(h + 1, 0, B)]) in S for A, B in sw)
        lo = all(low(A) and low(B) for A, B in sw)
        assert stable == lo                                         # (d)
        tab[(len(sw), stable)] += 1
        if not stable and len(sw) >= 3:
            st = [(u, s) for u in range(-n + 1, n, 2) for s in range(n) if (u % n, s) != (1, 0)
                  and all(frozenset([act(u, s, A), act(u, s, B)]) in S for A, B in sw)]
            sym[len(st)] += 1
    return tab, sym


def ratios():
    n = 64; z = np.exp(2j * np.pi / n); D = lambda A, B: sum(z ** a for a in A) - sum(z ** b for b in B)
    ex = [((0, 1, 63), (8, 19, 37)), ((0, 14, 50), (4, 23, 37)), ((1, 4, 59), (8, 14, 42)), ((19, 50, 59), (23, 42, 63))]
    d0 = D(*ex[0]); r = [D(*s) / d0 for s in ex]
    assert all(abs(x.imag) < 1e-12 for x in r)                     # (b): ratios are real
    beta = lambda A, B: np.conj(D(A, B)) / D(A, B)
    assert all(abs(beta(*s) - beta(*ex[0])) < 1e-12 for s in ex)
    return [round(x.real, 4) for x in r]


if __name__ == "__main__":
    t32, s32 = census(32)
    assert t32 == {(1, False): 7080, (1, True): 238, (2, False): 360, (2, True): 52, (3, False): 64, (3, True): 24,
                   (4, False): 48, (5, True): 8}, t32
    print("n=32 (swaps/pole, descended): count", dict(t32), "symmetries at heavy non-descended:", dict(s32))
    t64, s64 = census(64)
    assert t64 == {(1, False): 166832, (1, True): 7990, (2, False): 1424, (2, True): 876, (3, False): 96, (3, True): 184,
                   (4, False): 352, (4, True): 80, (5, True): 8}, t64
    assert max(k for k, _ in t64) == 5 and s64 == {0: 448}
    print("n=64:", dict(t64), "symmetries:", dict(s64))
    print("real ratios Delta_i/Delta_0:", ratios())
    print("All asserts pass.  The prize is not proved.")
