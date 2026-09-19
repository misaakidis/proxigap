"""Frozen and free spins: how the accident rate depends on the residue degree of the prime.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 58.
Frobenius at p acts on the sheets g in (Z/n)^x by g -> p g.  If p = 1 mod 2^v exactly, it fixes the v-1 lowest spins of g (frozen: their values lie in F_p)
and rotates the top m-v spins in orbits of size f = ord(p mod n) (free: their values are conjugate over F_p, so they vanish together).
A prime above p has residue field F_{p^f}; "alpha = 0 there" costs f conditions.   PREDICTION:  accident primes per record  ~  (h/f) * p^(-f).
Test: the 99 150 records e_k(T) (|T| = 2..5, 1 <= k < t, T pair-free in mu_32 containing 1);  number of primes above p dividing each = deg gcd(alpha(X), X^16 + 1 mod p) / f.REFINED (symmetry = subfield): if S is the group of g with sigma_g(alpha) = (root of unity) * alpha, the zero set of alpha on the sheets is a union of orbits of <p, S>,
each costing p^(|<p,S>| / |S|):   predicted accident primes  =  sum over records of (h/f) * p^(-|<p,S>|/|S|).   A symmetric record lives in a smaller tower, where more spins are frozen."""
import sys, itertools, collections
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006au_spin_ladder import records, n, h
def trim(a):
    while a and a[-1] == 0: a.pop()
    return a
def pgcd(a, b, p):
    a, b = trim([x % p for x in a]), trim([x % p for x in b])
    while b:
        inv = pow(b[-1], -1, p)
        while len(a) >= len(b):
            c = a[-1] * inv % p; d = len(a) - len(b)
            for i, y in enumerate(b): a[i + d] = (a[i + d] - c * y) % p
            trim(a)
        a, b = b, a
    return a
if __name__ == "__main__":
    sets = [tuple([0] + [a + h * s for a, s in zip(A, S)]) for t in range(2, 6) for A in itertools.combinations(range(1, h), t - 1) for S in itertools.product((0, 1), repeat=t - 1)]
    recs = [E[k] for T in sets for E in [records(T)] for k in range(1, len(T))]
    print(f"{len(recs)} records in Z[zeta_32]")
    M = np.array(recs, dtype=np.int64); M2 = np.concatenate([M, -M], axis=1)                 # length-32 form: multiplication by zeta^j = roll by j
    stab = [set() for _ in recs]
    for g in range(1, n, 2):
        Sg = np.zeros_like(M2); Sg[:, [(g * c) % n for c in range(n)]] = M2
        fixed = np.zeros(len(recs), dtype=bool)
        for j in range(n): fixed |= (np.roll(M2, j, axis=1) == Sg).all(axis=1)
        for i in np.nonzero(fixed)[0]: stab[i].add(g)
    def closure(gens):
        H = {1}; todo = [1]
        while todo:
            x = todo.pop()
            for g in gens:
                y = x * g % n
                if y not in H: H.add(y); todo.append(y)
        return H
    print("stabiliser sizes of the records:", dict(sorted(collections.Counter(len(S) for S in stab).items())))
    phi = [1] + [0] * (h - 1) + [1]
    print("   p   p mod 32   f   frozen spins   free spins | accident primes found   predicted (h/f) p^-f * records   refined prediction | records with >= 1")
    for p in (97, 193, 17, 113, 31, 223, 7, 23, 3, 5):
        f = next(j for j in range(1, h + 1) if pow(p, j, n) == 1)
        v = min(((p - 1) & -(p - 1)).bit_length() - 1, 5)                               # p = 1 mod 2^v, v capped at m = 5
        tot = 0; hit = 0; cache = {}
        for S in stab:
            key = frozenset(S)
            if key not in cache: cache[key] = (h // f) * p ** (-(len(closure(list(S) + [p % n])) // len(S)))
        refined = sum(cache[frozenset(S)] for S in stab)
        for al in recs:
            d = len(pgcd(list(phi), list(al), p)) - 1
            assert d % f == 0
            tot += d // f; hit += d > 0
        print(f"{p:5d} {p % n:7d} {f:6d} {max(v - 1, 0):10d} {4 - max(v - 1, 0):14d}  | {tot:12d} {len(recs) * (h // f) / p ** f:26.1f} {refined:20.1f}       | {hit}")
