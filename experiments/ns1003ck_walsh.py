"""NS1003 §123 — THE FLIP CUBE: A FLIP IS A BLASCHKE FACTOR, EULER CLOSES THE LOOP, AND THE RECORD IS A WALSH EIGENFUNCTION.
(a) a flip is a unimodular Möbius factor, exactly: E_{T'}(X) = E_T(X)·(1−ζ^sX)/(1+ζ^sX), hence
    e_j(T') = e_j(T) − 2ζ^s·e_{j−1}(T∖{s}) — one flip costs exactly one factor of 2, i.e. one octave;
(b) Euler's identity for the elementary symmetric functions closes the loop, one-fold and t-fold:
    Σ_{s∈T} ζ^s e_{j−1}(T∖{s}) = j·e_j(T)   and   Σ_{|G|=t} ζ^{ΣG} e_{j−t}(T∖G) = C(j,t)·e_j(T)
    — the flip ladder reproduces the record at every rung with a binomial coefficient, and Lucas decides the silent rungs;
(c) consequence, with n = |T| = h−2:  Σ_s e_j(T^{(s)}) = (n − 2j)·e_j(T)  for every section — the record, read as a
    function on the flip cube {0,1}^V, is an eigenfunction of the cube's adjacency operator with eigenvalue n − 2j;
(d) hence its Walsh support lies in level EXACTLY j: verified by the full transform over all 2^n sections at h = 8, every
    layer, three walls, and by the eigen-equation at h = 16, 32;
(e) in the banked ladder constants (e_j(T) = Σ_{G⊆F}(−2)^{|G|}c_G, c_G = ζ^{ΣG}e_{j−|G|}(V∖G)) the Walsh coefficient at H is
    (−1)^{|H|}Σ_{G⊇H}(−1)^{|G|}c_G, so (d) says: that alternating up-sum VANISHES for every |H| ≠ j.
Runs in ≈ 80 s."""
import itertools, random, time
from math import comb
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def unit(h): return [1] + [0] * (h - 1)
def add(A, B): return [a + b for a, b in zip(A, B)]
def cmul(A, B, h):
    out = [0] * h
    for a, x in enumerate(A):
        if x == 0: continue
        for b, y in enumerate(B):
            if y == 0: continue
            c = a + b
            if c >= h: out[c - h] -= x * y
            else: out[c] += x * y
    return out
def zp(e, h):
    v = [0] * h; c = e % (2 * h)
    if c >= h: v[c - h] = -1
    else: v[c] = 1
    return v
def layers(exps, h):
    P = [unit(h)]
    for e in exps:
        w = zp(e, h); Q = [p[:] for p in P] + [[0] * h]
        for i in range(len(P)): Q[i + 1] = add(Q[i + 1], cmul(P[i], w, h))
        P = Q
    return P
random.seed(11)
# ---------- (a), (b) ----------
for h, ds in ((16, (8, 4, 6)), (32, (16, 4))):
    for d in ds:
        V = [v for v in range(h) if v not in (0, d)]; n = len(V)
        T = [s + (h if random.random() < 0.5 else 0) for s in V]
        L = layers(T, h); oka = okb = True
        for si, s in enumerate(T):
            Lm = layers([x for i, x in enumerate(T) if i != si], h)
            Tp = T[:]; Tp[si] = (s + h) % (2 * h); Lp = layers(Tp, h)
            for j in range(1, n + 1):
                oka = oka and Lp[j] == add(L[j], [-2 * x for x in cmul(zp(s, h), Lm[j - 1], h)])
        for j in range(1, n + 1):
            acc = [0] * h
            for si, s in enumerate(T):
                Lm = layers([x for i, x in enumerate(T) if i != si], h)
                acc = add(acc, cmul(zp(s, h), Lm[j - 1], h))
            okb = okb and acc == [j * x for x in L[j]]
        okt = True
        if h == 16:
            for t in (2, 3):
                for j in (t, t + 1, t + 4):
                    if j > n: continue
                    acc = [0] * h
                    for G in itertools.combinations(range(n), t):
                        zg = unit(h)
                        for i in G: zg = cmul(zg, zp(T[i], h), h)
                        acc = add(acc, cmul(zg, layers([x for i, x in enumerate(T) if i not in G], h)[j - t], h))
                    okt = okt and acc == [comb(j, t) * x for x in L[j]]
        print(f"h={h} d={d}: (a) flip = Blaschke factor, e_j(T') = e_j(T) − 2ζ^s e_(j−1)(T∖s), all layers: {oka}; (b) Euler Σ_s ζ^s e_(j−1)(T∖s) = j e_j(T): {okb}; t-fold Σ_(|G|=t) ζ^ΣG e_(j−t)(T∖G) = C(j,t) e_j(T): {okt}  [{time.time()-t0:.0f}s]", flush=True)
        check(oka and okb and okt, f"Blaschke/Euler h={h} d={d}")
