"""NS1003 §77 — (TOE) AS RECTANGULAR SCHUR FUNCTIONS / DFT MINORS, AND THE 2-ADIC LADDER.

S ⊂ ℤ/n pair-free, n = 2h, |S| = m ≤ h; the ring ℤ[ζ_n] is represented by length-h integer lists (ζ^h = −1).
  (JT)   det(e_{j+r−l}(S))_{r,l=0..q} = s_{((q+1)^j)}(ζ^S)        [dual Jacobi–Trudi; checked against the h-side j×j
                                                                  determinant det(h_{q+1+r−l})]
  (BA)   s_λ(ζ^S)·a_δ(ζ^S) = det(ζ^{s_i μ_k}),  μ = λ + δ           [bialternant: the minor is a DFT minor F_n[S, M] with
                                                                  M = [0, m+q] ∖ [m−j, m−j+q]]
  (LAS)  s_λ(1 + c) = Σ_{μ ⊆ λ} D_{λμ} s_μ(c),  D_{λμ} = det(binom(λ_i+m−i, μ_j+m−j))   [Lascoux; c_s = ζ^s − 1]
  (PR)   D_{λ,∅} = dim_{GL_m}(λ) (hook-content); odd ⟹ s_λ(ζ^S) is a unit at (1 − ζ)
  (LAD)  with V = min_μ [h·v_2(D_{λμ}) + v(s_μ(c))]: an odd number of minimisers ⟹ v(s_λ(ζ^S)) = V; even ⟹ v > V
  (SGN)  for fixed fold V = S mod h, det F_n[S, M] is multilinear in the top-bit signs; depth 1 is sign-independent and the
         depth-2 layer is linear in the flipped set (mod 4)
Census: every rectangular minor (q+1 ≤ 4) of every pair-free S at n = 16 is nonzero; the ladder decides 98.9 % of them
(parity alone 33.7 %); depth (⌊v/h⌋) ≤ 2, and depth 2 occurs only at (m, q+1, j) = (8, 4, 4).  Sampled n = 32.
  (LAP)  the generalised-Laplace (decimation) expansion over the fold ties at its minimal valuation in ≈ 99.5 % of the windows,
         and every tie cancels — the conductor ladder is not a leading-term mechanism
Scratch runs (schur2.py, signpoly.py, laplace.py) extend the census to n = 64, full sign classes, n = 32 Laplace.  Runs in ≈ 3.5 minutes."""
import sys, os, itertools, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec, val, mul, add, mono, v2
from math import comb
CAP = 10 ** 6
def scal(c, a): return [c * x for x in a]
def sub(a, b): return [x - y for x, y in zip(a, b)]
def one(L): return [1] + [0] * (L - 1)
def zero(L): return [0] * L
def det_ring(M, L):
    k = len(M)
    if k == 0: return one(L)
    if k == 1: return list(M[0][0])
    out = zero(L)
    for c in range(k):
        if not any(M[0][c]): continue
        minor = [row[:c] + row[c + 1:] for row in M[1:]]
        out = add(out, scal((-1) ** c, mul(M[0][c], det_ring(minor, L), L)))
    return out
def det_int(M):
    M = [list(r) for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]
def erec_gen(alpha, L):
    P = [one(L)]
    for a in alpha:
        Q = [list(c) for c in P] + [zero(L)]
        for i, c in enumerate(P): Q[i + 1] = add(Q[i + 1], mul(c, a, L))
        P = Q
    return P
def hrec(E, k, L):
    H = [one(L)]
    for kk in range(1, k + 1):
        acc = zero(L)
        for i in range(1, min(kk, len(E) - 1) + 1):
            acc = add(acc, scal((-1) ** (i + 1), mul(E[i], H[kk - i], L)))
        H.append(acc)
    return H
