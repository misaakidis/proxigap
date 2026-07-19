"""Target E: count the rotation ORBITS, not the excess.

targetE_excess.md Sec 3: mu_s acts on the collision set by (A,B) -> (lam A, lam B),
so collisions come in orbits and

    excess = sum over orbits |O| * w(O),    w(O) = ord(A) * ord(B).

For generic (all-distinct) multisets w = 36 and |O| = s, so excess ~ 36 s * #orbits.
#orbits is the structurally meaningful quantity; the excess is it times a
kinematic factor.

BIRTHDAY PREDICTION.  s^6 ordered 6-tuples, 2 conditions mod p, gives
excess ~ s^6/p^2 (= N_3, confirmed), hence

    #orbits ~ s^5 / (36 p^2),     which at p ~ s^2 is  ~ s/36.

So #orbits = Theta(s) is what "no structure" looks like.  Structured collision
families would show up as #orbits ABOVE that baseline.

This script:
  1. counts orbits exactly (canonical form under rotation);
  2. compares to the birthday baseline s^5/(36 p^2);
  3. reports the distribution of orbit SIZES (a short orbit means the pair is
     fixed by a nontrivial rotation -- i.e. genuinely structured) and weights;
  4. dumps discrete logs of orbit representatives for inspection.
"""

from collections import defaultdict

from sympy import isprime


def find_gen(p):
    x, fac, q = p - 1, [], 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // pr, p) != 1 for pr in fac):
            return g
    raise ValueError


def setup(p, s):
    g = find_gen(p)
    zeta = pow(g, (p - 1) // s, p)
    mu = [pow(zeta, i, p) for i in range(s)]
    dlog = {mu[i]: i for i in range(s)}
    return mu, dlog


def orbits(p, s):
    """Return list of (canonical_pair, orbit_size, weight, logsA, logsB)."""
    mu, dlog = setup(p, s)
    groups = defaultdict(list)
    for i in range(s):
        for j in range(i, s):
            for k in range(j, s):
                a, b, c = mu[i], mu[j], mu[k]
                key = ((a + b + c) % p, (a * b + a * c + b * c) % p)
                groups[key].append((a, b, c))

    def ordr(S):
        n = len(set(S))
        return 6 if n == 3 else (3 if n == 2 else 1)

    seen = {}
    for key, sets in groups.items():
        if len(sets) < 2:
            continue
        for A in sets:
            for B in sets:
                if A == B:
                    continue
                # canonical form under rotation by mu_s
                best, stab = None, 0
                for lam in mu:
                    rA = tuple(sorted(x * lam % p for x in A))
                    rB = tuple(sorted(x * lam % p for x in B))
                    cand = (rA, rB)
                    if best is None or cand < best:
                        best = cand
                    if cand == (tuple(sorted(A)), tuple(sorted(B))):
                        stab += 1
                if best not in seen:
                    seen[best] = (s // stab, ordr(A) * ordr(B),
                                  tuple(sorted(dlog[x] for x in best[0])),
                                  tuple(sorted(dlog[x] for x in best[1])))
    return [(k,) + v for k, v in seen.items()]


def primes_window(s, lo, hi):
    out, p = [], int(lo * s * s)
    top = int(hi * s * s)
    while p <= top:
        if p % s == 1 and isprime(p):
            out.append(p)
        p += 1
    return out


if __name__ == "__main__":
    print("orbit counts vs the birthday baseline s^5/(36 p^2)")
    print(f"{'s':>5}{'p':>7}{'#orb':>6}{'baseline':>10}{'ratio':>8}"
          f"{'orbit sizes':>16}{'weights':>14}")
    for s in [32, 64, 128, 96, 68, 66, 56]:
        ps = primes_window(s, 0.9, 1.3)[:3]
        for p in ps:
            obs = orbits(p, s)
            if not obs:
                print(f"{s:>5}{p:>7}{0:>6}{s**5/(36*p*p):>10.2f}{'-':>8}")
                continue
            base = s ** 5 / (36 * p * p)
            szs = defaultdict(int)
            wts = defaultdict(int)
            for _, sz, w, _, _ in obs:
                szs[sz] += 1
                wts[w] += 1
            print(f"{s:>5}{p:>7}{len(obs):>6}{base:>10.2f}{len(obs)/base:>8.2f}"
                  f"{str(dict(sorted(szs.items()))):>16}{str(dict(sorted(wts.items()))):>14}")

    print("\n--- orbit representatives (discrete logs) ---")
    for s, mult in [(64, 1.0), (96, 1.0)]:
        ps = primes_window(s, 0.9, 1.3)[:1]
        for p in ps:
            obs = orbits(p, s)
            print(f"  s={s} p={p}: {len(obs)} orbits")
            for _, sz, w, la, lb in sorted(obs)[:8]:
                print(f"    size={sz:>4} w={w:>3}  A_logs={la}  B_logs={lb}")
