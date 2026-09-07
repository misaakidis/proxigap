#!/usr/bin/env python3
"""NS1003 §45 — applying the field descent to the min(p,q) >= 4 two-term cases.

Schmidt's field descent (JAMS 1999) consumes a cyclotomic integer of PRESCRIBED RATIONAL
ABSOLUTE VALUE: alpha in Z[zeta_m] with alpha*conj(alpha) = n in Z.  The first thing to record
is what that hypothesis is, intrinsically:

    (FD-hyp)  alpha * conj(alpha) is a RATIONAL integer
              <=>  |sigma_c(alpha)| is CONSTANT over the embeddings.

(alpha conj(alpha) is fixed by conjugation, and sigma_c(alpha conj(alpha)) = |sigma_c(alpha)|^2;
an algebraic integer all of whose conjugates are equal is rational.)  So field descent asks for
exactly the constant-modulus datum NS1003 §42(g) recorded as insufficient ON ITS OWN -- and the
two-term relations of §43 do NOT supply it: they give |sigma_c(A)| = |sigma_c(B)| for two
DIFFERENT elements at each c, which is horizontal in c, while (FD-hyp) is vertical.  Field
descent therefore does not apply at min(p,q) >= 4.  What the relations DO supply is a modulus
dictionary, and combined with two exact lemmas it kills a mass.

TOOLS.
 (D)  duality.  e_{m-r}(V) = xi^{sum V} conj(e_r(V)) for m = |V|, hence
      |sigma_c(e_{m-r}(V))| = |sigma_c(e_r(V))| at EVERY embedding.
 (E)  the Galois energy (NS1003 §32(a)).  mean_c |sigma_c(e_j(V))|^2 = R_j - R'_j, and for
      fold-injective V, mean_c |sigma_c(e_1(V))|^2 = |V|.
 (P)  THE PARITY OF THE GALOIS ENERGY  (new).  R_j - R'_j = sum_{v in half} D(v)^2 with
      D(v) = N_j(v) - N_j(v + N/2), and D(v)^2 = D(v) = N_j(v) + N_j(v+N/2) mod 2, so

          mean_c |sigma_c(e_j(V))|^2  =  R_j - R'_j  =  binom(|V|, j)   (mod 2).

      NS1002 §28(b) is the case e_j = 0.

THE KILLS at j = 4, depth 1, T = S u U (parity halves), p = |S|, q = |U|:
 (Q_4) e_3(S)e_1(U) + xi e_1(S)e_3(U) = 0   -- two-term whenever min(p,q,4,k-4) = 4 (§43(b)).
 p = 4: (D) gives |e_3(S)| = |e_1(S)|, so |e_1(U)_c| = |e_3(U)_c| for every c, so by (E)
        mean|e_3(U)|^2 = q, and (P) forces q = binom(q,3) mod 2 -- FALSE exactly when
        q = 1 mod 4.  So the split (4, q) with q = 1 mod 4 is impossible.
 p = 3: (P_4) is two-term (e_4(S) = 0), giving |e_2(S)||e_2(U)| = |e_4(U)|, and (D) at 3 gives
        |e_2(S)| = |e_1(S)|.  At q = 6, (D) gives |e_4(U)| = |e_2(U)|, so |e_1(S)_c| = 1 at
        every c, against mean = 3 -- NS1003 §41(c) in one line.  At q = 4, e_4(U) is a root of
        unity, so e_2(S)e_2(U) is a unit; but binom(4,2) is even so v(e_2(U)) >= 1 at the
        ramified prime -- impossible.
 CONSEQUENCE.  At k = 9 the splits with min >= 3 are (3,6), (4,5), (5,4), (6,3); the first and
 last fall to §41(c), the middle two to the new (4, 1 mod 4) kill.  **THE MASS k = 9 IS DEAD.**
 §40's 26 masses become 25.

ALSO BANKED: the mod-2 shadow PER BUTTERFLY COMPONENT.  Reducing C_i mod the ramified prime
(residue field F_2, e_r(V) = binom(|V|,r)) gives, for every depth d and every i,

     sum_{r in R_i} prod_c binom(n_c, r_c) = 0  (mod 2),

which is strictly stronger than NS1002 §28(b) (that is the d = 0 case, and Vandermonde makes
§28(b) the SUM of the components).  Combined with §43's (SP) it prunes splits hard -- at k = 8
only (4,4) survives depth 1 -- but on its own it kills no mass.

Scratch runs: scratchpad/fd.py, fd2.py.

This harness validates §45.  It does NOT prove safety(4) and it does NOT prove the prize.
"""
import itertools
import random
from math import comb


# ------------------------------------------------------------- Z[zeta_N] = Z[z]/(z^h + 1)
def mul(a, b, h):
    r = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < h:
                        r[k] += x * y
                    else:
                        r[k - h] -= x * y
    return r


def mono(e, h, coef=1):
    e %= 2 * h
    s = coef
    if e >= h:
        e -= h
        s = -s
    r = [0] * h
    r[e] = s
    return r


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def iszero(a):
    return all(x == 0 for x in a)


