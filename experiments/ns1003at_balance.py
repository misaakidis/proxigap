"""NS1003 §79 — THE ROW RUNG IN OCCUPANCY FORM: BALANCED FOLDS, THE COMPLEMENT DUALITY, THE CARRY VALUATION OF
EVERY RECORD OF A BALANCED FOLD, AND THE ONE-MOVE RECURSION.

pr(X) := Σ_{x<x'} v_2(x'−x) = Σ_{t≥1} Σ_{c mod 2^t} C(n_c^{(t)}, 2)   (n_c^{(t)} = occupancy of the class c mod 2^t),
so pr(X) ≥ pr([0,m)) with equality iff X is 2-adically BALANCED (every class mod 2^t holds ⌊m/2^t⌋ or ⌈m/2^t⌉ points);
v_2(dim_{GL_m} λ_S) = pr(S) − pr([0,m)) = Σ_t imb_t(S) (the total imbalance).  On the fold ℤ/h: pr(V) − pr([0,m)) =
pr(W) − pr([0,h−m)) for W = ℤ/h ∖ V (complement duality).
(CV) balanced fold ⟹ v(e_t(S)) = v_𝔭([m choose t]_ζ) = Σ_{a: carry into digit a of t+(m−t)} 2^{a−1} < h: every record of a
     balanced fold is odd (depth 0), at every 2-power conductor.
(OM) one-move recursion: e_t(S) = e_t(S') − (ζ^{s''} − ζ^s) e_{t−1}(S∖s) for S' = S∖s ∪ s''; if S∖s and S' are balanced
     and c(m,t) ≠ 2^a + c(m−1,t−1) (a = v_2(s''−s)) then v(e_t(S)) = min of the two — exact and finite.
Runs in well under a minute."""
import sys, os, itertools, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec, val, mul, add, mono, v2
from math import comb
CAP = 10 ** 6
def pr(X): return sum(v2(abs(a - b)) for a, b in itertools.combinations(sorted(X), 2))
def occ(X, t):
    cnt = {}
    for x in X: cnt[x % 2 ** t] = cnt.get(x % 2 ** t, 0) + 1
    return cnt
