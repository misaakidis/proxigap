#!/usr/bin/env python3
"""
o026vu — finite check that the corrected Conjecture A matches conductor 16, and that the part of
Conjecture B which is a finite statement holds on the primes we can list.

Corrected A, as used here. The characteristic-zero zeros of a margin-2 window minor are the
torsion-coset families (antipodal pairs, cosets, and, at larger conductors, barycentric charges),
plus a sporadic set. The sporadic set is empty at N = 16 and grows at larger N; the old claim that
it is 2^{o(N)} is not what this script tests. Content v_(1-zeta) >= 3 is necessary for a zero and
is not sufficient.

B, the part a machine can check. At conductor 16, for every prime p ≡ 1 (mod 16) below 2·10^4,
the number of zeros of D modulo p_p is at most |Z_0| + |X|/p + sqrt(|X|). A digital carry
zeta - y has (1-zeta)-valuation below 3, so it is not a difference of minors. At conductor 256 the
binomial half of the content proof holds for every window, and the BLS12-381 scalar is not digital
for y <= 10^4. The BKZ bound at that prime is the separate harness o026vs.

Runtime: a few seconds. The prize is not proved.
"""
import itertools
import math
import time

T0 = time.time()
N16 = 16
TSET = 6
H = 8


def log(*a):
    print(*a, flush=True)


