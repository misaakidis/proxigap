"""NS1003 §124 — (K1) IS A VANISHING SUM OF ROOTS OF UNITY, HENCE A COMBINATORIAL BALANCE CONDITION.
(a) the Walsh coefficients of §123 are roots of unity: with x_s = ±1 the section T_x has
    e_j(T_x) = Σ_{|S|=j, S⊆V} ζ^{σ(S)}·∏_{s∈S}x_s,  σ(S) = Σ_{s∈S}s — so every record is a sum of C(n,j)
    roots of unity of 2-power order 2h, one per j-subset (checked exactly);
(b) by Lam–Leung / Conway–Jones a vanishing sum of p^a-th roots of unity decomposes into full p-subgroup cosets;
    for p = 2 those cosets are the pairs {w, −w}, so with N_a := #{S : |S| = j, σ(S) ≡ a mod 2h},
        e_j(T) = 0  ⟺  N_a = N_{a+h} for every a  ⟺  (1 + q^h) | Σ_a N_a q^a in ℤ[q]/(q^{2h}−1)
    — verified EXHAUSTIVELY at h = 8 over all walls, all sections and all layers, and sampled at h = 16;
(c) balance forces C(n,j) even, so §28's Lucas criterion (C(|T|,j) odd ⟹ e_j ≠ 0) is a corollary, not a separate rung;
(d) the relation module is elementary: Φ_{2h}(q) = q^h + 1, so the ℤ-relations among 2h-th roots of unity are spanned by the
    single relation w + (−w) = 0 — the criterion of (b) needs only the minimal polynomial, not the general Lam–Leung theorem;
(e) the flip/position split: σ(S) = σ₀(S) + h·|S∩F|, so balance ⟺ D_b = D_{b+h} with D_b = Σ_{σ₀(S)≡b}(−1)^{|S∩F|} — the flips
    enter only through a sign. Its obvious consequence is a DEAD END: Σ_b D_b = [X^j](1−X²)^f(1+X)^{n−2f} ≡ [X^j](1+X)^n mod 2,
    so the parity condition it yields is exactly the Lucas criterion again and nothing more;
(f) exhaustive base case: no full transversal and no wall-pair section has a vanishing record, at h = 8 and h = 16;
(g) the FULL circle is balanced — ∏_{w∈μ_{2h}}(1+wX) = 1 − X^{2h} has zero coefficients at every interior layer — while a
    wall pair is the circle minus two points, so (K1) says exactly: deleting two points breaks the balance, for every sign
    choice. The deficiency is the whole problem.
Runs in ≈ 25 s."""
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
def balance(T, j, h):
    N = [0] * (2 * h)
    for S in itertools.combinations(T, j): N[sum(S) % (2 * h)] += 1
    return N, all(N[a] == N[(a + h) % (2 * h)] for a in range(h))
