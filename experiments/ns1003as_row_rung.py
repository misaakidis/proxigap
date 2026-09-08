"""NS1003 §78 — THE ROW RUNG: CHEBOTAREV'S MECHANISM ON THE ROW SIDE CLOSES (K1) AND (TOE) FOR EVERY FULL SECTION
AND EVERY AP-FOLD SET, WITH EXACT VALUATIONS.

Transposed bialternant:  det F_n[S, M] = a_δ(ζ^M) · s_{λ_S}(ζ^M),  λ_S = S − δ  (S ⊂ [0, n) sorted, |S| = m), and
s_{λ_S}(ζ^M) ≡ dim_{GL_m}(λ_S) = ∏_{s<s'}(s'−s) / ∏_{k<k'}(k'−k)  (mod (1−ζ)).
  (RR)  if Σ_{s<s'} v_2(s'−s) = Σ_{d<m}(m−d) v_2(d)  ("S has the interval profile") then, for EVERY column set M of m
        distinct residues, det F_n[S, M] ≠ 0 and v(det F_n[S, M]) = v(a_δ(ζ^M)) = Σ_{μ<μ'} 2^{v_2(μ'−μ)};
        on the (TOE) windows v(T_{q,j}(S)) = v(a_δ(ζ^M)) − v(a_δ(ζ^S)).
  (AP)  every S whose fold S mod h is a cyclic interval or an odd-step arithmetic progression of ℤ/h, with arbitrary top
        bits — in particular every full section (m = h) — has the interval profile.
Checks: (1) (AP) on all full sections at n = 16 and samples at n = 32, and on odd-step AP folds; (2) the exact valuation
of every Toeplitz window (widths ≤ 3) for interval-profile sets at n = 16, 32; (3) Bareiss over ℤ[ζ] on arbitrary column
sets; (4) coverage among pair-free sets, and the union with §77's column rung; (5) control: without the profile some
column set can be singular.  Runs in seconds."""
import sys, os, itertools, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec, val, mul, add, mono, v2
CAP = 10 ** 6
def one(L): return [1] + [0] * (L - 1)
def zero(L): return [0] * L
def scal(c, a): return [c * x for x in a]
def sub(a, b): return [x - y for x, y in zip(a, b)]
def det_ring(M, L):
    k = len(M)
    if k == 1: return list(M[0][0])
    out = zero(L)
    for c in range(k):
        if not any(M[0][c]): continue
        out = add(out, scal((-1) ** c, mul(M[0][c], det_ring([row[:c] + row[c + 1:] for row in M[1:]], L), L)))
    return out
def conj(x, a, L):
    out = zero(L)
    for i, c in enumerate(x):
        if c: out = add(out, mono(a * i, L, c))
    return out
