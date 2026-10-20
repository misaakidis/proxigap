#!/usr/bin/env python3
"""o026uo_ratio_transfer.py -- round note section 180: the Markov transfer lemma for families of bad challenges given as
ratios of algebraic integers of bounded house, and the challenge value of the level-2 line in closed form at every margin.

Notation (direction note): cell (N, a), rate 1/2, syndrome length D = N/2, t = D - a error points, T' = T u {1} (multiset),
t' = t + 1, V_{T'}(x) = sum v'_j x^j = A'(x^2) + x B'(x^2) the monic error locator, e_j = e_j(T'), y = zeta_N (the odd point),
m = D/2 - 1, x_0 a square root of y.  The line is the level-2 pull-back line with carrier x - 1 of ns1011 T2 / o026gb.
House of alpha in Z[zeta] = max over complex embeddings of |sigma(alpha)|.

CLAIMS (each an assert; exact arithmetic in Z[zeta_N] unless stated):
 R1 [P] rows of the syndrome window, every margin: U_j = y^floor(j/2) (B'(y) if j even else A'(y)),
        W_j = v'_{1-j} + zeta^m v'_{t'+a-2-j}.  Checked on every t-set at (16,3), (16,4), (16,5) and on 2000 certificates at (32,3).
        For a >= 4, W_{a-2} = zeta^m: every bad challenge is -zeta^{-m} U_{a-2}, an algebraic integer; checked on all certificates
        at (16,4) (16 certificates, 4 values) and (16,5) (1, 1).
 R2 [T] margin 3, three strata on all certificates: (E) B'(y) = 0 <=> T' antipodally closed; (Pn) e_{t'} = -zeta^m => A'(y) = 0;
        (G) both nonzero with e_1 = zeta^{1-m} e_{t'-1} and -A' e_{t'-1} = B' (e_{t'} + zeta^m).
        N = 16: 138 certificates, 26 values, E 21/16, Pn 21/16, G 96/4, G values inside E u Pn.
        N = 32, all Klein-profiled sets (179 662 profiles): 12 986 certificates, 6271 values (o026gb G1), E 5005 / Pn 7981 / G 0;
        (E): 2030 values, 1427 modulo mu_32, 623 multiplicity vectors; (Pn): 4842 values.
 R3 [P] Markov transfer (178.2): for every window of admissible primes, sum over the primes of (dead values + colliding alive pairs)
        <= |V| phi log2(H_Q)/b + C(|V|,2) phi log2(2 H_P H_Q)/b with the actual houses; checked on the 26 values at N = 16 over all
        primes = 1 mod 16 in [2^10, 2^20) octave by octave, and on the 6271 values at N = 32 over all primes = 1 mod 32 in
        [2^12, 2^18) octave by octave (numpy); the per-prime distinct count is >= |V| - dead - colliding pairs at every prime.
 R4 [T] instance numbers (N = 256, t' = 126, b = 254.857): admissible primes in [2^252, 2^256): 2^229.4 (1 mod 2^20), 2^241.4
        (1 mod 256); worst-case log2 house of the cross-multiplied difference 128 log2(2 2^63 126) = 9085 (<= 36.1 primes per pair);
        sampled houses on 600 random profiles: log2 house(P) <= 27, log2 house(S) <= 6.5 (worst case 63 and log2 126 enter the lemma); exceptional density at eps = 1/2:
        |V| = 2^143.08 -> <= 2^-81.2 / 2^-93.2, |V| = 2^128 -> <= 2^-96.3 / 2^-108.3; birthday collisions at r 2^30.3; dipole box
        5^128 256 = 2^305.2 > r.
Runtime: about 3 min on one core (the N = 32 enumeration), < 300 MB.  The prize is not proved.
"""
import sys, os, math, random, itertools, cmath, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as W
try:
    import numpy as np
except ImportError:
    np = None

t0 = time.time()
def log(*a):
    print(*a); sys.stdout.flush()

# ------------------------------------------------------------------ exact helpers
def line_for(n, N, M=2, e=1):
    D = n - N; Dp = D // M; mp = Dp - 1; j = mp * (M // 2) * e
    fU = W.EV(n, M, Dp, e)
    fW = [W.add(x, W.mulmono(n, y, j)) for x, y in zip(W.E(n, Dp, 0), W.E(n, Dp, mp))]
    return W.exact_line(n, N, M, [0], fU, fW)