def conj(mu): return [sum(1 for p in mu if p > i) for i in range(mu[0])] if mu else []
def schur_e(mu, E, L):
    mc = conj(mu); l = len(mc); m = len(E) - 1
    def e(i): return E[i] if 0 <= i <= m else zero(L)
    return det_ring([[e(mc[i] - i + k) for k in range(l)] for i in range(l)], L)
def weyl_dim(m, lam):
    num = 1; den = 1; lc = conj(lam)
    for r, lr in enumerate(lam, 1):
        for c in range(1, lr + 1):
            num *= (m + c - r); den *= (lr - c) + (lc[c - 1] - r) + 1
    assert num % den == 0
    return num // den
def lascoux_D(lam, mu, m):
    lam = list(lam) + [0] * (m - len(lam)); mu = list(mu) + [0] * (m - len(mu))
    return det_int([[comb(lam[i] + m - 1 - i, mu[j] + m - 1 - j) for j in range(m)] for i in range(m)])
def subparts(lam):
    lam = list(lam)
    def rec(i, prev):
        if i == len(lam): yield []; return
        for p in range(min(lam[i], prev), -1, -1):
            for rest in rec(i + 1, p): yield [p] + rest
    for mu in rec(0, lam[0] if lam else 0):
        while mu and mu[-1] == 0: mu.pop()
        yield tuple(mu)
def pairfree_sets(n, m, rng, cap):
    h = n // 2
    if comb(h, m) * 2 ** m <= cap:
        return [tuple(sorted(v + h * b for v, b in zip(V, bits)))
                for V in itertools.combinations(range(h), m) for bits in itertools.product((0, 1), repeat=m)]
    out = set()
    while len(out) < cap:
        V = rng.sample(range(h), m); out.add(tuple(sorted(v + h * rng.randint(0, 1) for v in V)))
    return sorted(out)
def vand(S, L):
    a = one(L)
    for i in range(len(S)):
        for k in range(i + 1, len(S)): a = mul(a, sub(mono(S[i], L), mono(S[k], L)), L)
    return a
def v2dim(m, q1, j):
    return sum(v2(m + c - r) - v2((q1 - c) + (j - r) + 1) for r in range(1, j + 1) for c in range(1, q1 + 1))
rng = random.Random(7); t0 = time.time()
# ---------- A. identities at n = 16 ----------
h = 8; n = 16; L = h; jt = dft = las = pr = 0
for m in range(2, 7):
    for S in rng.sample(pairfree_sets(n, m, rng, 10 ** 6), 12):
        E = erec(list(S), L); H = hrec(E, m + 4, L); C = erec_gen([sub(mono(s, L), one(L)) for s in S], L)
        for q1 in (1, 2, 3):
            for j in range(1, m):
                lam = tuple([q1] * j)
                D = det_ring([[E[j + r - l] if 0 <= j + r - l <= m else zero(L) for l in range(q1)] for r in range(q1)], L)
                assert D == schur_e(lam, E, L)
                if j <= 3:
                    Mh = [[H[q1 + r - l] if 0 <= q1 + r - l <= m + 4 else zero(L) for l in range(j)] for r in range(j)]
                    assert D == det_ring(Mh, L), ("JT", S, q1, j); jt += 1
                if m <= 5:
                    lamp = list(lam) + [0] * (m - j); ex = [lamp[k] + m - 1 - k for k in range(m)]
                    A = det_ring([[mono(s * ex[k], L) for k in range(m)] for s in S], L)
                    Vd = det_ring([[mono(s * (m - 1 - k), L) for k in range(m)] for s in S], L)
                    assert A == mul(D, Vd, L), ("bialternant", S, q1, j); dft += 1
                    rhs = zero(L)
                    for mu in subparts(lam):
                        rhs = add(rhs, scal(lascoux_D(lam, mu, m), schur_e(mu, C, L) if mu else one(L)))
                    assert D == rhs, ("Lascoux", S, lam); las += 1
                    assert lascoux_D(lam, (), m) == weyl_dim(m, lam); pr += 1
