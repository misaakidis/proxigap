#!/usr/bin/env python3
"""NS1003 §53 — THE SECTION LADDER: the second-order term in the section, made linear.

For a fold V ⊂ [0,h) and a section s ∈ {0,1}^V, T_s = {v + h s_v}.  Exactly:
    e_j(T_s) = Σ_{R ⊂ s} (−2)^{|R|} ζ^{ΣR} e_{j−|R|}(V∖R).
Rung 0 (mod 2): e_j(V) ≡ 0 — the shadow, section-free.
Rung 1 (mod 4): e_j(V) ≡ 2 Σ_{v∈s} ζ^v e_{j−1}(V∖v)  — LINEAR in s over F_2:
    with E' := e_j(V)/2 mod 2 and w_v := ζ^v e_{j−1}(V∖v) mod 2 in F_2[Z/h], some section reaches rung 1
    iff E' ∈ W := span{w_v}.  (R1): E' ∉ W whenever rung 0 holds.
Checked here:
 (A) the mod-4 identity, exactly, on random (V, s) at n = 16, 32.
 (B) rung 0 ∨ rung 1 certifies EVERY (V, j) at n = 16 (4 shadow failures) and n = 32 (564): no section reaches
     rung 1.  Hence (K1) at n ≤ 32 is proved by two section-free rungs, and 4 ∤ e_j(T) there.
 (C) the depth histogram ⌊v(e_j(T))/h⌋ over all fold-injective T at n = 16: {0: 28176, 1: 256}; the deepest
     sections at n = 32: v = 30 = 2h − 2 at (k,j) = (10,5), 28 at (8,4), 26 at (12,6).
 (D) the valuation sub-rung v_z(E') < min_v v_z(w_v) alone certifies 4/4 at n = 16 and 156/564 at n = 32.
 (E) odd p: depth ⌊v/(n/p)⌋ ≤ 1 for one-per-coset T at n = 9, 25 (exhaustive) and 27 (sampled).
"""
import itertools, random

# ---- Z[ζ_N], N = 2h, negacyclic ----
def mul(a, b, h):
    r = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < h: r[k] += x * y
                    else:     r[k - h] -= x * y
    return r
def mono(e, h, c=1):
    e %= 2 * h; s = c
    if e >= h: e -= h; s = -s
    r = [0] * h; r[e] = s; return r
def add(a, b): return [x + y for x, y in zip(a, b)]
def erec(V, N):
    h = N // 2; P = [[1] + [0] * (h - 1)]
    for t in V:
        z = mono(t, h); Q = [list(c) for c in P] + [[0] * h]
        for i, c in enumerate(P): Q[i + 1] = add(Q[i + 1], mul(c, z, h))
        P = Q
    return P
