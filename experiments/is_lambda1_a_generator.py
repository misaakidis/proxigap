#!/usr/bin/env python3
r"""
is_lambda1_a_generator.py
=========================
COMPUTATION OVER CITATION.  The K-theory reading of our sporadic sector says: for a
Dedekind domain R, K_0(R) = Z (+) Cl(R), so if the class group of Z[zeta_32] is trivial
then EVERY ideal is principal, and our index-p ideal

    Lambda_1 = {c in Z^16 : sum_{r<16} c_r zeta_32^r == 0 mod p}          [zeta_32 = a
                                                                          primitive 32nd
                                                                          root of 1 mod p]

has a single generator, unique up to units.  That would EXPLAIN the measured 8/8 template
family (every nucleus is zeta^a * lambda_1, or zeta^a * (1 - zeta) * lambda_1).

Rather than cite a class number, WITNESS IT.  For each prime in the n = 32 window:

  1. Find the minimal vector lambda_1 of Lambda_1 exactly (meet-in-the-middle over
     {-1,0,1}^16; the minimum is 4 or 5 so the box is sufficient).
  2. Compute N(lambda_1) exactly in Z[x]/(x^16 + 1) by Bareiss.  Report |N|/p.
  3. Strip the ramified prime: 2 is totally ramified, (2) = (1 - zeta)^16, and
     Z[zeta]/(1 - zeta) = F_2 with the quotient map c -> sum_r c_r mod 2.  So divide by
     (1 - zeta) while the coefficient sum is even, by exact rational solve against the
     multiplication matrix (whose determinant is N(1 - zeta) = Phi_32(1) = 2).
  4. Let g be the result, with |N(g)| = |N(lambda_1)| / 2^k.  Then:
       - g lies in Lambda_1, because lambda_1(z) = (1-z)^k g(z) == 0 mod p and (1 - z) is
         a UNIT mod p (z is a primitive 32nd root of unity, so z != 1);
       - (g) has index |N(g)| in Z[zeta] = Z^16;
       - Lambda_1 has index exactly p.
     Hence IF |N(g)| = p THEN (g) subset Lambda_1 with equal index, so (g) = Lambda_1 and
     LAMBDA_1 IS PRINCIPAL WITH AN EXPLICIT GENERATOR -- proved per prime, no class-number
     citation used anywhere.
  5. Enumerate ALL minimal vectors and test whether they form exactly one FREE orbit under
     the torsion unit group.  The roots of unity in Q(zeta_32) are exactly mu_32 (order 32;
     note -1 = zeta^16 is already inside, and zeta_64 is NOT, since [Q(zeta_64):Q] = 32
     while [Q(zeta_32):Q] = 16).  So the prediction is: ONE orbit, size exactly 32.

WHAT WOULD FALSIFY THE PICTURE: any prime where |N(g)| != p after stripping 2-powers.
Such a prime has a shortest vector that is NOT a generator, and its |N|/p carries an odd
factor other than p.

BIT-GAIN ON harith: ZERO.
"""
import itertools, json, math, os
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = 16  # Z[zeta_32] = Z[x]/(x^16 + 1)


def isprime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    i = 3
    while i * i <= x:
        if x % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, t, d = set(), p - 1, 2
    while d * d <= t:
        while t % d == 0:
            fac.add(d); t //= d
        d += 1
    if t > 1: fac.add(t)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise RuntimeError


def mulmat(b):
    """Matrix of multiplication by sum b_s x^s in Z[x]/(x^D + 1), columns = images of x^k."""
    M = [[0] * D for _ in range(D)]
    for k in range(D):
        for s in range(D):
            if b[s] == 0: continue
            e = s + k
            if e < D: M[e][k] += b[s]
            else:     M[e - D][k] -= b[s]
    return M