print(f"A. n=16: (JT) e-side = h-side on {jt} minors; (BA) s_λ·a_δ = det(ζ^(sμ)) on {dft}; (LAS) on {las}; D_(λ,∅) = dim on {pr}  [{time.time()-t0:.0f}s]", flush=True)
# ---------- B. census ----------
def census(n, per_m, q1s, label):
    h = n // 2; L = h
    tot = zero_ = par = decided = tie = 0; rung_hist = {}; depth_hist = {}; deep = {}; Dcache = {}
    for m in range(3, h + 1):
        sets = pairfree_sets(n, m, rng, per_m)
        if len(sets) > per_m: sets = rng.sample(sets, per_m)
        for S in sets:
            E = erec(list(S), L); C = erec_gen([sub(mono(s, L), one(L)) for s in S], L); smu = {}
            for q1 in q1s:
                for j in range(1, m):
                    lam = tuple([q1] * j); D = schur_e(lam, E, L); v = val(D, L); tot += 1
                    if v >= CAP: zero_ += 1; continue
                    d = v // h; depth_hist[(q1, d)] = depth_hist.get((q1, d), 0) + 1
                    if d >= 2: deep[(m, q1, j)] = deep.get((m, q1, j), 0) + 1
                    best = None; cnt = 0; rung = 0
                    for mu in subparts(lam):
                        key = (m, lam, mu)
                        if key not in Dcache: Dcache[key] = lascoux_D(lam, mu, m)
                        Dl = Dcache[key]
                        if Dl == 0: continue
                        if mu not in smu: smu[mu] = val(schur_e(mu, C, L), L) if mu else 0
                        w = h * v2(Dl) + smu[mu]
                        if w >= CAP: continue
                        if best is None or w < best: best, cnt, rung = w, 1, sum(mu)
                        elif w == best: cnt += 1; rung = max(rung, sum(mu))
                    if cnt % 2 == 1:
                        assert v == best, ("ladder", n, S, lam, v, best, cnt); decided += 1
                        rung_hist[rung] = rung_hist.get(rung, 0) + 1; par += (rung == 0)
                    else:
                        assert v > best, ("ladder tie", n, S, lam, v, best, cnt); tie += 1
    print(f"B. {label}: {tot} rectangular minors (q+1 in {list(q1s)}), zero: {zero_}; ladder decides {decided} ({100*decided/tot:.1f}%), "
          f"parity rung alone {par} ({100*par/tot:.1f}%), even-count ties {tie}; rung histogram {dict(sorted(rung_hist.items()))}  [{time.time()-t0:.0f}s]", flush=True)
    print(f"   depth histogram (q+1, ⌊v/h⌋): {dict(sorted(depth_hist.items()))};  depth ≥ 2 at (m, q+1, j): {dict(sorted(deep.items()))}", flush=True)
    return tot, zero_, decided, par, tie, depth_hist, deep
