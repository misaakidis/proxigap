"""Decisive test of the FOLD-TOWER DESCENT for 2-power domains.

For s = 2^v and the fold a -> a^2 (2-to-1 onto mu_{s/2}), decompose an m-subset M
of mu_s by its profile pi over mu_{s/2}: pi_j = |M cap {r_j, -r_j}| in {0,1,2},
where r_j = zeta^j and b_j = r_j^2 = zeta^{2j} enumerates mu_{s/2}. Then

    Sigma a^2 = sum_j pi_j b_j                      (a w=1 sum on mu_{s/2}),
    Sigma a   = sum_{j: pi_j=1} eps_j r_j           (a signed w=1 sum),
    |M|       = sum_j pi_j = m.

So E_2 factors: M <-> (pi, signs), and fixing E_2=(z1,z2) splits into
  (profile pi with sum pi_j b_j = z2)  x  (signs eps hitting sum eps_j r_j = z1).
Descent BOUND:  Lambda_max(E_2, mu_s) <= Lambda_prof * Lambda_sign, with
  Lambda_prof = max_{z2} #{profiles pi (weight m): sum pi_j b_j = z2}  (E_1-w/mult, mu_{s/2}),
  Lambda_sign = max_{T, z1} #{eps in {+-1}^T: sum_{j in T} eps_j r_j = z1}.

If Lambda_prof, Lambda_sign are BOTH poly, the induction (w -> w-1 down the fold
tower, base w=1) closes w=2 WITHOUT multivariate Vinogradov.
"""
import itertools
from math import comb
from collections import defaultdict


def powmod(b, e, m):
    r = 1; b %= m
    while e > 0:
        if e & 1: r = r * b % m
        b = b * b % m; e >>= 1
    return r


def find_gen(p):
    n = p - 1; f = []; x = n; q = 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0: x //= q
        q += 1
    if x > 1: f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f): return g
    return 2


def run(p, s, mlist):
    assert (p - 1) % s == 0 and (s & (s - 1)) == 0
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    half = s // 2
    r = [powmod(zeta, j, p) for j in range(half)]
    b = [powmod(zeta, 2 * j % s, p) for j in range(half)]
    roots = [powmod(zeta, i, p) for i in range(s)]
    print(f"=== mu_{s} in F_{p} (v={s.bit_length()-1}) ===")
    # Lambda_sign (independent of m): max over supports T, values z1
    Lsign = 0; Lsign_T = None
    for T in range(1, 1 << half):
        idxs = [j for j in range(half) if (T >> j) & 1]
        fib = defaultdict(int)
        for signs in range(1 << len(idxs)):
            z1 = 0
            for t, j in enumerate(idxs):
                z1 += r[j] if (signs >> t) & 1 else -r[j]
            fib[z1 % p] += 1
        mx = max(fib.values())
        if mx > Lsign: Lsign = mx; Lsign_T = idxs
    print(f"  Lambda_sign = {Lsign}   (worst support |T|={len(Lsign_T)}, annealed ~ 2^|T|/p)")
    for m in mlist:
        if comb(s, m) > 3_000_000:
            print(f"  m={m}: C={comb(s,m)} skip"); continue
        fib2 = defaultdict(int)
        for M in itertools.combinations(range(s), m):
            z1 = sum(roots[i] for i in M) % p
            z2 = sum(roots[i] * roots[i] for i in M) % p
            fib2[(z1, z2)] += 1
        Lmax = max(fib2.values()); argmax = max(fib2, key=lambda k: fib2[k])
        fibp = defaultdict(int)
        for pi in itertools.product(range(3), repeat=half):
            if sum(pi) != m: continue
            z2 = sum(pi[j] * b[j] for j in range(half)) % p
            fibp[z2] += 1
        Lprof = max(fibp.values()) if fibp else 0
        A = comb(s, m) / p ** 2
        bound = Lprof * Lsign
        print(f"  m={m:2d}  C={comb(s,m):>6}  A={A:7.3f}  "
              f"Lambda_max={Lmax:>4} (argmax {'0' if argmax==(0,0) else argmax})  "
              f"| Lprof={Lprof:>4}  Lsign={Lsign:>3}  Lprof*Lsign={bound:>6}  "
              f"holds:{Lmax <= bound}")
    print(flush=True)


if __name__ == "__main__":
    run(17, 8, [3, 4])
    run(17, 16, [4, 6, 8])
    run(97, 16, [4, 6])     # different p, same tower depth
    print()
    print("Descent works if Lprof, Lsign both poly and Lambda_max <= Lprof*Lsign.")
    print("Then w=2 = two w=1 problems (annealed) -- FRI-native, no multivar Vinogradov.")