def norm_ring(b):
    """N(sum b_s x^s) in Z[x]/(x^D + 1), exact, Bareiss."""
    A = [r[:] for r in mulmat(b)]
    prev, sg = 1, 1
    for i in range(D - 1):
        if A[i][i] == 0:
            piv = next((r for r in range(i + 1, D) if A[r][i] != 0), None)
            if piv is None: return 0
            A[i], A[piv] = A[piv], A[i]; sg = -sg
        for r in range(i + 1, D):
            for c in range(i + 1, D):
                A[r][c] = (A[r][c] * A[i][i] - A[r][i] * A[i][c]) // prev
        prev = A[i][i]
    return sg * A[D - 1][D - 1]


ONE_MINUS_Z = [1, -1] + [0] * (D - 2)          # 1 - x
M1Z = mulmat(ONE_MINUS_Z)


def divide_by_one_minus_zeta(c):
    """Exact solve M1Z y = c over Q; return y if integral else None."""
    A = [[Fraction(M1Z[r][k]) for k in range(D)] + [Fraction(c[r])] for r in range(D)]
    for i in range(D):
        piv = next((r for r in range(i, D) if A[r][i] != 0), None)
        if piv is None: return None
        A[i], A[piv] = A[piv], A[i]
        inv = A[i][i]
        A[i] = [v / inv for v in A[i]]
        for r in range(D):
            if r != i and A[r][i] != 0:
                f = A[r][i]
                A[r] = [a - f * b for a, b in zip(A[r], A[i])]
    y = [A[r][D] for r in range(D)]
    if any(v.denominator != 1 for v in y): return None
    return [int(v) for v in y]


H = np.array(list(itertools.product((-1, 0, 1), repeat=8)), dtype=np.int64)
Q = (H * H).sum(axis=1)


def minimal_vectors(p, z):
    """Exact squared minimum of Lambda_1 and ALL vectors attaining it, within {-1,0,1}^16."""
    Z = np.array([pow(z, r, p) for r in range(D)], dtype=np.int64)
    lo = (H @ Z[:8]) % p
    hi = (H @ Z[8:]) % p
    buck = {}
    for i in range(len(H)):
        buck.setdefault(int(lo[i]), []).append(i)
    best, vecs = None, []
    for j in np.argsort(Q):
        if best is not None and Q[j] > best:
            break
        tgt = int((-hi[j]) % p)
        for i in buck.get(tgt, ()):
            q = int(Q[i] + Q[j])
            if q == 0: continue
            v = list(map(int, H[i])) + list(map(int, H[j]))
            if best is None or q < best:
                best, vecs = q, [v]
            elif q == best:
                vecs.append(v)
    return best, vecs


def zeta_orbit(v):
    """Orbit of v under multiplication by zeta (x), i.e. cyclic shift with sign flip
    on wraparound, in Z[x]/(x^16 + 1).  Returns the set of 32 images under mu_32."""
    orb, cur = [], v[:]
    for _ in range(D):
        orb.append(tuple(cur))
        orb.append(tuple(-a for a in cur))
        cur = [-cur[D - 1]] + cur[:D - 1]
    return set(orb)


def factorize(x):
    x, f = abs(x), []
    d = 2
    while d * d <= x:
        while x % d == 0:
            f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f