# ---------- (c) the eigen-equation ----------
for h, ds in ((16, (8, 4, 6)), (32, (16, 12))):
    for d in ds:
        V = [v for v in range(h) if v not in (0, d)]; n = len(V); okc = True
        for _ in range(3):
            eps = [random.randint(0, 1) for _ in V]
            L = layers([V[i] + (h if eps[i] else 0) for i in range(n)], h)
            for j in range(1, n + 1):
                acc = [0] * h
                for i in range(n):
                    e2 = eps[:]; e2[i] ^= 1
                    acc = add(acc, layers([V[q] + (h if e2[q] else 0) for q in range(n)], h)[j])
                okc = okc and acc == [(n - 2 * j) * x for x in L[j]]
        print(f"h={h} d={d} n={n}: (c) Σ_s e_j(T^(s)) = (n − 2j)·e_j(T) on random sections, all layers: {okc}  [{time.time()-t0:.0f}s]", flush=True)
        check(okc, f"eigen-equation h={h} d={d}")
# ---------- (d), (e) the full Walsh transform at h = 8 ----------
h = 8
for d in (4, 2, 3):
    V = [v for v in range(h) if v not in (0, d)]; n = len(V)
    okd = True; oke = True; levels = set()
    for j in range(1, n):
        F = {}
        for mask in range(1 << n):
            F[mask] = layers([V[i] + (h if (mask >> i) & 1 else 0) for i in range(n)], h)[j]
        for S in range(1 << n):
            coef = [0] * h
            for mask in range(1 << n):
                sgn = -1 if bin(S & mask).count('1') & 1 else 1
                coef = add(coef, [sgn * x for x in F[mask]])
            if any(coef):
                levels.add(bin(S).count('1') - j)
                if bin(S).count('1') != j: okd = False
        # (e) the same statement in the banked ladder constants
        for hh in range(1 << n):
            up = [0] * h
            for G in range(1 << n):
                if G & hh != hh: continue
                Gl = [V[i] for i in range(n) if (G >> i) & 1]
                if j - len(Gl) < 0: continue
                zg = unit(h)
                for x in Gl: zg = cmul(zg, zp(x, h), h)
                cG = cmul(zg, layers([v for v in V if v not in Gl], h)[j - len(Gl)], h)
                up = add(up, [((-1) ** bin(G).count('1')) * x for x in cG])
            if bin(hh).count('1') != j and any(up): oke = False
    print(f"h={h} d={d}: (d) full Walsh transform over all {1<<n} sections, every layer: support levels − j = {sorted(levels)}, i.e. level exactly j: {okd}; (e) the alternating up-sum Σ_(G⊇H)(−1)^|G| c_G vanishes for every |H| ≠ j: {oke}  [{time.time()-t0:.0f}s]", flush=True)
    check(okd and oke, f"Walsh support h={h} d={d}")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
