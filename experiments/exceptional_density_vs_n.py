#!/usr/bin/env python3
r"""
exceptional_density_vs_n.py
===========================
DOES THE EXCEPTIONAL SET THIN WITH n?  C1.RESIDUE (OPEN) asserts "quenched Lambda_max
tracks annealed over a Dirichlet class, with NO GLASS PHASE BEYOND A SPARSE EXCEPTIONAL
SET".  The no-glass half is confirmed (RESIDUAL.ENTROPY.TRANSFERS.EXACTLY..., ratio
bounded by 1.68 over 38 primes).  THE SPARSENESS HALF IS UNTESTED and looks wrong: the
exceptional set is 11 of 23 primes (48%) at n = 32.

PREDICTION UNDER TEST.  Define a prime to be EXCEPTIONAL when some minimal vector of
Lambda_1 is divisible by the ramified prime (1 - zeta), i.e. has even coefficient sum.
At n = 32 this coincides with the banked lambda_1^2 = 4 rule and selects 11 of 23 primes.
Heuristically the minimal vectors come in mu_n-orbits of size n, all-in-or-all-out, and
each candidate orbit lies in Lambda_1 with probability about 1/p, so across the standard
window p in [n^2, 4n^2] the number of minimal orbits per prime should GROW with n.  If it
does, the exceptional set gets DENSER, NOT SPARSER, and C1.RESIDUE's sparseness clause is
REFUTED rather than merely unsupported.

METHOD.  Exact enumeration by INCREASING SQUARED NORM, over all integer vectors, not
over a fixed {-1,0,1} box -- which matters, because at n = 16 the minima are 5 to 8 with
entries reaching +-2, so a 0/+-1 box would silently miss them.  For each t = 1, 2, 3, ...
we enumerate every partition of t into squares of positive integers, place each value
group, and sign it; the first t with a nonzero solution IS the squared minimum, with no
box assumption at all.

THE RAMIFICATION TEST IS ON THE COEFFICIENT SUM, NOT THE NORM.  Two is totally ramified,
(2) = (1 - zeta)^{n/2}, and Z[zeta]/(1 - zeta) = F_2 by c -> sum_r c_r mod 2.  So
(1 - zeta) | c  <=>  sum_r c_r is even, ALWAYS.  At n = 32 that happened to coincide with
"squared norm even", because there every minimal vector has entries in {-1,0,1} and then
||c||^2 = |support| = sum_r c_r mod 2.  That coincidence FAILS as soon as an entry is
+-2, so this script tests the coefficient sum directly.

Windows (the standard choice p in [n^2, 4n^2], p = 1 mod n):
    n = 16  dim  8   p in [256, 1024]
    n = 32  dim 16   p in [1024, 4096]      -- must reproduce the banked 11/23
    n = 64  dim 32   p in [4096, 16384]     -- the new measurement

BIT-GAIN ON harith: ZERO.
"""
import itertools, json, math, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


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


def mulmat(b, D):
    M = [[0] * D for _ in range(D)]
    for k in range(D):
        for s in range(D):
            if b[s] == 0: continue
            e = s + k
            if e < D: M[e][k] += b[s]
            else:     M[e - D][k] -= b[s]
    return M


def norm_ring(b, D):
    A = [r[:] for r in mulmat(b, D)]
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


def divide_by_one_minus_zeta(c, D, M1Z):
    from fractions import Fraction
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


def square_partitions(t):
    """All multisets of positive integers whose squares sum to t, as lists sorted
    descending.  e.g. t=6 -> [[2,1,1],[1,1,1,1,1,1]]."""
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(cur[:]); return
        v = min(mx, int(math.isqrt(rem)))
        while v >= 1:
            rec(rem - v * v, v, cur + [v])
            v -= 1
    rec(t, int(math.isqrt(t)), [])
    return out


def _placements(D, groups):
    """groups = [(value, multiplicity), ...] with distinct values.  Yield (positions,
    values) as python lists, each position used once."""
    def rec(remaining, gi, pos, val):
        if gi == len(groups):
            yield pos, val; return
        v, mult = groups[gi]
        for comb in itertools.combinations(remaining, mult):
            rest = [x for x in remaining if x not in comb]
            yield from rec(rest, gi + 1, pos + list(comb), val + [v] * mult)
    yield from rec(list(range(D)), 0, [], [])