def occ_pr(X, tmax): return sum(sum(comb(c, 2) for c in occ(X, t).values()) for t in range(1, tmax + 1))
def balanced(X, m, tmax):
    return all(set(occ(X, t).values()) <= {m // 2 ** t, -(-m // 2 ** t)} and (len(occ(X, t)) == min(m, 2 ** t) or m // 2 ** t == 0) for t in range(1, tmax + 1)) and pr(X) == pr(range(m))
def carry_val(m, t):   # v_p([m choose t]_zeta) = sum over carries of t + (m - t) into digit a of 2^(a-1)
    return sum(2 ** (a - 1) for a in range(1, m.bit_length() + 1) if (m >> a) - (t >> a) - ((m - t) >> a) == 1)
rng = random.Random(5); t0 = time.time()
for n in (16, 32):
    h = n // 2; L = h; k = n.bit_length() - 1
    # (1) occupancy form, minimality, balance criterion, complement duality on the fold
    chk = 0
    for m in range(1, h + 1):
        folds = itertools.combinations(range(h), m) if n == 16 else [tuple(sorted(rng.sample(range(h), m))) for _ in range(150)]
        for V in folds:
            assert pr(V) == occ_pr(V, k - 2) and pr(V) >= pr(range(m))
            assert (pr(V) == pr(range(m))) == balanced(V, m, k - 2)
            W = [x for x in range(h) if x not in V]
            def prh(X): return sum(v2((a - b) % h) for a, b in itertools.combinations(sorted(X), 2)) if len(X) > 1 else 0
            assert prh(V) - prh(range(m)) == prh(W) - prh(range(h - m)); chk += 1
    # (2) (CV): balanced folds have carry valuations, all < h
    cv = 0; sets_bal = 0; sets_all = 0; om = 0; om_sets = 0; tie_only = 0
    for m in range(2, h + 1):
        pool = ([tuple(sorted(v + h * b for v, b in zip(V, bits))) for V in itertools.combinations(range(h), m) for bits in itertools.product((0, 1), repeat=m)]
                if n == 16 else sorted({tuple(sorted(v + h * rng.randint(0, 1) for v in rng.sample(range(h), m))) for _ in range(120)}))
        for Sx in pool:
            sets_all += 1; V = [s % h for s in Sx]; E = erec(list(Sx), L)
            if balanced(V, m, k - 2):
                sets_bal += 1
                for t in range(1, m):
                    c = carry_val(m, t); assert c < h and val(E[t], L) == c, ("(CV)", n, Sx, t, val(E[t], L), c); cv += 1
                continue
            # (3) (OM): S∖s balanced, two balanced completions at distinct 2-adic distances
            covered = False; tied = False
            for s in Sx:
                rest = [x for x in Sx if x != s]; Vr = [x % h for x in rest]
                if not balanced(Vr, m - 1, k - 2): continue
                comps = [s2 for s2 in range(n) if s2 % h not in Vr and s2 % h != s % h and balanced(Vr + [s2 % h], m, k - 2)]
                if not comps: continue
                Er = erec(rest, L)
                for t in range(1, m):
                    ok = False
                    for s2 in comps:
                        a = v2(abs(s2 - s) % h) if (s2 - s) % h else k - 1
                        c1 = carry_val(m, t); c2 = 2 ** a + carry_val(m - 1, t - 1)
                        if c1 != c2:
                            assert val(E[t], L) == min(c1, c2), ("(OM)", n, Sx, s, s2, t); ok = True; break
                    if not ok: tied = True
                covered = True; break
            om += covered; tie_only += (covered and tied)
    print(f"n={n}: occupancy/duality on {chk} folds; (CV) {cv} records of {sets_bal} balanced-fold sets (of {sets_all}) have the carry valuation (< h); "
          f"(OM) sets one move from balanced: {om} (every window decided in {om - tie_only} of them)  [{time.time()-t0:.0f}s]", flush=True)
    if n == 16: assert (sets_all, sets_bal) == (6544, 3904)
# (4) doubly-even pairs at n = 16: the excess over the row-trivial bound (measurement)
n = 16; h = 8; L = h; k = 4
def zero(L): return [0] * L
def scal(c, a): return [c * x for x in a]
def det_ring(M, L):
    kk = len(M)
    if kk == 1: return list(M[0][0])
    out = zero(L)
    for c in range(kk):
        if not any(M[0][c]): continue
        out = add(out, scal((-1) ** c, mul(M[0][c], det_ring([row[:c] + row[c + 1:] for row in M[1:]], L), L)))
    return out
def vand_val(X): return sum(2 ** v2(abs(a - b)) for a, b in itertools.combinations(sorted(X), 2))
hist = {}; both = tot = 0
for m in range(2, h + 1):
    for V in itertools.combinations(range(h), m):
        for bits in itertools.product((0, 1), repeat=m):
            Sx = tuple(sorted(v + h * b for v, b in zip(V, bits))); E = erec(list(Sx), L); imbS = pr(Sx) - pr(range(m))
            for q1 in (1, 2, 3):
                if q1 > m: continue
                for j in range(1, m):
                    M = [mu for mu in range(m + q1) if not (m - j <= mu <= m - j + q1 - 1)]; imbM = pr(M) - pr(range(m)); tot += 1
                    if imbS == 0 or imbM == 0: continue
                    both += 1
                    T = det_ring([[E[j + r - l] if 0 <= j + r - l <= m else zero(L) for l in range(q1)] for r in range(q1)], L)
                    vT = val(T, L); assert vT < CAP; ex = vT - (vand_val(M) - vand_val(Sx))
                    d = hist.setdefault(imbS, {}); d[ex] = d.get(ex, 0) + 1
print(f"n=16: doubly-even pairs {both}/{tot} (widths ≤ 3), all nonzero; excess v(T) − [v(a_δ(M)) − v(a_δ(S))] by imb(S):")
for key in sorted(hist): print(f"   imb(S)={key}: {sum(hist[key].values())} pairs, excess ∈ {sorted(hist[key])}")
print(f"PASS ns1003at_balance  [{time.time()-t0:.0f}s]")