def C(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def mul_zeta(vec, s, n=N16):
    """Multiply a power-basis vector by zeta^s. zeta^h = -1."""
    h = n // 2
    s %= n
    out = [0] * h
    for i, c in enumerate(vec):
        if not c:
            continue
        j = i + s
        if j >= n:
            j -= n
        if j >= h:
            out[j - h] -= c
        else:
            out[j] += c
    return out


def build_e(pts, n=N16):
    """e_k(pts) for k = 0..|pts|, elementary symmetric polynomials in the power basis. e_0 = 1."""
    h = n // 2
    e = [[1] + [0] * (h - 1)]
    for s in pts:
        new = [[0] * h for _ in range(len(e) + 1)]
        new[0] = [1] + [0] * (h - 1)
        for k in range(1, len(e) + 1):
            # e_k(new) = e_k(old) + zeta^s * e_{k-1}(old), and e_k(old)=0 when k == len(e)
            if k < len(e):
                for i in range(h):
                    new[k][i] += e[k][i]
            prod = mul_zeta(e[k - 1], s, n)
            for i in range(h):
                new[k][i] += prod[i]
        e = new
    return e


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def mul(a, b, n=N16):
    h = n // 2
    out = [0] * h
    for i, x in enumerate(a):
        if not x:
            continue
        shifted = mul_zeta(b, i, n)
        # mul_zeta(b, i) multiplies by zeta^i, but a coefficient x is an integer, and the wrap
        # already applied. Scale by x.
        for j in range(h):
            out[j] += x * shifted[j]
    return out


def vpi(a):
    """(1-zeta)-valuation. The zero element is divisible by every power; report a sentinel."""
    a = [int(x) for x in a]
    if not any(a):
        return 10**6
    n = len(a)
    v = 0
    for _ in range(n + 3):
        s = sum(a)
        if s & 1:
            return v
        b = [0] * n
        b[0] = a[0] - s // 2
        for j in range(1, n):
            b[j] = b[j - 1] + a[j]
        a = b
        v += 1
        if not any(a):
            return v
    return v


def is_zero(v):
    return not any(v)


def families(n=N16):
    """Antipodal 3-pair sets, and one μ4-coset plus two singles that are not themselves an antipodal pair."""
    h = n // 2
    pairs = [(i, i + h) for i in range(h)]
    paired = []
    for choice in itertools.combinations(range(h), 3):
        T = []
        for i in choice:
            T += list(pairs[i])
        paired.append(frozenset(T))
    subgroup = frozenset(range(0, n, 4))  # exponents of μ4 inside μ_n, n=16
    cosets = []
    for r in range(4):
        cos = frozenset((r + x) % n for x in subgroup)
        rest = [x for x in range(n) if x not in cos]
        antip = {x: (x + h) % n for x in rest}
        for a, b in itertools.combinations(rest, 2):
            if antip[a] == b:
                continue  # already in the paired family
            cosets.append(frozenset(list(cos) + [a, b]))
    return paired, cosets


def check_A():
    paired, cosets = families()
    assert len(paired) == 56, len(paired)
    # 4 cosets * (C(12,2) - 6 antipodal pairs) = 4 * (66 - 6) = 240
    assert len(cosets) == 240, len(cosets)
    assert set(paired).isdisjoint(cosets)
    structured = set(paired) | set(cosets)

    zeros = []
    vals = []
    flags = []
    even_zeros = 0
    nsets = 0
    for T in itertools.combinations(range(N16), TSET):
        nsets += 1
        e = build_e(T)
        # odd window, the conductor-16 case of e1 e4 - e5 (e0 = 1, so this is also e1 e4 - e0 e5)
        D = sub(mul(e[1], e[4]), e[5])
        flags.append(is_zero(D))
        vals.append(vpi(D))
        if flags[-1]:
            zeros.append(frozenset(T))
        # even window e2 e4 - e1 e5, index sum 2+4 = 6 even
        E = sub(mul(e[2], e[4]), mul(e[1], e[5]))
        if is_zero(E):
            even_zeros += 1
    X = nsets
    assert X == 8008
    zset = set(zeros)
    assert zset == structured, (len(zset - structured), len(structured - zset), len(zset))
    nonzero_vals = [v for v, z in zip(vals, flags) if not z]
    assert sum(flags) == len(zset) == 296
    assert min(nonzero_vals) == 3 and all(v >= 3 for v in nonzero_vals)
    log(f"(A) N=16 minor e1 e4 - e5: |X| = {X}, zeros = {len(zset)} = {len(paired)} antipodal triple-pairs "
        f"+ {len(cosets)} μ4-coset-plus-two-singles, sporadic = 0")
    log(f"(A) v_pi >= 3 on all {len(nonzero_vals)} nonzero minors, minimum 3; "
        f"the zeros are {len(zset)}/{X} of the sets, so valuation does not decide A")
    log(f"(A) even window e2 e4 - e1 e5 has {even_zeros} zeros")
    assert even_zeros == 0
    return X, len(zset), build_all_D()


def build_all_D():
    rows = []
    for T in itertools.combinations(range(N16), TSET):
        e = build_e(T)
        rows.append(sub(mul(e[1], e[4]), e[5]))
    return rows


def primes_mod(mod, lo, hi):
    out = []
    for p in range(max(lo, 2) | 1, hi + 1, 2):
        if p % mod != 1:
            continue
        if all(p % d for d in range(3, int(p ** 0.5) + 1, 2)):
            out.append(p)
    return out


def root(p, n=N16):
    step = (p - 1) // n
    for b in range(2, p):
        w = pow(b, step, p)
        if pow(w, n // 2, p) == p - 1:
            return w
    raise RuntimeError(p)


def check_B(rows, Z0, X):
    sx = math.sqrt(X)
    ps = primes_mod(16, 17, 20000)
    worst = []
    for p in ps:
        w = root(p)
        pw = [pow(w, k, p) for k in range(H)]
        A = 0
        for c in rows:
            if sum(c[k] * pw[k] for k in range(H)) % p == 0:
                A += 1
        exc = A - Z0
        main = X / p
        Cneed = (exc - main) / sx
        worst.append((Cneed, p, A, exc, main))
    worst.sort(reverse=True)
    Cmax, pmax, Amax, excmax, mainmax = worst[0]
    assert Cmax < 1.0, worst[0]
    n_above_main = sum(1 for t in worst if t[0] > 0)
    log(f"(B) N=16, {len(ps)} primes ≡ 1 (mod 16) below 20000: max C needed = {Cmax:.3f} "
        f"at p = {pmax} (excess {excmax}, |X|/p = {mainmax:.1f}); "
        f"{n_above_main} primes sit above the main term, none above |Z0| + |X|/p + sqrt(|X|)")
    # digital carries are valuation 0, minors are valuation >= 3
    for y, p in ((2, 257), (3, 193), (4, 65537)):
        assert p % 16 == 1
        carry = [-y, 1] + [0] * (H - 2)
        assert vpi(carry) < 3
        assert pow(y, 8, p) == p - 1
        assert sum(carry[k] * pow(y, k, p) for k in range(H)) % p == 0
    log("(B) digital carries zeta - y for (y, p) = (2, 257), (3, 193), (4, 65537) have v_pi < 3 "
        "(0, 1 and 0), so they are not differences of minors")
    return Cmax, len(ps)


def check_horizon_content():
    """The binomial half of the N=256 content proof: even coefficients of 1, pi, pi^2."""
    t = 126
    bad = []
    for n in range(2, 63):
        a, b, c, d = 2 * n, 2 * n - 3, 2 * n - 4, 2 * n + 1
        const = C(t, a) * C(t, b) - C(t, c) * C(t, d)
        Qg = (C(t, a) * C(t - 1, b - 1) + C(t, b) * C(t - 1, a - 1)
              - C(t, c) * C(t - 1, d - 1) - C(t, d) * C(t - 1, c - 1))
        Qs = (C(t, a) * C(t - 2, b - 2) + C(t, b) * C(t - 2, a - 2)
              - C(t, c) * C(t - 2, d - 2) - C(t, d) * C(t - 2, c - 2))
        Qp = C(t - 1, a - 1) * C(t - 1, b - 1) - C(t - 1, c - 1) * C(t - 1, d - 1)
        if any(x % 2 for x in (const, Qg, Qs, Qp)):
            bad.append(n)
    assert bad == []
    R = 52435875175126190479447740508185965837690552500527637822603658699938581184513
    hits = [y for y in range(1, 10001) if pow(y, 128, R) == R - 1]
    assert hits == []
    log("(B) horizon: all 61 windows on 126-subsets of mu_256 have the even binomial coefficients "
        "of the content proof; r is not digital for y <= 10000. BKZ at r is o026vs "
        "(shortest squared length 885, valuation 0).")


def summary(X, Z0, Cmax, nprimes):
    log("---")
    log("A, conductor 16, checked: every zero is an antipodal triple-pair or a μ4-coset plus two singles;")
    log(f"   sporadic count 0; {Z0} zeros out of {X}; content v_pi >= 3 is necessary and holds for every set.")
    log("A, not checked here: the charge coset at conductor 32, and the sporadic growth 2^{0.36 N}.")
    log(f"B, conductor 16, checked: C <= {Cmax:.3f} < 1 on {nprimes} primes below 20000;")
    log("   digital carries have v_pi < 3 and are not minor-differences.")
    log("B, horizon, checked: content binomial parities, and r not digital up to height 10000.")
    log("B, not checked here: the long-difference equidistribution at r, which is the open half.")
    log(f"runtime {time.time() - T0:.0f} s. The prize is not proved.")


def main():
    X, Z0, rows = check_A()
    # build_e already walked every set inside check_A and build_all_D walks again. Accept the second pass.
    Cmax, nprimes = check_B(rows, Z0, X)
    check_horizon_content()
    summary(X, Z0, Cmax, nprimes)


if __name__ == "__main__":
    main()