def exact_div(a, b, L):
    bb = one(L)
    for t in range(3, 2 * L, 2): bb = mul(bb, conj(b, t, L), L)
    Nb = mul(b, bb, L); assert all(c == 0 for c in Nb[1:]) and Nb[0] != 0
    q = mul(a, bb, L); N = Nb[0]; assert all(c % N == 0 for c in q)
    return [c // N for c in q]
def det_bareiss(M, L):
    M = [list(r) for r in M]; n = len(M); sign = 1; prev = one(L)
    for k in range(n - 1):
        if not any(M[k][k]):
            sw = next((i for i in range(k + 1, n) if any(M[i][k])), None)
            if sw is None: return zero(L)
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = exact_div(sub(mul(M[i][j], M[k][k], L), mul(M[i][k], M[k][j], L)), prev, L)
        prev = M[k][k]
    d = M[n - 1][n - 1]
    return d if sign > 0 else [-c for c in d]
def profile(S): return sum(v2(abs(a - b)) for a, b in itertools.combinations(sorted(S), 2))
def interval_profile(m): return sum((m - d) * v2(d) for d in range(1, m))
def vand_val(S): return sum(2 ** v2(abs(a - b)) for a, b in itertools.combinations(sorted(S), 2))
def weyl_odd(m, q1, j): return sum(v2(m + c - r) - v2((q1 - c) + (j - r) + 1) for r in range(1, j + 1) for c in range(1, q1 + 1)) == 0
rng = random.Random(9); t0 = time.time()
for n in (16, 32):
    h = n // 2; L = h
    # (1) the (AP) corollary
    secs = list(itertools.product((0, 1), repeat=h)) if h == 8 else [tuple(rng.randint(0, 1) for _ in range(h)) for _ in range(300)]
    assert all(profile([v + h * b for v, b in zip(range(h), bits)]) == interval_profile(h) for bits in secs)
    ap = 0
    for m in range(2, h + 1):
        for a in range(1, h, 2):
            for b in range(h):
                V = sorted(set((b + a * i) % h for i in range(m)))
                if len(V) < m: continue
                S = [v + h * rng.randint(0, 1) for v in V]; assert profile(S) == interval_profile(m); ap += 1
    # (2) exact valuations on the Toeplitz windows; (3) arbitrary column sets by Bareiss
    cand = []
    for m in range(2, h + 1):
        pool = set(); tries = 0
        while len(pool) < 25 and tries < 20000:
            tries += 1; V = rng.sample(range(h), m); Sx = tuple(sorted(v + h * rng.randint(0, 1) for v in V))
            if profile(Sx) == interval_profile(m): pool.add(Sx)
        if m == h: pool = {tuple(v + h * rng.randint(0, 1) for v in range(h)) for _ in range(25)}
        cand += sorted(pool)
    win = 0; arb = 0
    for Sx in cand:
        m = len(Sx); E = erec(list(Sx), L); vS = vand_val(Sx)
        for q1 in (1, 2, 3):
            if q1 > m: continue
            for j in range(1, m):
                M = [mu for mu in range(m + q1) if not (m - j <= mu <= m - j + q1 - 1)]
                T = det_ring([[E[j + r - l] if 0 <= j + r - l <= m else zero(L) for l in range(q1)] for r in range(q1)], L)
                assert val(T, L) == vand_val(M) - vS, ("(RR) window", n, Sx, M); win += 1
        if m <= (8 if n == 16 else 6):
            for _ in range(4):
                M = rng.sample(range(n), m); D = det_bareiss([[mono(s * mu, L) for mu in M] for s in Sx], L)
                assert val(D, L) == vand_val(M), ("(RR) arbitrary M", n, Sx, M); arb += 1
    # (4) coverage
    rows = sets = union = wins = col = 0
    for m in range(2, h + 1):
        if n == 16: pool = [tuple(sorted(v + h * b for v, b in zip(V, bits))) for V in itertools.combinations(range(h), m) for bits in itertools.product((0, 1), repeat=m)]
        else:
            pool = set()
            while len(pool) < 200: V = rng.sample(range(h), m); pool.add(tuple(sorted(v + h * rng.randint(0, 1) for v in V)))
        for Sx in pool:
            sets += 1; r = (profile(Sx) == interval_profile(m)); rows += r
            for q1 in (1, 2, 3, 4):
                if q1 > m: continue
                for j in range(1, m):
                    wins += 1; c = weyl_odd(m, q1, j); col += c; union += (r or c)
    print(f"n={n}: (AP) full sections {len(secs)}/{len(secs)}, odd-step AP folds {ap}/{ap} have the interval profile; (RR) exact on {win} Toeplitz "
          f"windows and {arb} arbitrary column sets ({len(cand)} interval-profile sets); coverage: sets with the profile {rows}/{sets} = {100*rows/sets:.1f}%, "
          f"windows (widths ≤ 4) by the column rung {100*col/wins:.1f}%, by either rung {100*union/wins:.1f}%  [{time.time()-t0:.0f}s]", flush=True)
    if n == 16: assert (rows, sets) == (3904, 6544) and round(100 * union / wins, 1) == 78.0
# (5) control: pair-free sets WITHOUT the profile can have a singular minor for some column set (n = 16, m ≤ 3)
n = 16; h = 8; L = h; found = tried = 0; ex = None
for m in (2, 3):
    for Sx in itertools.combinations(range(n), m):
        if any((s + h) % n in Sx for s in Sx) or profile(Sx) == interval_profile(m): continue
        tried += 1
        for M in itertools.combinations(range(n), m):
            if val(det_bareiss([[mono(s * mu, L) for mu in M] for s in Sx], L), L) >= CAP: found += 1; ex = ex or (Sx, M); break
print(f"control n=16, m ≤ 3: pair-free sets without the profile {tried}, with a singular minor for some column set {found}, e.g. {ex}  [{time.time()-t0:.0f}s]")
assert found > 0
print(f"PASS ns1003as_row_rung  [{time.time()-t0:.0f}s]")