def divpi(x, h):
    if sum(x) % 2: return None
    y = [(x[0] - sum(x[1:])) // 2]
    for i in range(1, h): y.append(y[-1] + x[i])
    return y
def val(x, h, cap=10 ** 6):
    if not any(x): return cap
    v = 0
    while True:
        y = divpi(x, h)
        if y is None: return v
        x = y; v += 1
# ---- F_2[Z/h] in the z-basis, u = 1 + z ----
def to_z(x, h):
    """x: integer coefficient vector in the u-basis; returns coefficients mod 2 in the z-basis (Lucas)"""
    coef = [0] * h
    for i in range(h):
        if x[i] % 2:
            for t in range(h):
                if (t & ~i) == 0: coef[t] ^= 1
    return coef
def echelon_low(vecs):
    basis = {}
    for v in vecs:
        v = list(v)
        while True:
            piv = next((i for i, c in enumerate(v) if c), None)
            if piv is None: break
            if piv in basis: v = [a ^ b for a, b in zip(v, basis[piv])]
            else: basis[piv] = v; break
    return basis
def deepest(Ep, basis):
    """lowest nonzero z-coordinate of E' reduced by W (None if E' ∈ W); max_s v(e_j(T_s)) = h + this"""
    v = list(Ep)
    while True:
        piv = next((i for i, c in enumerate(v) if c), None)
        if piv is None: return None
        if piv in basis: v = [a ^ b for a, b in zip(v, basis[piv])]
        else: return piv
def vz(c):
    return next((i for i, x in enumerate(c) if x), None)

def check_identity(rng):
    bad = 0
    for N in (16, 32):
        h = N // 2
        for _ in range(120):
            k = rng.randint(2, min(h, 9)); V = sorted(rng.sample(range(h), k)); s = [rng.randint(0, 1) for _ in V]
            T = [v + h * b for v, b in zip(V, s)]; ET = erec(T, N); EV = erec(V, N)
            for j in range(1, k):
                C = [0] * h
                for v, b in zip(V, s):
                    if b: C = add(C, mul(mono(v, h), erec([u for u in V if u != v], N)[j - 1], h))
                if [(a - b) % 4 for a, b in zip(ET[j], EV[j])] != [(-2 * c) % 4 for c in C]: bad += 1
    print(f"(A) e_j(T_s) ≡ e_j(V) − 2Σ_{{v∈s}} ζ^v e_{{j−1}}(V∖v) (mod 4): {bad} failures on 240 random (V,s)")
    assert bad == 0
    return 0

def check_rungs():
    out = {}
    for N in (16, 32):
        h = N // 2; shadow = 0; cert_val = 0; reach = 0; deep = {}
        for k in range(2, h + 1):
            for V in itertools.combinations(range(h), k):
                V = list(V); E = erec(V, N); Ems = None
                for j in range(1, k):
                    if any(c % 2 for c in E[j]): continue
                    shadow += 1
                    if Ems is None: Ems = {v: erec([u for u in V if u != v], N) for v in V}
                    Ep = to_z([c // 2 for c in E[j]], h)
                    ws = [to_z(mul(mono(v, h), Ems[v][j - 1], h), h) for v in V]
                    if vz(Ep) < min(vz(w) if vz(w) is not None else h for w in ws): cert_val += 1
                    d = deepest(Ep, echelon_low(ws))
                    if d is None: reach += 1
                    else: deep[(len(V), j, h + d)] = deep.get((len(V), j, h + d), 0) + 1
        maxv = max(v for (_, _, v) in deep) if deep else None
        top = sorted({(v, k, j) for (k, j, v) in deep}, reverse=True)[:3]
        out[N] = (shadow, cert_val, reach, maxv, top)
        print(f"(B,D) n={N}: shadow failures {shadow}; valuation sub-rung certifies {cert_val}; sections reaching rung 1: {reach}; "
              f"max v(e_j(T)) over all fold-injective T = {maxv} (2h = {2*h}); deepest (v,k,j): {top}")
    assert out[16][0] == 4 and out[16][2] == 0 and out[16][3] == 8
    assert out[32][0] == 564 and out[32][2] == 0 and out[32][1] == 156 and out[32][3] == 30
    assert out[32][4][0] == (30, 10, 5)
    return 0

def check_depth16():
    h = 8; hist = {}
    for eps in itertools.product((None, 0, 1), repeat=h):
        T = [a + h * e for a, e in enumerate(eps) if e is not None]
        if len(T) < 2: continue
        E = erec(T, 16)
        for j in range(1, len(T)):
            d = val(E[j], h) // h; hist[d] = hist.get(d, 0) + 1
    print(f"(C) n=16 depth ⌊v(e_j(T))/h⌋ over all fold-injective T: {dict(sorted(hist.items()))}")
    assert hist == {0: 28176, 1: 256}
    return 0

# ---- odd p: Z[ζ_{p^m}] as Z[Y]/(Φ), valuation by exact division by (1 − ζ) ----
def make(p, m):
    n = p ** m; q = n // p; phi = n - q
    def reduce(c):
        c = list(c) + [0] * max(0, 2 * phi - len(c))
        for e in range(len(c) - 1, phi - 1, -1):
            x = c[e]
            if x:
                c[e] = 0; base = e - (p - 1) * q
                for i in range(p - 1): c[base + i * q] -= x
        return c[:phi]
    def mulp(a, b):
        r = [0] * (2 * phi - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y: r[i + j] += x * y
        return reduce(r)
    def monoY(e):
        c = [0] * n; c[e % n] = 1; return reduce(c)
    def erecp(T):
        P = [[1] + [0] * (phi - 1)]
        for t in T:
            z = monoY(t); Q = [list(c) for c in P] + [[0] * phi]
            for i, c in enumerate(P): Q[i + 1] = add(Q[i + 1], mulp(c, z))
            P = Q
        return P
    one = [1] + [0] * (phi - 1); pov = one
    for c in range(2, n):
        if c % p: pov = mulp(pov, [x - y for x, y in zip(one, monoY(c))])   # p/(1−ζ) = ∏_{c≠1}(1−ζ^c)
    def divp(x):
        s = sum(x)
        if s % p: return None
        d = list(x); d[0] -= s; qq = [0] * phi; acc = 0
        for i in range(phi): acc += d[i]; qq[i] = acc
        assert qq[phi - 1] == 0
        return [a + (s // p) * b for a, b in zip(qq, pov)]
    def valp(x, cap=10 ** 6):
        if not any(x): return cap
        v = 0
        while True:
            y = divp(x)
            if y is None: return v
            x = y; v += 1
    return n, q, erecp, valp

def check_odd_p(rng):
    res = {}
    for p, m, samples in ((3, 2, None), (5, 2, None), (3, 3, 1500)):
        n, q, erecp, valp = make(p, m)
        cosets = [[u + q * i for i in range(p)] for u in range(q)]
        src = itertools.product(range(p + 1), repeat=q) if samples is None else \
            ([rng.randrange(p + 1) for _ in range(q)] for _ in range(samples))
        hist = {}; maxv = 0
        for choice in src:
            T = [cosets[u][c] for u, c in enumerate(choice) if c < p]
            if len(T) < 2: continue
            E = erecp(T)
            for j in range(1, len(T)):
                v = valp(E[j]); hist[v // q] = hist.get(v // q, 0) + 1; maxv = max(maxv, v)
        res[n] = (hist, maxv)
        print(f"(E) p={p} n={n}: depth ⌊v/(n/p)⌋ histogram {dict(sorted(hist.items()))}, max v = {maxv}, n/p = {q}")
    assert all(max(h) <= 1 for h, _ in res.values())
    assert res[9] == ({0: 81}, 2) and res[25] == ({0: 24625}, 4)
    return 0

def main():
    rng = random.Random(53)
    bad = check_identity(rng) + check_rungs() + check_depth16() + check_odd_p(rng)
    assert bad == 0
    print("\nPASS — NS1003 §53.  The section ladder: e_j(T_s) = Σ_{R⊂s}(−2)^{|R|}ζ^{ΣR}e_{j−|R|}(V∖R); rung 1 is F_2-linear\n"
          "in the section, and rung 0 ∨ rung 1 certifies every fold-injective T at n ≤ 32 — (K1) there is proved by\n"
          "two section-free rungs, and 4 ∤ e_j(T).  The deepest records sit at the middle layer (v = 2h − 2 at (10,5)).\n"
          "(R1) 'E' ∉ W' is the layer-2 leading term §5 of THE_COMPLETE_CHAIN asked for; it is not proved.\n"
          "The prize is not proved.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