def conj(a, h):
    """complex conjugation: z -> z^{-1} = -z^{h-1}."""
    r = [0] * h
    r[0] = a[0]
    for i in range(1, h):
        r[h - i] -= a[i]
    return r


def erec(V, N):
    h = N // 2
    P = [[1] + [0] * (h - 1)]
    for t in V:
        z = mono(t, h)
        Q = [list(c) for c in P] + [[0] * h]
        for i, c in enumerate(P):
            Q[i + 1] = add(Q[i + 1], mul(c, z, h))
        P = Q
    return P


def galois_mean_sq(x, h):
    """mean over the phi(N) embeddings of |sigma(x)|^2 = the z^0 coefficient of x*conj(x)."""
    return mul(x, conj(x, h), h)[0]


def RR(V, N, j):
    """(R_j, R'_j): ordered pairs of j-subsets with equal / antipodally-shifted sums."""
    cnt = {}
    for W in itertools.combinations(V, j):
        v = sum(W) % N
        cnt[v] = cnt.get(v, 0) + 1
    R = sum(c * c for c in cnt.values())
    Rp = sum(c * cnt.get((v + N // 2) % N, 0) for v, c in cnt.items())
    return R, Rp


def foldinj_sets(N, minsize=0):
    h = N // 2
    for eps in itertools.product((None, 0, 1), repeat=h):
        V = [c + h * e for c, e in enumerate(eps) if e is not None]
        if len(V) >= minsize:
            yield V


# ------------------------------------------------------------------------------- the checks
def check_energy_and_parity():
    """(E) mean|sigma(e_j)|^2 = R_j - R'_j, and (P) it is binom(|V|,j) mod 2."""
    bad_e = bad_p = bad_1 = tot = 0
    for N in (8, 16):
        h = N // 2
        for V in itertools.chain.from_iterable(
                itertools.combinations(range(N), m) for m in range(0, min(N, 9) + 1)):
            V = list(V)
            E = erec(V, N)
            for j in range(0, len(V) + 1):
                R, Rp = RR(V, N, j)
                m = galois_mean_sq(E[j], h)
                tot += 1
                if m != R - Rp:
                    bad_e += 1
                if (R - Rp) % 2 != comb(len(V), j) % 2:
                    bad_p += 1
            # the mean identity for e_1 needs fold-injectivity
            if all((a - b) % N != N // 2 for a in V for b in V):
                if len(V) and galois_mean_sq(E[1], h) != len(V):
                    bad_1 += 1
    print(f"(E) mean_c|sigma_c(e_j(V))|^2 = R_j - R'_j (all subsets, N = 8, 16): "
          f"{tot} tests, {bad_e} failures")
    print(f"(P) PARITY OF THE GALOIS ENERGY: R_j - R'_j = binom(|V|,j) mod 2 : "
          f"{tot} tests, {bad_p} failures")
    print(f"(E1) mean_c|sigma_c(e_1(V))|^2 = |V| for fold-injective V : {bad_1} failures")
    return bad_e + bad_p + bad_1


def check_duality(rng):
    """(D) e_{m-r}(V) = xi^{sum V} conj(e_r(V)), hence equal moduli at every embedding."""
    bad = tot = 0
    for N in (16, 32, 64):
        h = N // 2
        for _ in range(120):
            V = sorted(rng.sample(range(N), rng.randint(1, 10)))
            E = erec(V, N)
            m = len(V)
            s = mono(sum(V), h)
            for r in range(m + 1):
                tot += 1
                if not iszero(sub(E[m - r], mul(s, conj(E[r], h), h))):
                    bad += 1
    print(f"(D) duality e_(m-r)(V) = xi^(sum V) conj(e_r(V)) : {tot} tests, {bad} failures")
    return bad


def check_fd_hypothesis(rng):
    """(FD-hyp) alpha*conj(alpha) rational  <=>  |sigma_c(alpha)| constant."""
    import cmath
    bad = tot = both = 0
    for N in (16, 32):
        h = N // 2
        cands = []
        for _ in range(400):
            V = sorted(rng.sample(range(N), rng.randint(1, 6)))
            cands.append(erec(V, N)[rng.randint(1, len(V))])
        for x in cands:
            xx = mul(x, conj(x, h), h)
            rational = all(c == 0 for c in xx[1:])
            mods = []
            for c in range(1, N, 2):
                z = sum(x[i] * cmath.exp(2j * cmath.pi * c * i / N) for i in range(h))
                mods.append(abs(z))
            const = max(mods) - min(mods) < 1e-9 * (1 + max(mods))
            tot += 1
            if rational != const:
                bad += 1
            if rational:
                both += 1
    print(f"(FD-hyp) alpha conj(alpha) rational <=> |sigma_c(alpha)| constant : "
          f"{tot} tests, {bad} failures ({both} of them had the constant-modulus property)")
    return bad


def check_component_mod2(rng):
    """C_i = sum_{r in R_i} prod_c binom(n_c, r_c) mod the ramified prime."""
    bad = tot = 0
    for (n, d, j) in ((32, 1, 4), (64, 2, 4), (64, 2, 5), (64, 3, 4)):
        D = 1 << d
        N = n // D
        hN = N // 2
        for _ in range(30):
            T = [c + (n // 2) * rng.randint(0, 1) for c in range(n // 2) if rng.random() < 0.5]
            if len(T) < j:
                continue
            V = [sorted(((t - c) // D) % N for t in T if t % D == c) for c in range(D)]
            E = [erec(V[c], N) for c in range(D)]
            prof = [len(V[c]) for c in range(D)]
            C = [[0] * hN for _ in range(D)]
            shadow = [0] * D
            for r in _compositions(j, D):
                if any(r[c] > prof[c] for c in range(D)):
                    continue
                u = sum(c * r[c] for c in range(D))
                term = [1] + [0] * (hN - 1)
                t2 = 1
                for c in range(D):
                    term = mul(term, E[c][r[c]], hN)
                    t2 *= comb(prof[c], r[c])
                C[u % D] = add(C[u % D], mul(term, mono(u // D, hN), hN))
                shadow[u % D] ^= (t2 & 1)
            for i in range(D):
                # reduction mod the ramified prime = sum of coefficients mod 2
                tot += 1
                if (sum(C[i]) % 2) != shadow[i]:
                    bad += 1
    print(f"(M2) C_i = sum_(R_i) prod binom(n_c,r_c) at the ramified prime : "
          f"{tot} tests, {bad} failures")
    return bad


def _compositions(j, D):
    if D == 1:
        yield (j,)
        return
    for first in range(j + 1):
        for rest in _compositions(j - first, D - 1):
            yield (first,) + rest


def _fibres(prof, j):
    D = len(prof)
    out = [[] for _ in range(D)]
    for r in _compositions(j, D):
        if any(r[c] > prof[c] for c in range(D)):
            continue
        out[sum(c * r[c] for c in range(D)) % D].append(r)
    return out


def _ok(prof, j):
    """(SP) no singleton fibre, and (M2) every component even."""
    D = len(prof)
    for R in _fibres(prof, j):
        if len(R) == 1:
            return False
        s = 0
        for r in R:
            t = 1
            for c in range(D):
                t *= comb(prof[c], r[c])
            s ^= (t & 1)
        if s:
            return False
    return True


def energy_kill(p, q):
    for (a, b) in ((p, q), (q, p)):
        if a == 4 and (b % 2) != (comb(b, 3) % 2):
            return f"(4,{b}): mean|e_3|^2 = {b} but binom({b},3) is even"
        if a == 3 and b == 6:
            return "(3,6): |e_1(S)| == 1 at every embedding, against mean = 3"
        if a == 3 and b == 4:
            return "(3,4): e_2(S)e_2(U) a unit, yet binom(4,2) even"
    return None


def check_masses():
    masses = [k for k in range(5, 58) if comb(k, 4) % 2 == 0]
    assert len(masses) == 26 and masses[0] == 8 and masses[-1] == 57
    alive, killed = [], []
    for k in masses:
        s1 = [(p, k - p) for p in range(3, k - 2) if _ok([p, k - p], 4)]
        s2 = [(p, q) for (p, q) in s1 if energy_kill(p, q) is None]
        s3 = []
        for (p, q) in s2:
            if any(_ok([a, b, p - a, q - b], 4) for a in range(p + 1) for b in range(q + 1)):
                s3.append((p, q))
        (alive if s3 else killed).append(k)
    print(f"(K) §40's 26 masses, sieved by (SP) + (M2) at depths 1 and 2 and by the energy kills:")
    print(f"    killed: {killed}      alive: {len(alive)} of 26")
    assert killed == [9] and len(alive) == 25
    # the k = 9 detail
    print("    k = 9, splits with min >= 3 and how each dies:")
    for (p, q) in ((3, 6), (4, 5), (5, 4), (6, 3)):
        print(f"      ({p},{q}): {energy_kill(p, q)}")
    # the general (4, q) rule
    q14 = [q for q in range(3, 54) if (q % 2) != (comb(q, 3) % 2)]
    print(f"    the (4,q) rule kills exactly q = 1 mod 4: {q14[:10]} ...")
    assert all(q % 4 == 1 for q in q14)
    return 0


def main():
    rng = random.Random(20260907)
    bad = 0
    bad += check_energy_and_parity()
    bad += check_duality(rng)
    bad += check_fd_hypothesis(rng)
    bad += check_component_mod2(rng)
    bad += check_masses()
    assert bad == 0, f"{bad} failures"
    print("\nPASS — NS1003 §45.  Field descent's hypothesis IS the constant-modulus datum, which the\n"
          "two-term relations do not supply (they are horizontal in c, it is vertical) -- so Schmidt's\n"
          "theorem does not apply at min(p,q) >= 4.  What the relations DO supply, with duality, the\n"
          "Galois energy and the new PARITY OF THE ENERGY (R_j - R'_j = binom(|V|,j) mod 2), kills the\n"
          "split (4,q) for every q = 1 mod 4 -- and with §41(c)'s (3,6) that closes the mass k = 9.\n"
          "25 of §40's 26 masses remain.  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
