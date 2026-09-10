#!/usr/bin/env python3
"""NS1003 §48 — the core problem in geometric form, and the third value identity.

THE DICTIONARY.  A fold-injective T is a HALF-SYSTEM of mu_n: the n/2 antipodal pairs are
diameters of the circle, and T picks at most one endpoint of each.  On |z| = 1,

    P(z) = prod_{t in T}(z - zeta^t),      P(e^{i phi}) = c e^{i k phi / 2} Phi(phi),
    Phi(phi) = prod_{t in T} sin((phi - theta_t)/2)   REAL,   c = (2i)^k e^{i sum theta_t / 2},

so Phi is a real trigonometric polynomial of degree k/2 whose 2*(k/2) = k zeros are all real and
simple -- it is EXTREMAL for the zero count -- and

    e_{k-j}(T) = (-1)^{k-j} c * hatPhi(j - k/2).

    ==> THE CORE PROBLEM IS: an extremal sine product with dyadic, antipodal-free zeros has
        FULL FOURIER SUPPORT.

Fold-injectivity is exactly the hypothesis that excludes the sparse extremal sin(d phi) (which
has maximal zeros and only two nonzero coefficients, and whose zero set is a full coset, hence
full of antipodal pairs).  Concretely the middle coefficient is an ALTERNATING SUM OF HUMP
AREAS: Phi changes sign at each zero, so with A_i the area of the i-th hump,

    |e_{k/2}(T)| = 2^k | sum_i (-1)^i A_i |,

and a coset makes every hump equal, so the alternating sum vanishes -- the geometric picture of
why cosets are the enemy and why pair-freeness is the right hypothesis.

THE L^2 GEOMETRY IS THE ARITHMETIC (NS1003 §47).  ||x||^2 := mean_c |sigma_c(x)|^2 = sum_i x_i^2:
the Galois average IS the euclidean norm of the coefficient vector in the power basis.  In that
geometry:

    ||e_1(V)||^2 = |V|                                     exactly (§32(a), fold-injective)
    ||e_1(V)^2|| >= ||e_1(V)||^2 = |V|                     Cauchy-Schwarz on |e_1|^2
                                                           EQUALITY iff |sigma_c(e_1)| is
                                                           constant -- §45/§46's <3>-invariance
    ||p_2|| = ||e_1(2V)|| <= sqrt|V|                       2V has |V| points (fold-injective)
    2 e_2 = e_1^2 - p_2                                    Newton

    ==> THEOREM.  mean_c |sigma_c(e_2(V))|^2  >=  (|V| - sqrt|V|)^2 / 4.

This is O026 §75(b) / NS1003 §32(c)'s safety(2) made QUANTITATIVE, and it is the third VALUE
identity NS1003 §47(f) asked for: mean|e_1|^2 is LINEAR in |V| while mean|e_2|^2 is at least
QUADRATIC.  Measured below: 0 violations over 14615 fold-injective sets, worst ratio
actual/bound = 1.86, and the generic value is binom(|V|,2) -- so the bound is within a factor 2.

AND THE L^2 RECURSION IS PASCAL ON AVERAGE: since sum_{a in Z/N} xi^a = 0,

    mean_{a in Z/N} ||e_r(V u {a})||^2 = ||e_r(V)||^2 + ||e_{r-1}(V)||^2,

so the GENERIC energy is binom(|V|,r) and the entire difficulty is the cross term
2 <e_r(V), xi^a e_{r-1}(V)>, which can be negative at the actual points of T.  A worst-case bound
||e_r(V)||^2 >~ c_r |V|^r would prove safety(r) outright.  THAT is the sharpest formulation this
round produces, and it is purely a statement about the euclidean geometry of coefficient vectors.

YIELD, MEASURED.  Adding the value tests to §47's engine (a forced |e_1(V)| = |e_2(V)| needs
|V| <= 9; a forced |e_1(V)| = |e_2(V')| needs |V| >= (|V'| - sqrt|V'|)^2/4; a forced |e_2(V)| = 1
needs |V| <= 4; a forced |e_1(V)| = |e_1(V')| needs |V| = |V'|) changes NOTHING at j = 4, depths
1 and 2: the masses stay at 25.  The bound is real; the equalities that actually occur at j = 4
never pair index 1 with index 2.

Scratch runs: scratchpad/geo.py, geo2.py, geo3.py.

This harness validates §48.  It does NOT prove safety(4) and it does NOT prove the prize.
"""
import cmath
import itertools
import random
from math import comb, sqrt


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


