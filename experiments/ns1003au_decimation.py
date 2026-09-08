"""NS1003 §80 — THE DECIMATION MERGE WITH THE ROW RUNG ONE LEVEL DOWN: EXACT WHERE IT DECIDES, BUT IT DECIDES ONLY
A THIRD TO A HALF OF THE WINDOWS — TIES ARE STRUCTURAL.

S = S_0 ⊔ S_1 (even/odd), S_0' = S_0/2, S_1' = (S_1−1)/2 ⊂ ℤ/h are pair-free at conductor h, and
E_S(X) = E_{S_0'}(X)·E_{S_1'}(ζ_n X).  Hence e_t(S) = Ev + ζ_n·Od with Ev, Od ∈ ℤ[ζ_h]:
Ev = Σ_{l even} a_{t−l} b_l ζ_h^{l/2},  Od = Σ_{l odd} a_{t−l} b_l ζ_h^{(l−1)/2},  a_i = e_i(S_0'), b_l = e_l(S_1').
If both sub-folds are balanced (§79) every term has the carry valuation 2[c(m_0,t−l) + c(m_1,l)] (conductor-n units);
an ODD number of minimal terms in Ev (resp. Od) with minimum ≤ the other part's minimum decides v(e_t(S)) exactly.
Checks: the combinatorial coverage of that criterion for all (m_0, m_1, t) at h ≤ 64, and exactness on real sets at
n = 32, 64.  Runs in ≈ 10 s."""
import sys, os, itertools, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec, val, v2
CAP = 10 ** 6
def carry_val(m, t):
    if t < 0 or t > m: return CAP
    return sum(2 ** (a - 1) for a in range(1, m.bit_length() + 1) if (m >> a) - (t >> a) - ((m - t) >> a) == 1)
def part(m0, m1, t, parity):
    best = CAP; cnt = 0
    for l in range(parity, min(t, m1) + 1, 2):
        if t - l > m0: continue
        w = carry_val(m0, t - l) + carry_val(m1, l)
        if w >= CAP: continue
        if w < best: best, cnt = w, 1
        elif w == best: cnt += 1
    return best, cnt
def merge(m0, m1, t):
    ev, cev = part(m0, m1, t, 0); od, cod = part(m0, m1, t, 1)
    if cev % 2 == 1 and (ev < od or (ev == od and cod % 2 == 0)): return True, 2 * ev
    if cod % 2 == 1 and (od < ev or (od == ev and cev % 2 == 0)): return True, 2 * od
    return False, 2 * min(ev, od)
t0 = time.time(); cov = {}
for h in (8, 16, 32, 64):
    tot = dec = 0; undecided = set()
    for m0 in range(1, h // 2 + 1):
        for m1 in range(1, h // 2 + 1):
            for t in range(1, m0 + m1):
                tot += 1; d, v = merge(m0, m1, t); dec += d
                if not d: undecided.add((m0, m1))
    cov[h] = round(100 * dec / tot, 1)
    print(f"h={h} (n={2*h}): {tot} triples (m_0, m_1, t), decided {dec} ({cov[h]}%); undecided pairs (m_0, m_1): {len(undecided)}, e.g. {sorted(undecided)[:3]}", flush=True)
assert cov[8] == 62.5 and cov[16] == 57.8 and cov[32] == 49.2 and cov[64] == 40.8
def pr(X): return sum(v2(abs(a - b)) for a, b in itertools.combinations(sorted(X), 2))
def balanced(X, m): return pr(X) == pr(range(m)) if m >= 2 else True
rng = random.Random(8)
for n in (32, 64):
    h = n // 2; L = h; ok = tie = 0; sets = 0
    for m0 in range(1, h // 2 + 1):
        for m1 in range(1, h // 2 + 1):
            if m0 + m1 > h: continue
            for _ in range(4 if n == 32 else 2):
                V0 = sorted(rng.sample(range(h // 2), m0)); V1 = sorted(rng.sample(range(h // 2), m1))
                if not (balanced(V0, m0) and balanced(V1, m1)): continue
                Sx = sorted([2 * v + h * rng.randint(0, 1) for v in V0] + [2 * v + 1 + h * rng.randint(0, 1) for v in V1])
                E = erec(Sx, L); sets += 1
                for t in range(1, m0 + m1):
                    d, v = merge(m0, m1, t); vt = val(E[t], L)
                    if d: assert vt == v, ("merge", n, Sx, t, vt, v); ok += 1
                    else: assert vt > v, ("tie bound", n, Sx, t, vt, v); tie += 1
    print(f"n={n}: {sets} sets with both sub-folds balanced: {ok} windows decided with the exact valuation, {tie} tied (bound holds)  [{time.time()-t0:.0f}s]", flush=True)
    assert ok > 0 and tie > 0
print(f"PASS ns1003au_decimation  [{time.time()-t0:.0f}s]")