def minimal_by_norm(p, z, D, tmax=8):
    """All shortest nonzero vectors of Lambda_1, by increasing squared norm.  Exact, no
    box assumption.  Returns (squared_min, list_of_vectors)."""
    Z = np.array([pow(z, r, p) for r in range(D)], dtype=np.int64)
    for t in range(1, tmax + 1):
        found = []
        for pat in square_partitions(t):
            s_ = len(pat)
            if s_ > D: continue
            groups = [(v, len(list(g))) for v, g in itertools.groupby(pat)]
            if len(groups) == 1 and groups[0][0] == 1:
                # fast vectorised path: all entries +-1 on a support of size s_
                combs = np.array(list(itertools.combinations(range(D), s_)), dtype=np.int64)
                vals = Z[combs]
                sg = np.array(list(itertools.product((1, -1), repeat=s_ - 1)), dtype=np.int64)
                sg = np.hstack([np.ones((len(sg), 1), dtype=np.int64), sg])
                CH = max(1, 3_000_000 // max(1, len(sg)))
                for a in range(0, len(combs), CH):
                    tot = (vals[a:a + CH] @ sg.T) % p
                    ii, jj = np.nonzero(tot == 0)
                    for i, j in zip(ii, jj):
                        v = [0] * D
                        for u in range(s_):
                            v[int(combs[a + i][u])] = int(sg[j][u])
                        found.append(v)
            else:
                sg = np.array(list(itertools.product((1, -1), repeat=s_ - 1)), dtype=np.int64)
                sg = np.hstack([np.ones((len(sg), 1), dtype=np.int64), sg])
                P, V = [], []
                for pos, val in _placements(D, groups):
                    P.append(pos); V.append(val)
                if not P: continue
                P = np.array(P, dtype=np.int64); V = np.array(V, dtype=np.int64)
                base = Z[P] * V                                   # (K, s_)
                CH = max(1, 3_000_000 // max(1, len(sg)))
                for a in range(0, len(P), CH):
                    tot = (base[a:a + CH] @ sg.T) % p
                    ii, jj = np.nonzero(tot == 0)
                    for i, j in zip(ii, jj):
                        v = [0] * D
                        for u in range(s_):
                            v[int(P[a + i][u])] = int(V[a + i][u]) * int(sg[j][u])
                        found.append(v)
        if found:
            return t, found + [[-x for x in v] for v in found]
    return None, []


def zeta_orbit(v, D):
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


def run(n, plo, phi, do_norms=True):
    D = n // 2
    M1Z = mulmat([1, -1] + [0] * (D - 2), D)
    W = [p for p in range(plo, phi + 1) if p % n == 1 and isprime(p)]
    print("=" * 118)
    print(f"n = {n}   dim = {D}   window p = 1 mod {n} in [{plo}, {phi}]   -> {len(W)} primes")
    print("=" * 118)
    hdr = (f"{'p':>7} {'lam^2':>6} {'#min':>6} {'orbits':>7} {'even?':>6} "
           f"{'|N|/p':>14} {'k':>6} {'principal':>10} {'secs':>6}")
    print(hdr)
    rows = []
    for p in W:
        t0 = time.time()
        z = pow(primitive_root(p), (p - 1) // n, p)
        assert len({pow(z, j, p) for j in range(n)}) == n
        s, vecs = minimal_by_norm(p, z, D)
        assert s is not None, ("minimum exceeds tmax", n, p)
        S = set(map(tuple, vecs))
        seen, reps, sizes = set(), [], []
        for v in sorted(S):
            if v in seen: continue
            inside = zeta_orbit(list(v), D) & S
            seen |= inside
            reps.append(v); sizes.append(len(inside))
        # THE ramification test: (1 - zeta) | c  <=>  sum_r c_r even.
        pars = {sum(v) % 2 for v in S}
        even = (0 in pars)
        maxabs = max(abs(x) for v in S for x in v)
        Ns, ks, rgs = [], [], []
        if do_norms:
            for rep in reps:
                Nl = norm_ring(list(rep), D)
                assert Nl % p == 0, (p, Nl)
                Ns.append(abs(Nl) // p)
                g, k = list(rep), 0
                while sum(g) % 2 == 0:
                    q = divide_by_one_minus_zeta(g, D, M1Z)
                    if q is None: break
                    g, k = q, k + 1
                ks.append(k)
                Ng = norm_ring(g, D)
                rgs.append(abs(Ng) // p if abs(Ng) % p == 0 else None)
        principal = any(r == 1 for r in rgs) if do_norms else None
        dt = time.time() - t0
        rows.append(dict(n=n, p=p, lam2=s, nmin=len(S), orbits=len(reps), sizes=sizes,
                         even=even, maxabs=maxabs, pars=sorted(pars), Ns=sorted(set(Ns)), ks=sorted(set(ks)),
                         rgs=sorted({r for r in rgs}, key=lambda t: (t is None, t)),
                         principal=principal, secs=round(dt, 1)))
        print(f"{p:>7} {s:>6} {len(S):>6} {len(reps):>7} {'YES' if even else 'no':>6} "
              f"{','.join(map(str, sorted(set(Ns)))) if do_norms else '-':>14} "
              f"{','.join(map(str, sorted(set(ks)))) if do_norms else '-':>6} "
              f"{str(principal):>10} {dt:>6.1f}")
        sys.stdout.flush()

    exc = [r for r in rows if r["even"]]
    print(f"\n  EXCEPTIONAL ((1-zeta) | some minimal vector, i.e. sum_r c_r even): "
          f"{len(exc)}/{len(rows)} "
          f"= {100*len(exc)/len(rows):.1f}%   {[r['p'] for r in exc]}")
    print(f"  squared minima observed: {sorted({r['lam2'] for r in rows})}")
    print(f"  max |entry| in a minimal vector: {max(r['maxabs'] for r in rows)}"
          f"   (a 0/+-1 box would be VALID only if this is 1)")
    print(f"  orbit sizes observed:    {sorted({x for r in rows for x in r['sizes']})}  "
          f"(free orbit = {n})")
    print(f"  orbit counts observed:   {sorted({r['orbits'] for r in rows})}")
    if do_norms:
        bad = [r["p"] for r in rows if not r["principal"]]
        print(f"  principality witnessed:  {len(rows)-len(bad)}/{len(rows)}"
              + (f"   NOT witnessed: {bad}" if bad else ""))
        odd = [(r["p"], r["Ns"]) for r in rows
               if any(f != 2 for N in r["Ns"] for f in factorize(N))]
        print(f"  |N|/p with an odd factor: {odd if odd else 'none'}")
    mean_orb = sum(r["orbits"] for r in rows) / len(rows)
    print(f"  mean number of minimal orbits per prime: {mean_orb:.2f}"
          f"   (heuristic C(n/2,4)*2^4/(n*p_mid) = "
          f"{math.comb(n//2,4)*16/(n*((plo+phi)/2)):.2f})")
    return rows


def main():
    print(__doc__)
    which = sys.argv[1:] or ["16", "32", "64"]
    out = {}
    for tag in which:
        n = int(tag)
        out[n] = run(n, n * n, 4 * n * n)
        with open(os.path.join(HERE, "exceptional_density_vs_n.json"), "w") as f:
            json.dump(out, f, indent=1, default=str)
    print("\n" + "=" * 118)
    print("DENSITY OF THE EXCEPTIONAL SET vs n")
    print(f"{'n':>5} {'primes':>7} {'exceptional':>12} {'density':>9} {'mean orbits':>12}")
    for n, rows in out.items():
        e = sum(1 for r in rows if r["even"])
        print(f"{n:>5} {len(rows):>7} {e:>12} {100*e/len(rows):>8.1f}% "
              f"{sum(r['orbits'] for r in rows)/len(rows):>12.2f}")
    print("\nVERDICT on C1.RESIDUE's 'sparse exceptional set': "
          "sparse means the density -> 0 with n.")
    print("wrote exceptional_density_vs_n.json")


if __name__ == "__main__":
    main()