def mono(e, h, c=1):
    e %= 2 * h
    s = c
    if e >= h:
        e -= h
        s = -s
    r = [0] * h
    r[e] = s
    return r


def add(a, b):
    return [x + y for x, y in zip(a, b)]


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


def nrm2(x):
    """||x||^2 = mean_c |sigma_c(x)|^2 = sum_i x_i^2   (NS1003 §47)."""
    return sum(v * v for v in x)


def evaluate(x, N, c=1):
    h = N // 2
    return sum(x[i] * cmath.exp(2j * cmath.pi * c * i / N) for i in range(h))


def foldinj(N, minsize=0):
    h = N // 2
    for eps in itertools.product((None, 0, 1), repeat=h):
        V = [a + h * e for a, e in enumerate(eps) if e is not None]
        if len(V) >= minsize:
            yield V


def rnd_foldinj(N, p, rng):
    h = N // 2
    return [a + h * rng.randint(0, 1) for a in range(h) if rng.random() < p]


# ------------------------------------------------------------------------------- the checks
def check_dictionary(rng):
    """P(e^{i phi}) = c e^{i k phi/2} Phi(phi) with Phi real, and hatPhi(j-k/2) = +-e_{k-j}/c."""
    bad = tot = 0
    M = 2048
    for N in (16, 32):
        h = N // 2
        for _ in range(25):
            V = sorted(rng.sample(range(N), rng.randint(2, 6)))
            k = len(V)
            th = [2 * cmath.pi * t / N for t in V]
            E = erec(V, N)
            c = (2j) ** k * cmath.exp(1j * sum(th) / 2)
            Phi = []
            for s in range(M):
                phi = 2 * cmath.pi * s / M
                p = 1.0
                for t in th:
                    p *= cmath.sin((phi - t) / 2).real
                Phi.append(p)
            for j in range(k + 1):
                nu = j - k / 2
                hat = sum(Phi[s] * cmath.exp(-1j * nu * 2 * cmath.pi * s / M)
                          for s in range(M)) / M
                tot += 1
                if abs(c * hat - ((-1) ** (k - j)) * evaluate(E[k - j], N)) > 1e-6:
                    bad += 1
    print(f"(A) P(e^(i phi)) = c e^(i k phi/2) Phi(phi), Phi real, and hatPhi(j-k/2) = "
          f"+-e_(k-j)/c : {tot} coefficients, {bad} mismatches")
    return bad