tot, zero_, decided, par, tie, dh, deep = census(16, 10 ** 6, (1, 2, 3, 4), "n=16 exhaustive")
assert tot == 113280 and zero_ == 0 and decided == 112000 and par == 38176 and tie == 1280
assert max(d for (_, d) in dh) == 2 and set(deep) == {(8, 4, 4)} and deep[(8, 4, 4)] == 256
tot, zero_, decided, par, tie, dh, deep = census(32, 20, (1, 2, 3), "n=32 sample 20/m")
assert zero_ == 0 and max(d for (_, d) in dh) <= 2
# ---------- C. the sign polynomial at n = 32 ----------
n = 32; h = 16; L = h
for m in (6, 8):
    V = sorted(rng.sample(range(h), m)); cls = {}
    for bits in itertools.product((0, 1), repeat=m):
        S = [v + h * b for v, b in zip(V, bits)]; cls[bits] = (erec(S, L), vand(S, L))
    assert len({val(A, L) for (E, A) in cls.values()}) == 1          # v(a_δ) is sign-independent
    lin = 0; tot = 0
    for q1 in (1, 2):
        for j in range(1, m):
            P = {}
            for bits, (E, A) in cls.items():
                D = det_ring([[E[j + r - l] if 0 <= j + r - l <= m else zero(L) for l in range(q1)] for r in range(q1)], L)
                P[bits] = mul(D, A, L)
            assert len({all(c % 2 == 0 for c in P[b]) for b in P}) == 1  # depth 1 is sign-independent
            base = (0,) * m; C = []
            for s in range(m):
                e = [0] * m; e[s] = 1; d = sub(P[base], P[tuple(e)]); assert all(c % 2 == 0 for c in d); C.append([c // 2 for c in d])
            for b in P:
                lhs = sub(P[base], P[b]); rhs = zero(L)
                for s in range(m):
                    if b[s]: rhs = add(rhs, scal(2, C[s]))
                tot += 1; lin += all((x - y) % 4 == 0 for x, y in zip(lhs, rhs))
    assert lin == tot
    print(f"C. n=32 m={m} V={V}: 2^{m} lifts; v(a_δ) and depth 1 sign-independent; depth-2 layer linear in the flips {lin}/{tot}  [{time.time()-t0:.0f}s]", flush=True)
# ---------- D. parity-rung coverage at the prize base ----------
cover = {}
for q1 in (1, 2, 3, 4):
    cov = tot = 0; bym = {}
    for m in range(2, 129):
        for j in range(1, m):
            tot += 1; ok = (v2dim(m, q1, j) == 0); cov += ok; bym[m] = bym.get(m, 0) + ok
    cover[q1] = (cov, tot, bym[127], bym[128])
    print(f"D. parity rung, m ≤ 128, q+1 = {q1}: {cov}/{tot} = {100*cov/tot:.1f}% of (m, j) windows; m = 127: {bym[127]}/126; m = 128: {bym[128]}/127", flush=True)
assert cover[1][2] == 126 and cover[1][3] == 0 and all(cover[q][3] == 0 for q in cover)
# ---------- E. the conductor ladder (generalised Laplace over the fold) ties ----------
def dft_minor(rows, cols, n, L): return det_ring([[mono(r * c, L) for c in cols] for r in rows], L)
n = 16; h = 8; L = h; Lh = h // 2; lap = {}
for m in range(2, 6):
    for S in pairfree_sets(n, m, rng, 10 ** 6):
        V = [s % h for s in S]
        for q in (0, 1):
            if q + 1 > m: continue
            for j in range(1, m):
                M = [mu for mu in range(m + q + 1) if not (m - j <= mu <= m - j + q)]
                Me = [mu // 2 for mu in M if mu % 2 == 0]; Mo = [(mu - 1) // 2 for mu in M if mu % 2 == 1]
                vals = []
                for R in itertools.combinations(range(m), len(Me)):
                    Rc = [i for i in range(m) if i not in R]
                    va = val(dft_minor([V[i] for i in R], Me, h, Lh), Lh); vb = val(dft_minor([V[i] for i in Rc], Mo, h, Lh), Lh)
                    if va < CAP and vb < CAP: vals.append(2 * (va + vb))
                best = min(vals); cnt = vals.count(best); vD = val(dft_minor(list(S), M, n, L), L)
                key = (q + 1, cnt == 1); st = lap.setdefault(key, [0, 0]); st[0] += 1; st[1] += (vD == best)
                assert vD < CAP and (vD == best if cnt == 1 else vD > best), ("Laplace", S, M, vals, vD)
for key in sorted(lap):
    print(f"E. n=16 width {key[0]}, minimal Laplace term {'unique' if key[1] else 'tied  '}: {lap[key][0]} windows, v(det) = min in {lap[key][1]}, cancellation in the rest  [{time.time()-t0:.0f}s]", flush=True)
assert all(lap[k][1] == 0 for k in lap if not k[1]) and all(lap[k][1] == lap[k][0] for k in lap if k[1])
print(f"PASS ns1003ar_rectangular_schur  [{time.time()-t0:.0f}s]")