def main():
    print(__doc__)
    n = 32
    W = [p for p in range(n * n, 4 * n * n + 1) if p % n == 1 and isprime(p)]
    NSP = {1153, 1217, 1249, 1409, 2113, 2689, 3457, 4001}
    print("=" * 112)
    print(f"{'p':>6} {'lam^2':>6} {'#min':>5} {'orbits':>6} {'|N(lam)|/p':>11} {'factors':>12} "
          f"{'k':>5} {'|N(g)|/p':>9} {'PRINCIPAL?':>11} {'Nsp':>4}")
    print("   (|N|/p, factors, k, |N(g)|/p are the SET over all orbits of minimal vectors)")
    print("=" * 112)
    rows, ok, bad = [], 0, []
    for p in W:
        z = pow(primitive_root(p), (p - 1) // n, p)
        assert len({pow(z, j, p) for j in range(n)}) == n
        lam2, vecs = minimal_vectors(p, z)
        # dedupe and split into mu_32 orbits
        S = set(map(tuple, vecs))
        orbits, seen = 0, set()
        sizes, reps = [], []
        for v in sorted(S):
            if v in seen: continue
            o = zeta_orbit(list(v))
            inside = o & S
            seen |= inside
            orbits += 1
            sizes.append(len(inside))
            reps.append(v)
        # EVERY orbit, not an arbitrary representative -- distinct orbits can have
        # distinct norms, so picking vecs[0] would be a sampling artifact.
        per = []
        for rep in reps:
            Nl = norm_ring(list(rep))
            assert abs(Nl) % p == 0, (p, Nl)
            g, k = list(rep), 0
            while sum(g) % 2 == 0:
                qq = divide_by_one_minus_zeta(g)
                if qq is None: break
                g, k = qq, k + 1
            Ng = norm_ring(g)
            per.append((abs(Nl) // p, k, abs(Ng) // p if abs(Ng) % p == 0 else None, g))
        r = sorted({x[0] for x in per})
        kset = sorted({x[1] for x in per})
        rgset = sorted({x[2] for x in per}, key=lambda t: (t is None, t))
        principal = any(x[2] == 1 for x in per)
        rg, k = rgset[0], kset[0]
        g = next(x[3] for x in per if x[2] == rgset[0])
        ok += principal
        if not principal: bad.append(p)
        rows.append(dict(p=p, lam2=lam2, nmin=len(S), orbits=orbits, sizes=sizes,
                         Nl_over_p=r, factors=[factorize(x) for x in r], k=k, kset=kset,
                         Ng_over_p=rg, rgset=rgset, principal=principal,
                         nsp=int(p in NSP), gen=g if principal else None))
        fac = ','.join('*'.join(map(str, factorize(x))) if x > 1 else '1' for x in r)
        print(f"{p:>6} {lam2:>6} {len(S):>5} {orbits:>6} {','.join(map(str,r)):>11} "
              f"{fac:>12} {','.join(map(str,kset)):>5} "
              f"{','.join(map(str,rgset)):>9} {'YES' if principal else 'NO':>11} "
              f"{int(p in NSP):>4}")

    print("=" * 112)
    print(f"\nLambda_1 = (g) WITNESSED PRINCIPAL at {ok}/{len(W)} primes."
          + (f"  NOT witnessed: {bad}" if bad else ""))

    allsz = sorted({s for r in rows for s in r["sizes"]})
    print(f"mu_32-orbit sizes observed among minimal vectors: {allsz}"
          f"   (free orbit = 32; prediction from W(Q(zeta_32)) = mu_32)")
    norb = sorted({r["orbits"] for r in rows})
    print(f"number of mu_32-orbits of minimal vectors per prime: {norb}")
    for r in rows:
        if r["orbits"] != 1 or r["sizes"] != [32]:
            print(f"  DEVIATION p={r['p']}: {r['orbits']} orbit(s), sizes {r['sizes']}, "
                  f"lam^2={r['lam2']}")

    print("\n|N(lambda_1)|/p is a power of 2 for EVERY minimal orbit except at:")
    for r in rows:
        odd = sorted({f for fl in r["factors"] for f in fl if f != 2})
        if odd:
            print(f"  p={r['p']}: |N|/p in {r['Nl_over_p']}, odd factors {odd}"
                  f"   lam^2={r['lam2']}  N_sp={r['nsp']}  principal={r['principal']}")

    print("\nk (power of the ramified prime dividing lambda_1) vs the template form:")
    for kk in sorted({k for r in rows for k in r["kset"]}):
        ps = [r["p"] for r in rows if kk in r["kset"]]
        hot = [r["p"] for r in rows if kk in r["kset"] and r["nsp"]]
        print(f"  k = {kk}: {len(ps):>2} primes {ps}   of which N_sp=1: {hot}")

    with open(os.path.join(HERE, "is_lambda1_a_generator.json"), "w") as f:
        json.dump(rows, f, indent=1)
    print("\nwrote is_lambda1_a_generator.json")


if __name__ == "__main__":
    main()