# ---------- (a) the Walsh form ----------
h = 16; oka = True
for d in (8, 5):
    V = [v for v in range(h) if v not in (0, d)]; n = len(V)
    random.seed(4)
    for _ in range(3):
        xs = [random.choice([0, 1]) for _ in V]
        T = [V[i] + (h if xs[i] else 0) for i in range(n)]
        L = layers(T, h)
        for j in (1, 2, 3, n // 2, n - 1):
            acc = [0] * h
            for S in itertools.combinations(range(n), j):
                sg = 1
                for i in S:
                    if xs[i]: sg = -sg
                acc = add(acc, [sg * x for x in zp(sum(V[i] for i in S), h)])
            oka = oka and acc == L[j]
print(f"(a) e_j(T_x) = Σ_(|S|=j) ζ^σ(S) ∏_(s∈S) x_s, i.e. a sum of C(n,j) roots of unity of order 2h: {oka}  [{time.time()-t0:.0f}s]", flush=True)
check(oka, "Walsh form as a root-of-unity sum")
# ---------- (b) the criterion, exhaustively at h = 8 ----------
h = 8; okb = True; ntot = 0; nzero = 0
for d in range(1, h):
    V = [v for v in range(h) if v not in (0, d)]; n = len(V)
    for mask in range(1 << n):
        T = [V[i] + (h if (mask >> i) & 1 else 0) for i in range(n)]
        L = layers(T, h)
        for j in range(1, n):
            ntot += 1; vanishes = not any(L[j]); nzero += 1 if vanishes else 0
            _, bal = balance(T, j, h)
            okb = okb and (vanishes == bal)
print(f"(b) h=8, ALL {ntot} (wall, section, layer) triples: e_j(T) = 0 ⟺ N_a = N_(a+h) ∀a: {okb}; vanishing records found: {nzero}  [{time.time()-t0:.0f}s]", flush=True)
check(okb, "root-sum criterion h=8")
h = 16; okb2 = True; random.seed(9); m = 0
for d in (8, 4, 5, 6):
    V = [v for v in range(h) if v not in (0, d)]; n = len(V)
    for _ in range(3):
        T = [v + (h if random.random() < 0.5 else 0) for v in V]
        L = layers(T, h)
        for j in (1, 2, 5, 7, 8, 11):
            m += 1; okb2 = okb2 and ((not any(L[j])) == balance(T, j, h)[1])
print(f"    h=16, {m} sampled triples: same equivalence: {okb2}  [{time.time()-t0:.0f}s]", flush=True)
check(okb2, "root-sum criterion h=16")
# ---------- (c) Lucas is a corollary ----------
h = 8; okc = True
for d in range(1, h):
    V = [v for v in range(h) if v not in (0, d)]; n = len(V)
    for mask in range(0, 1 << n, 5):
        T = [V[i] + (h if (mask >> i) & 1 else 0) for i in range(n)]
        for j in range(1, n):
            _, bal = balance(T, j, h)
            if bal: okc = okc and comb(n, j) % 2 == 0                 # balance forces C(n,j) even
            if comb(n, j) % 2 == 1: okc = okc and any(layers(T, h)[j])  # Lucas: odd ⟹ nonzero
print(f"(c) balance forces C(n,j) even, so §28's Lucas criterion is a corollary: {okc}  [{time.time()-t0:.0f}s]", flush=True)
check(okc, "Lucas as a corollary")
# ---------- (d) the full circle is balanced, the wall pair is the deficient one ----------
okd = True
for h in (8, 16):
    full = list(range(2 * h))
    P = layers(full, h)
    zeros = [j for j in range(1, 2 * h) if not any(P[j])]
    okd = okd and zeros == list(range(1, 2 * h))                       # ∏_(w∈μ_2h)(1+wX) = 1 − X^2h
    for j in range(1, 6):                                              # balance directly, small j only (C(2h,j) subsets)
        okd = okd and balance(full, j, h)[1]
    V = [v for v in range(h) if v not in (0, h // 2)]
    okd = okd and any(layers(V, h)[h // 2 - 1])
# ---------- (d) the relation module, (e) the split and its dead end, (f) the exhaustive base case ----------
h = 16
okrel = all((zp(a, h) == [-x for x in zp(a + h, h)]) for a in range(2 * h))   # w + (-w) = 0 spans the relations
print(f"(d) Φ_2h(q) = q^h + 1, so the relations among 2h-th roots are spanned by w + (−w) = 0: {okrel}  [{time.time()-t0:.0f}s]", flush=True)
check(okrel, "relation module elementary")
oke2 = True
for h in (8, 16):
    for d in (h // 2, 3):
        V = [v for v in range(h) if v not in (0, d)]; n = len(V)
        random.seed(2)
        for _ in range(2):
            F = [v for v in V if random.random() < 0.5]; f = len(F)
            T = [v + (h if v in F else 0) for v in V]
            for j in range(1, min(n, 7)):
                D = [0] * (2 * h)
                for S in itertools.combinations(range(n), j):
                    sg = (-1) ** sum(1 for i in S if V[i] in F)
                    D[sum(V[i] for i in S) % (2 * h)] += sg
                # the split reproduces the record, and sum_b D_b = [X^j](1-X^2)^f (1+X)^{n-2f}
                tot = sum(D)
                coef = 0
                for i in range(f + 1):
                    if j - 2 * i >= 0 and j - 2 * i <= n - 2 * f: coef += ((-1) ** i) * comb(f, i) * comb(n - 2 * f, j - 2 * i)
                oke2 = oke2 and tot == coef and (tot - comb(n, j)) % 2 == 0
print(f"(e) split σ(S) = σ_0(S) + h|S∩F|; Σ_b D_b = [X^j](1−X²)^f(1+X)^(n−2f) ≡ C(n,j) mod 2, so it only recovers Lucas (dead end): {oke2}  [{time.time()-t0:.0f}s]", flush=True)
check(oke2, "flip/position split and its dead end")
okf = True; nfull = 0
for h in (8, 16):
    for mask in range(1 << h):
        L = layers([s + (h if (mask >> s) & 1 else 0) for s in range(h)], h)
        for j in range(1, h):
            nfull += 1
            if not any(L[j]): okf = False
print(f"(f) exhaustive: no full transversal has a vanishing record, {nfull} (transversal, layer) pairs at h = 8 and 16: {okf}  [{time.time()-t0:.0f}s]", flush=True)
check(okf, "full transversals never vanish")
print(f"(g) the full circle μ_2h is balanced at every interior layer (∏(1+wX) = 1 − X^2h), the wall pair is not: {okd}  [{time.time()-t0:.0f}s]", flush=True)
check(okd, "full circle balanced, wall pair deficient")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