def iszero(a): return not any(a)
def neg(a): return [-x for x in a]
def locator(n, pts):
    h = n // 2; V = [W.mono(n, 0)]
    for s in pts:
        new = [W.zero(h) for _ in range(len(V) + 1)]
        for k, vk in enumerate(V):
            new[k + 1] = W.add(new[k + 1], vk); new[k] = W.sub(new[k], W.mulmono(n, vk, s))
        V = new
    return V
def even_odd_at_y(n, V):
    h = n // 2; A = W.zero(h); B = W.zero(h)
    for k, vk in enumerate(V):
        if k % 2 == 0: A = W.add(A, W.mulmono(n, vk, k // 2))
        else: B = W.add(B, W.mulmono(n, vk, k // 2))
    return A, B
def esym(n, V):
    tp = len(V) - 1
    return [[((-1) ** k) * x for x in V[tp - k]] for k in range(tp + 1)]
def vprime(V, m): return V[m] if 0 <= m < len(V) else W.zero(len(V[0]))
def orbits(n):
    h = n // 2; c = h + 1; seen = set(); orbs = []
    for s in range(n):
        if s in seen: continue
        O = [s % n, (c - s) % n, (s + h) % n, (c - s + h) % n]; seen |= set(O); orbs.append(O)
    orbs.sort(key=lambda O: 0 if 0 in O else 1)
    return orbs
def chord_class(n, O):
    s = O[0]; return min((2 * s - 1) % n, (1 - 2 * s) % n)
def klein_profiles(n, t):
    orbs = orbits(n); rest = orbs[1:]; h = n // 2; c = h + 1
    def options(O):
        s, cs, sh, csh = O
        return [[], [s, cs], [sh, csh], [s, sh], [cs, csh], [s, cs, sh, csh]]
    opts = [options(O) for O in rest]; out = []
    for pts0 in ([c], [h], [c, h, 1], [0, c, h]):
        need = t - len(pts0)
        def rec(i, acc, remaining):
            if remaining < 0: return
            if i == len(rest):
                if remaining == 0: out.append(list(acc))
                return
            if remaining > 4 * (len(rest) - i): return
            for pts in opts[i]: rec(i + 1, acc + pts, remaining - len(pts))
        rec(0, list(pts0), need)
    return orbs, out
QBIG = 2305843009213689601
def root_of_unity(n, q):
    for b in range(2, 200):
        g = pow(b, (q - 1) // n, q)
        if pow(g, n // 2, q) == q - 1: return g
    raise RuntimeError
def cert_mod_q(n, a, suq, swq, pts, g, q):
    U = list(suq); Wv = list(swq)
    for s in pts:
        gs = pow(g, s, q)
        U = [(U[j + 1] - gs * U[j]) % q for j in range(len(U) - 1)]
        Wv = [(Wv[j + 1] - gs * Wv[j]) % q for j in range(len(Wv) - 1)]
    U = U[:a]; Wv = Wv[:a]
    j0 = next((j for j in range(a) if Wv[j]), None)
    if j0 is None: return None
    for j in range(a):
        if j != j0 and (U[j] * Wv[j0] - U[j0] * Wv[j]) % q: return None
    return (-U[j0] * pow(Wv[j0], q - 2, q)) % q

def check_rows(n, N, a, pts, su, sw):
    mp = (n - N) // 2 - 1; mask = 0
    for s in pts: mask |= 1 << s
    U, Wv = W.cert_vectors(n, a, su, sw, mask)
    V = locator(n, sorted(pts + [0])); tp = len(V) - 1; Ap, Bp = even_odd_at_y(n, V)
    for j in range(a):
        assert U[j] == W.mulmono(n, Bp if j % 2 == 0 else Ap, j // 2), ("R1 U", n, a, j)
        assert Wv[j] == W.add(vprime(V, 1 - j), W.mulmono(n, vprime(V, tp + a - 2 - j), mp)), ("R1 W", n, a, j)
    return U, Wv, V, Ap, Bp

def stratum(n, N, pts):
    """exact closed-form classification of a margin-3 certificate candidate (assumes it is one); returns (stratum, P, Q, data)"""
    h = n // 2; mp = (n - N) // 2 - 1
    Tp = sorted(pts + [0]); V = locator(n, Tp); tp = len(V) - 1; Ap, Bp = even_odd_at_y(n, V); e = esym(n, V)
    cnt = {}
    for s in Tp: cnt[s] = cnt.get(s, 0) + 1
    anti = all(cnt.get((s + h) % n, 0) == c for s, c in cnt.items())
    pinned = (e[tp] == neg(W.mono(n, mp)))
    W1 = W.add(e[tp], W.mono(n, mp))
    if iszero(Bp):
        assert anti and not pinned, "E"; return 'E', neg(Ap), W1, (e, cnt, Ap, Bp)
    if pinned:
        assert iszero(Ap) and not anti, "Pn"; return 'Pn', Bp, e[tp - 1], (e, cnt, Ap, Bp)
    assert not anti and e[1] == W.mulmono(n, e[tp - 1], 1 - mp), "G"
    assert neg(W.mul(Ap, e[tp - 1])) == W.mul(Bp, W1), "G two expressions"
    return 'G', neg(Ap), W1, (e, cnt, Ap, Bp)

def house(n, a):
    return max(abs(sum(c * cmath.exp(2j * math.pi * k * i / n) for i, c in enumerate(a))) for k in range(1, n, 2))

# ------------------------------------------------------------------ R1
def R1():
    for n, N in ((16, 8),):
        su, sw = line_for(n, N)
        for a in (3, 4, 5):
            t = n - N - a
            for pts in itertools.combinations(range(n), t): check_rows(n, N, a, list(pts), su, sw)
        q = QBIG; g = root_of_unity(n, q); suq = [W.red(x, g, q) for x in su]; swq = [W.red(x, g, q) for x in sw]
        mp = (n - N) // 2 - 1; res = {}
        for a in (4, 5):
            t = n - N - a; vals = set(); nc = 0
            for pts in itertools.combinations(range(n), t):
                gq = cert_mod_q(n, a, suq, swq, list(pts), g, q)
                if gq is None: continue
                nc += 1; vals.add(gq); U = list(suq)
                for s in pts:
                    gs = pow(g, s, q); U = [(U[j + 1] - gs * U[j]) % q for j in range(len(U) - 1)]
                assert gq == (-U[a - 2] * pow(pow(g, mp, q), q - 2, q)) % q
            res[a] = (nc, len(vals))
        assert res == {4: (16, 4), 5: (1, 1)}, res
    log(f"R1 PASS  row formulas at (16, 3/4/5) on all sets; (16,4): 16 certificates / 4 values, (16,5): 1 / 1, all -zeta^-m U_(a-2)   ({time.time()-t0:.0f}s)")

# ------------------------------------------------------------------ R2
def census16():
    n, N, a = 16, 8, 3; t = n - N - a; su, sw = line_for(n, N); q = QBIG; g = root_of_unity(n, q)
    suq = [W.red(x, g, q) for x in su]; swq = [W.red(x, g, q) for x in sw]
    out = []  # (stratum, P, Q, gq)
    for pts in itertools.combinations(range(n), t):
        pts = list(pts); mask = sum(1 << s for s in pts)
        U, Wv = W.cert_vectors(n, a, su, sw, mask)
        if all(iszero(w) for w in Wv): continue
        if any(not iszero(W.sub(W.mul(U[i], Wv[j]), W.mul(U[j], Wv[i]))) for i in range(a) for j in range(i + 1, a)): continue
        st, P, Q, _ = stratum(n, N, pts)
        out.append((st, P, Q, cert_mod_q(n, a, suq, swq, pts, g, q)))
    return n, q, g, out

def census32():
    n, N, a = 32, 16, 3; t = n - N - a; su, sw = line_for(n, N); q = QBIG; g = root_of_unity(n, q)
    suq = [W.red(x, g, q) for x in su]; swq = [W.red(x, g, q) for x in sw]
    orbs, prof = klein_profiles(n, t)
    assert len(prof) == 179662, len(prof)
    cands = [(pts, gq) for pts in prof for gq in [cert_mod_q(n, a, suq, swq, pts, g, q)] if gq is not None]
    assert len(cands) == 12986, len(cands)
    rng = random.Random(3)
    for pts, _ in rng.sample(cands, 2000): check_rows(n, N, a, pts, su, sw)
    out = []; mv = set(); classes = set()
    for pts, gq in cands:
        st, P, Q, (e, cnt, Ap, Bp) = stratum(n, N, pts)
        if st == 'E':
            mvec = tuple(sum(cnt.get(s, 0) for s in O) // 2 for O in orbs); mv.add(mvec)
        out.append((st, P, Q, gq))
    return n, q, g, out, mv

def R2():
    n16, q, g, c16 = census16()
    vals = lambda c, st=None: set(gq for s, P, Q, gq in c if st is None or s == st)
    cnt = lambda c, st: sum(1 for s, *_ in c if s == st)
    assert len(c16) == 138 and len(vals(c16)) == 26
    assert (cnt(c16, 'E'), cnt(c16, 'Pn'), cnt(c16, 'G')) == (21, 21, 96)
    assert (len(vals(c16, 'E')), len(vals(c16, 'Pn')), len(vals(c16, 'G'))) == (16, 16, 4)
    assert vals(c16, 'G') <= vals(c16, 'E') | vals(c16, 'Pn')
    log(f"R2 PASS  N = 16: 138 certificates / 26 values; E 21/16, Pn 21/16, G 96/4, G inside E u Pn   ({time.time()-t0:.0f}s)")
    n32, q, g, c32, mv = census32()
    assert len(c32) == 12986 and len(vals(c32)) == 6271
    assert (cnt(c32, 'E'), cnt(c32, 'Pn'), cnt(c32, 'G')) == (5005, 7981, 0)
    ev = vals(c32, 'E'); tors = set(min((v * pow(g, e, q)) % q for e in range(n32)) for v in ev)
    assert len(ev) == 2030 and len(tors) == 1427 and len(mv) == 623 and len(vals(c32, 'Pn')) == 4842
    log(f"R2 PASS  N = 32: 12 986 Klein-profiled certificates / 6271 values; E 5005 / Pn 7981 / G 0; E: 2030 values, 1427 mod mu_32, 623 multiplicity vectors; Pn: 4842 values   ({time.time()-t0:.0f}s)")
    return (n16, c16), (n32, c32)

# ------------------------------------------------------------------ R3: the lemma over real windows of primes
def primes_1mod(n, lo, hi):
    out = []
    for p in range((lo // n) * n + 1, hi, n):
        if p < 3: continue
        if all(p % d for d in range(2, int(p ** 0.5) + 1)): out.append(p)
    return out
def prim_root_mod(n, p):
    for b in range(2, p):
        g = pow(b, (p - 1) // n, p)
        if pow(g, n // 2, p) == p - 1: return g
    raise RuntimeError

def modpow(base, e, p):
    r = np.ones_like(base); b = base % p
    while e:
        if e & 1: r = (r * b) % p
        b = (b * b) % p; e >>= 1
    return r

def R3_window(n, reps, lo_bits, hi_bits, use_numpy):
    """reps: list of (P, Q) exact, one per distinct value.  Checks the lemma octave by octave."""
    phi = n // 2
    HP = max(house(n, P) for P, Q in reps); HQ = max(house(n, Q) for P, Q in reps)
    V = len(reps); pairs = V * (V - 1) // 2
    if use_numpy:
        PM = np.array([P for P, Q in reps], dtype=np.int64); QM = np.array([Q for P, Q in reps], dtype=np.int64)
    for b in range(lo_bits, hi_bits):
        ps = primes_1mod(n, 2 ** b, 2 ** (b + 1))
        tot = 0; worst_short = 0
        for p in ps:
            g = prim_root_mod(n, p)
            if use_numpy:
                pw = np.array([pow(g, i, p) for i in range(phi)], dtype=np.int64)
                Pv = (PM % p) @ pw % p; Qv = (QM % p) @ pw % p
                alive = Qv != 0; dead = int((~alive).sum())
                res = (Pv[alive] * modpow(Qv[alive], p - 2, p)) % p
                vals, counts = np.unique(res, return_counts=True)
                coll = int((counts * (counts - 1) // 2).sum()); distinct = len(vals)
            else:
                pw = [pow(g, i, p) for i in range(phi)]
                red = lambda a: sum(c * w for c, w in zip(a, pw)) % p
                res = {}; dead = 0
                for P, Q in reps:
                    qv = red(Q)
                    if qv == 0: dead += 1; continue
                    res[(red(P) * pow(qv, p - 2, p)) % p] = res.get((red(P) * pow(qv, p - 2, p)) % p, 0) + 1
                coll = sum(c * (c - 1) // 2 for c in res.values()); distinct = len(res)
            assert distinct >= V - dead - coll
            tot += dead + coll; worst_short = max(worst_short, V - distinct)
        bound = V * phi * math.log2(max(HQ, 1.0000001)) / b + pairs * phi * math.log2(2 * HP * HQ) / b
        assert tot <= bound, (n, b, tot, bound)
        log(f"R3      N = {n}: octave [2^{b}, 2^{b+1}) with {len(ps)} primes: sum(dead + colliding pairs) = {tot} <= bound {bound:.0f}; worst loss of distinct values at one prime {worst_short} of {V}")

def R3(c16, c32):
    pick = lambda c: list({gq: (P, Q) for s, P, Q, gq in c}.values())
    n16, cc16 = c16; n32, cc32 = c32
    R3_window(n16, pick(cc16), 10, 20, False)
    if np is not None: R3_window(n32, pick(cc32), 12, 18, True)
    log(f"R3 PASS  Markov transfer inequality holds on every octave tested   ({time.time()-t0:.0f}s)")

# ------------------------------------------------------------------ R4: instance numbers
def R4():
    n = 256; rng = random.Random(1); orbs = orbits(n); rest = orbs[1:]
    emb = [cmath.exp(2j * math.pi * k / n) for k in range(1, n, 2)]
    def sample():
        while True:
            kinds = [rng.choice('EMMAAF') for _ in rest]
            if sum({'E': 0, 'M': 2, 'A': 2, 'F': 4}[k] for k in kinds) == 124: return kinds
    maxP = maxS = -1e9
    for _ in range(600):
        kinds = sample(); sheets = [rng.choice((1, -1)) for _ in rest]
        for z in emb:
            lp = math.log2(abs(1 - z)); s_ = 1 - z ** -1
            for O, k, sg in zip(rest, kinds, sheets):
                if k == 'E': continue
                lp += (2 if k == 'F' else 1) * math.log2(abs(1 - z ** chord_class(n, O)))
                if k == 'M': s_ += sg * (z ** (-O[0]) - z ** (O[0] - 1))
            maxP = max(maxP, lp); maxS = max(maxS, math.log2(abs(s_)))
    assert maxP <= 27 and maxS <= 6.5, (maxP, maxS)
    worst = 128 * math.log2(2 * 2 ** 63 * 126); assert abs(worst - 9085) < 1 and worst / 252 < 36.1
    li = lambda b0, b1: 2 ** b1 / (b1 * math.log(2)) - 2 ** b0 / (b0 * math.log(2))
    Pi20 = li(252, 256) / 2 ** 19; Pi256 = li(252, 256) / 128
    assert abs(math.log2(Pi20) - 229.4) < 0.1 and abs(math.log2(Pi256) - 241.4) < 0.1
    mq = 128 * math.log2(126) / 252; dens = {}
    for logV in (143.08, 128.0):
        Vv = 2 ** logV
        for name, Pi in (("20", Pi20), ("256", Pi256)):
            dens[(logV, name)] = math.log2((Vv * mq + Vv * Vv / 2 * worst / 252) / (Vv / 2 * Pi))
    exp = {(143.08, "20"): -81.2, (143.08, "256"): -93.2, (128.0, "20"): -96.3, (128.0, "256"): -108.3}
    for k, v in exp.items(): assert abs(dens[k] - v) < 0.15, (k, dens[k])
    bday = 2 * 143.08 - 1 - 254.857; box = 128 * math.log2(5) + 8
    assert abs(bday - 30.3) < 0.1 and abs(box - 305.2) < 0.1
    log(f"R4 PASS  N = 256: house(P) <= 2^{maxP:.1f}, house(S) <= 2^{maxS:.1f}; worst log2|N(alpha)| <= {worst:.0f} (<= {worst/252:.1f} primes/pair); primes 2^{math.log2(Pi20):.1f} / 2^{math.log2(Pi256):.1f}; "
        f"densities {', '.join(f'{k}: 2^{v:.1f}' for k, v in dens.items())}; birthday 2^{bday:.1f}; box 2^{box:.1f}   ({time.time()-t0:.0f}s)")

if __name__ == '__main__':
    R1()
    c16, c32 = R2()
    R3(c16, c32)
    R4()
    log("ALL PASS (round note section 180; the prize is not proved)")
