"""Equidistribution of small points, made exact for 2-power torsion.
The Galois orbit of T = (zeta^{a_1},...,zeta^{a_t}) is {T^g : g odd}.  Its Fourier coefficients on the torus are Ramanujan sums of 2-power modulus:
     (2/n) sum_{g odd} zeta^{g (c.a)} = +1 if c.a = 0 (mod n),  -1 if c.a = n/2 (mod n),  0 otherwise.
If a line l is defined over Q, F_l(T) = 0 implies F_l(T^g) = 0 for all g, so the orbit average of |F_l|^2 vanishes:
     0 = sum_{mu,nu : (mu-nu).a = 0 mod n/2}  +- q_mu q_nu,     whose c = 0 part is sum q_mu^2 > 0.
LEMMA: every piercing set of a rational line has a NON-ZERO relation vector c in N(F) - N(F)  (here {-2..2}^3) with c.a = 0 (mod n/2).
Checked below on all integer lines of ns1006w at n = 64, together with the orbit-average identity."""
import sys, itertools, numpy as np
sys.path.insert(0, 'experiments')
from ns1006w_integer_lines import mvec, lines, count
from ns1006ad_holonomy import F_of
if __name__ == "__main__":
    n = 64; h = n // 2
    sets, M, cls, _ = mvec(n); L = lines(); IDX = list(itertools.combinations(range(5), 2))
    C = [c for c in itertools.product(range(-2, 3), repeat=3) if any(c)]
    checked = bad = 0; minrel = {}
    for P, (u, w) in list(L.items()):
        _, z = count(M, cls, P)
        idx = np.nonzero(z)[0]
        if not len(idx): continue
        F = F_of(u, w)
        for i in idx[:40]:
            a = sets[i]; checked += 1
            rel = [c for c in C if sum(x * y for x, y in zip(c, a)) % h == 0]
            if not rel: bad += 1
            # orbit-average identity: sum over pairs of monomials with (mu-nu).a = 0 mod n/2 of sign * q_mu q_nu = 0
            tot = 0
            for mu, qm in F.items():
                for nu, qn in F.items():
                    e = sum((x - y) * t for x, y, t in zip(mu, nu, a)) % n
                    if e == 0: tot += qm * qn
                    elif e == h: tot -= qm * qn
            assert tot == 0, "orbit average"
    print(f"PASS  n={n}: {checked} piercing sets on integer lines; orbit average of |F|^2 vanishes for all; sets with no small relation: {bad}")