def check_humps():
    """|e_{k/2}| = 2^k |sum_i (-1)^i A_i|, and a coset makes all humps equal."""
    bad = 0
    print("(B) the middle coefficient as an alternating sum of the k hump areas of Phi:")
    for N, V in ((16, [0, 1, 2, 5]), (16, [0, 1, 3, 6]), (32, [0, 3, 5, 9, 12, 14])):
        k = len(V)
        th = sorted(2 * cmath.pi * t / N for t in V)
        areas = []
        for i in range(k):
            lo = th[i]
            hi = th[i + 1] if i + 1 < k else th[0] + 2 * cmath.pi
            acc = 0.0
            steps = 6000
            for s in range(steps):
                phi = lo + (hi - lo) * (s + 0.5) / steps
                p = 1.0
                for t in th:
                    p *= cmath.sin((phi - t) / 2).real
                acc += abs(p) * (hi - lo) / steps
            areas.append(acc / (2 * cmath.pi))
        alt = abs(sum(((-1) ** i) * a for i, a in enumerate(areas))) * 2 ** k
        val = abs(evaluate(erec(V, N)[k // 2], N))
        ok = abs(alt - val) < 2e-2 * (1 + val)
        print(f"    N={N:>3} V={V}: 2^k|alt sum| = {alt:.4f}, |e_{k//2}| = {val:.4f}  "
              f"{'ok' if ok else 'MISMATCH'}")
        if not ok:
            bad += 1
    # the coset: all humps equal, alternating sum zero, e_{k/2} = 0
    V, N, k = [0, 4, 8, 12], 16, 4
    th = sorted(2 * cmath.pi * t / N for t in V)
    areas = []
    for i in range(k):
        lo = th[i]
        hi = th[i + 1] if i + 1 < k else th[0] + 2 * cmath.pi
        acc = 0.0
        for s in range(4000):
            phi = lo + (hi - lo) * (s + 0.5) / 4000
            p = 1.0
            for t in th:
                p *= cmath.sin((phi - t) / 2).real
            acc += abs(p) * (hi - lo) / 4000
        areas.append(acc / (2 * cmath.pi))
    spread = max(areas) - min(areas)
    e2 = erec(V, N)[2]
    print(f"    the coset [0,4,8,12] (antipodal pairs present): hump areas equal to within "
          f"{spread:.2e}, alternating sum 0, and e_2 = 0 is {all(v == 0 for v in e2)}")
    if spread > 1e-6 or not all(v == 0 for v in e2):
        bad += 1
    return bad


def check_bound(rng):
    """THE THEOREM: ||e_2(V)||^2 >= (k - sqrt k)^2 / 4 for fold-injective V."""
    bad = tot = 0
    worst = None
    for N in (8, 16):
        for V in foldinj(N, 2):
            k = len(V)
            E = erec(V, N)
            e2 = nrm2(E[2])
            lo = (k - sqrt(k)) ** 2 / 4
            tot += 1
            if e2 < lo - 1e-9:
                bad += 1
            ratio = e2 / lo if lo > 1e-12 else float("inf")
            if worst is None or ratio < worst[0]:
                worst = (ratio, N, list(V), e2, lo)
    for N in (32, 64):
        for _ in range(3000):
            V = rnd_foldinj(N, 0.5, rng)
            if len(V) < 2:
                continue
            k = len(V)
            e2 = nrm2(erec(V, N)[2])
            lo = (k - sqrt(k)) ** 2 / 4
            tot += 1
            if e2 < lo - 1e-9:
                bad += 1
            if e2 / lo < worst[0]:
                worst = (e2 / lo, N, V, e2, lo)
    print(f"(C) THEOREM mean|e_2(V)|^2 >= (|V| - sqrt|V|)^2/4 : {tot} fold-injective sets, "
          f"{bad} violations")
    print(f"    tightest observed ratio actual/bound = {worst[0]:.3f} "
          f"(N={worst[1]}, |V|={len(worst[2])})")
    assert worst[0] >= 1.0
    return bad


def check_ingredients(rng):
    """||e_1(V)||^2 = |V|; ||e_1^2|| >= ||e_1||^2 with equality iff constant modulus."""
    bad = tot = 0
    eqcount = 0
    for N in (8, 16):
        h = N // 2
        for V in foldinj(N, 1):
            E = erec(V, N)
            tot += 1
            if nrm2(E[1]) != len(V):
                bad += 1
            sq = mul(E[1], E[1], h)
            lhs = nrm2(sq)                    # ||e_1^2||^2 = mean |e_1|^4
            if lhs < len(V) ** 2 - 1e-9:
                bad += 1
            mods = [abs(evaluate(E[1], N, c)) for c in range(1, N, 2)]
            const = max(mods) - min(mods) < 1e-9 * (1 + max(mods))
            if const:
                eqcount += 1
                if abs(lhs - len(V) ** 2) > 1e-6:
                    bad += 1
            elif abs(lhs - len(V) ** 2) < 1e-9:
                bad += 1
            # ||p_2|| = ||e_1(2V)|| <= sqrt|V|
            twoV = sorted({(2 * t) % N for t in V})
            if len(twoV) != len(V):
                bad += 1                      # fold-injectivity must make 2V injective
            if nrm2(erec(twoV, N)[1]) > len(V) + 1e-9:
                bad += 1
    print(f"(D) ||e_1(V)||^2 = |V|; ||e_1^2|| >= ||e_1||^2 with EQUALITY iff constant modulus; "
          f"|2V| = |V| and ||e_1(2V)||^2 <= |V| : {tot} sets, {bad} failures "
          f"({eqcount} constant-modulus sets)")
    return bad


def check_pascal(rng):
    """mean_{a in Z/N} ||e_r(V u {a})||^2 = ||e_r(V)||^2 + ||e_{r-1}(V)||^2."""
    bad = tot = 0
    for N in (8, 16, 32):
        for _ in range(25):
            V = sorted(rng.sample(range(N), rng.randint(1, 5)))
            E = erec(V, N)
            for r in range(1, len(V) + 2):
                s = 0
                for a in range(N):
                    Ea = erec(V + [a], N)
                    s += nrm2(Ea[r]) if r < len(Ea) else 0
                rhs = (nrm2(E[r]) if r < len(E) else 0) + (nrm2(E[r - 1]) if r - 1 < len(E) else 0)
                tot += 1
                if abs(s / N - rhs) > 1e-9:
                    bad += 1
    print(f"(E) the L^2 recursion is PASCAL ON AVERAGE : {tot} tests, {bad} failures")
    return bad


# ---------------------------------------------------------------- the engine, with values
def fibres(prof, j):
    D = len(prof)
    out = [[] for _ in range(D)]

    def rec(c, left, cur, w):
        if c == D:
            if left == 0:
                out[w % D].append(tuple(cur))
            return
        for r in range(0, min(prof[c], left) + 1):
            cur.append(r)
            rec(c + 1, left - r, cur, w + c * r)
            cur.pop()
    rec(0, j, [], 0)
    return out


def mod2_ok(prof, j):
    for R in fibres(prof, j):
        s = 0
        for r in R:
            t = 1
            for c in range(len(prof)):
                t *= comb(prof[c], r[c])
            s ^= (t & 1)
        if s:
            return False
    return True


ZERO = ("ZERO",)
E2LO = lambda m: (m - sqrt(m)) ** 2 / 4


def engine(prof, j, use_value=True):
    D = len(prof)
    par = {ZERO: ZERO}

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        if ra == ZERO:
            par[rb] = ra
        elif rb == ZERO:
            par[ra] = rb
        else:
            par[rb] = ra
        return True

    for c in range(D):
        for r in range(prof[c] + 1):
            par[(c, r)] = (c, r)
    for c in range(D):
        union((c, 0), ZERO)
        if prof[c] >= 1:
            union((c, prof[c]), ZERO)
        for r in range(prof[c] + 1):
            union((c, r), (c, prof[c] - r))
    rels = []
    for R in fibres(prof, j):
        if len(R) == 1:
            return "SP"
        if len(R) == 2:
            a, b = R
            rels.append(([(c, a[c]) for c in range(D)], [(c, b[c]) for c in range(D)]))
    ch = True
    while ch:
        ch = False
        for A, B in rels:
            ra = [find(x) for x in A if find(x) != ZERO]
            rb = [find(x) for x in B if find(x) != ZERO]
            for x in list(ra):
                if x in rb:
                    ra.remove(x)
                    rb.remove(x)
            if len(ra) == 1 and len(rb) == 1:
                ch |= union(ra[0], rb[0])
            elif len(ra) == 1 and not rb:
                ch |= union(ra[0], ZERO)
            elif len(rb) == 1 and not ra:
                ch |= union(rb[0], ZERO)
    groups = {}
    for c in range(D):
        for r in range(prof[c] + 1):
            groups.setdefault(find((c, r)), []).append((c, r))
    for (c, r) in groups.get(ZERO, []):
        if r in (0, prof[c]):
            continue
        if comb(prof[c], r) % 2 == 0:
            return "unit"
        if r == 1 and prof[c] != 1:
            return "mean"
        if use_value and r in (2, prof[c] - 2) and E2LO(prof[c]) > 1 + 1e-9:
            return "value"
    for key, g in groups.items():
        if key == ZERO:
            continue
        ps = {x: comb(prof[x[0]], x[1]) % 2 for x in g}
        if len(set(ps.values())) > 1:
            return "parity"
        if not use_value:
            continue
        ones = [x for x in g if x[1] in (1, prof[x[0]] - 1)]
        twos = [x for x in g if x[1] in (2, prof[x[0]] - 2) and prof[x[0]] >= 4]
        for a in ones:
            for b in ones:
                if prof[a[0]] != prof[b[0]]:
                    return "value"
            for b in twos:
                if prof[a[0]] < E2LO(prof[b[0]]) - 1e-9:
                    return "value"
    return None


def check_yield():
    masses = [k for k in range(5, 58) if comb(k, 4) % 2 == 0]
    out = {}
    for uv in (False, True):
        alive = []
        for k in masses:
            found = None
            for p in range(3, k - 2):
                q = k - p
                if not mod2_ok([p, q], 4) or engine([p, q], 4, uv) is not None:
                    continue
                for a in range(p + 1):
                    for b in range(q + 1):
                        pr = [a, b, p - a, q - b]
                        if mod2_ok(pr, 4) and engine(pr, 4, uv) is None:
                            found = (p, q, pr)
                            break
                    if found:
                        break
                if found:
                    break
            if found:
                alive.append(k)
        out[uv] = sorted(set(masses) - set(alive))
    print(f"(F) §47's engine WITHOUT the value tests: killed {out[False]}")
    print(f"    §47's engine WITH    the value tests: killed {out[True]}")
    print(f"    -- the value tests add nothing at j = 4, depths 1 and 2: 25 masses either way")
    assert out[False] == [9] and out[True] == [9]
    return 0


def main():
    rng = random.Random(20260907)
    bad = 0
    bad += check_dictionary(rng)
    bad += check_humps()
    bad += check_bound(rng)
    bad += check_ingredients(rng)
    bad += check_pascal(rng)
    bad += check_yield()
    assert bad == 0, f"{bad} failures"
    print("\nPASS — NS1003 §48.  Geometrically the core problem is: an EXTREMAL sine product with\n"
          "dyadic, antipodal-free zeros has FULL FOURIER SUPPORT -- and fold-injectivity is exactly\n"
          "what excludes the sparse extremal sin(d phi), whose zero set is a coset and whose humps are\n"
          "all equal.  In the L^2 geometry (which by §47 IS the euclidean geometry of the coefficient\n"
          "vector) the Newton identity 2 e_2 = e_1^2 - p_2 with ||e_1||^2 = |V|, ||e_1^2|| >= ||e_1||^2\n"
          "and ||p_2|| <= sqrt|V| gives mean|e_2(V)|^2 >= (|V| - sqrt|V|)^2/4 -- the third VALUE\n"
          "identity §47(f) asked for, quadratic where mean|e_1|^2 is linear, and within a factor 2 of\n"
          "the truth.  It adds no new mass kill at j = 4.  The L^2 recursion is Pascal on average, so\n"
          "the whole difficulty is the cross term <e_r(V), xi^a e_(r-1)(V)>.  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
