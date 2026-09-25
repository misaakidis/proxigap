#!/usr/bin/env python3
r"""o026_survey_lines.py -- LONG-RUNNING SURVEY of certificate strata on carrier lines (hours; NOT a commit gate).

Purpose.  Gather exact per-line data at toy conductors (n = 16, 32) so that the hypotheses of image-note sections
48-50 can be checked and patterns seen later.  One JSON record per line run is appended to the results file; the run is
resumable (lines already present are skipped) and stops at the time budget.  Committed harnesses that assert numbers
from this run must name it: "survey o026_survey_lines.py, results data/o026_survey_20260925.jsonl".

Usage.  python3 experiments/o026_survey_lines.py [--hours H] [--out FILE] [--test]
        nohup python3 experiments/o026_survey_lines.py --hours 8 > <scratchpad>/survey.log 2>&1 &
        kill:  pkill -f "^python3 experiments/o026_survey_lines.py"

Objects (chain note section 0; ns1011 engine).  Line = carrier c(x) = prod_{r in R}(x - zeta^r) padded to length M, folded
syndromes s^u (evaluation at zeta^{(M/2) e}, or random) and s^w = e_0 + zeta^{j} e_i (twist at index i with phase j), lifted
by sigma_{M k + l} = c_{M-1-l} s_k.  Certificate (T, gamma): U_j + gamma W_j = 0, j < a.  P = c . V_T the hole-completed
locator; phases Q_p(y) = sum_i P_{p+Mi} y^i; G = locator of the full mu_M-cosets of S = T u R, K = P / G(z^M) the defect.

Hypotheses recorded per line (each a field; a later harness decides):
 H1 polyphase criterion (section 50.1): every phase has pt(Q_p) = [-gamma:1] or is hidden; top row.   -> 'h1_violations'
 H2 (Dark): off the clique family every certificate has a dark phase (section 49.4).                    -> 'h2_no_dark_offclique'
 H3 product law: deg K < M  =>  gamma = -G(x)/(G_0 + zeta^{m'}G_{m'})  (section 50.2).                 -> 'h3_gamma_mismatch'
 H4 pin law: K_{M-1} != 0  =>  top-row condition on G; at M = 2, G_0 = zeta^{j-e'} (sections 50.4, 57.1). -> 'h4_pin_fail', 'h4_pin_ok'
    NOTE: records written before 2026-09-25 22:00 with twist phase j != m' used zeta^{m'} in place of zeta^{j} for the
    pin and H3/H4 checks; their 'violations' are artefacts of that (the harness o026dq restricts to j = m').
 H5 the dihedral (non-periodic, deg K > M) stratum exists only at M = 2 (section 50.5).                 -> 'strata' with deg K
 H6 anatomy of non-periodic certificates: mirror about some centre / antipodal block + mirror residual / neither.
 H7 horizon law: each twist gamma-class (no clique or antipodal certificate) sits on one horizon (48.2). -> 'twist_horizons'
 H8 census by stratum (pairs or cosets, deg K, holes inside T) for the closed-form comparison (50.3).    -> 'strata'
 H9 certificate -> gamma collapse histogram (sections 43-44).                                          -> 'mult_hist'
 H10 prime independence: selected lines repeated at a second prime.                                     -> field 'q'
Random general lines (no carrier) are included as controls; H1/H3/H4 are skipped for them (R = empty, P = V_T).

The prize is not proved; nothing here bounds anything at the prize parameters.
"""
import sys, os, json, time, random, argparse, math
from math import comb
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ns1011_squeezed_window as ns

PRIMES = {32: [1179649, 268435649], 16: [1179649, 268435649]}


# ----------------------------------------------------------------------------- polynomial helpers (mod q)
def polymul(A, B, q):
    C = [0] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a:
            for j, b in enumerate(B): C[i + j] = (C[i + j] + a * b) % q
    return C

def polydiv(P, G, q):
    P = list(P); out = [0] * (len(P) - len(G) + 1); inv = pow(G[-1], q - 2, q)
    for i in range(len(out) - 1, -1, -1):
        c = P[i + len(G) - 1] * inv % q; out[i] = c
        for j, gj in enumerate(G): P[i + j] = (P[i + j] - c * gj) % q
    return out, any(P)

def from_roots(idx, g, q):
    v = [1]
    for i in idx:
        x = pow(g, i, q); v = [((v[k - 1] if k else 0) - x * (v[k] if k < len(v) else 0)) % q for k in range(len(v) + 1)]
    return v

def ev(Qp, x, q): return sum(c * pow(x, i, q) for i, c in enumerate(Qp)) % q


# ----------------------------------------------------------------------------- line construction
def make_line(n, N, M, roots, fu, fw, q, g):
    """fu, fw: ('ev', e) / ('rand', seed) and ('twist', i, j) / ('rand', seed) in Z[zeta_n] -> reduced (su, sw) mod q"""
    D = n - N; Dp = D // M
    if fu[0] == 'ev': FU = ns.EV(n, M, Dp, fu[1])
    else:
        rnd = random.Random(fu[1]); FU = ns.INT(n, [rnd.randrange(-5, 6) or 1 for _ in range(Dp)])
    if fw[0] == 'twist':
        i, j = fw[1], fw[2]; FW = [ns.add(x, ns.mulmono(n, y, j)) for x, y in zip(ns.E(n, Dp, 0), ns.E(n, Dp, i))]
    else:
        rnd = random.Random(fw[1]); FW = ns.INT(n, [rnd.randrange(-5, 6) or 1 for _ in range(Dp)])
    if roots is None:   # random general line, no carrier
        rnd = random.Random(fw[1] * 7919 + fu[1]); return ([rnd.randrange(q) for _ in range(D)], [rnd.randrange(q) for _ in range(D)])
    return ns.reduce_line(ns.exact_line(n, N, M, roots, FU, FW), g, q)


# ----------------------------------------------------------------------------- analysis of one line
def analyse(n, N, a, M, roots, fu, fw, q):
    t0 = time.time(); g = ns.order_n_elt(n, q); D = n - N; t = N - a; mp = D // M - 1; h = n // 2; step = n // M
    su, sw = make_line(n, N, M, roots, fu, fw, q, g)
    res, certs = ns.run(n, N, a, q, [(su, sw)], dump=True, g=g)
    nbad, ncert = res[0]
    C = [(frozenset(i for i in range(n) if m >> i & 1), gm) for m, gm in certs[0]]
    R = set(roots or []); carrier = roots is not None
    x = pow(g, (M // 2) * fu[1], q) if (carrier and fu[0] == 'ev') else None
    zm = pow(g, fw[2], q) if (carrier and fw[0] == 'twist' and fw[1] == mp) else None   # twist at the standard index; zm = zeta^j, the actual twist phase
    jtw = fw[2] if (carrier and fw[0] == 'twist') else None
    per = lambda S, m: all(((y + n // m) % n) in S for y in S)
    refl = lambda S, cc: all((cc - y) % n in S for y in S)
    byg = defaultdict(list)
    for T, gm in C: byg[gm].append(T)
    cl = {gm for gm, Ts in byg.items() if any(per(T | R, M) for T in Ts)}
    ap = {gm for gm, Ts in byg.items() if any(per(T | R, 2) for T in Ts)}
    twist_g = set(byg) - cl - ap
    out = dict(n=n, N=N, a=a, M=M, roots=roots, fu=list(fu), fw=list(fw), q=q, nbad=nbad, ncert=ncert,
               gammas=len(byg), clique_gammas=len(cl), antipodal_only_gammas=len(ap - cl), twist_gammas=len(twist_g),
               C1=comb(n // M - 1, N // M - 2) if N // M >= 2 else None)
    strata = Counter(); labels = Counter(); h1 = 0; h2 = 0; h3 = 0; h4_ok = 0; h4_fail = 0; pin_ok = 0; pin_fail = 0
    anat = Counter(); tw_hor = defaultdict(set); mult = Counter(len(Ts) for Ts in byg.values())
    tw_certs = []
    for T, gm in C:
        S = T | R
        P = polymul(from_roots(sorted(R), g, q), from_roots(sorted(T), g, q), q) if carrier else from_roots(sorted(T), g, q)
        full = [b for b in range(step) if all((b + step * i) in S for i in range(M))]
        Gz = [1]
        for b in full: Gz = polymul(Gz, [(-pow(g, M * b, q)) % q] + [0] * (M - 1) + [1], q)
        K, rem = polydiv(P, Gz, q); assert not rem
        G = [Gz[M * i] for i in range(len(Gz) // M + 1)]; degK = len(K) - 1
        strata[(len(full), degK, len(R & T))] += 1
        Qs = [[P[p + M * i] for i in range((len(P) - p + M - 1) // M)] for p in range(M)]
        dark = [not any(Qp) for Qp in Qs]
        if carrier and x is not None and zm is not None:
            lab = ''
            for p, Qp in enumerate(Qs):
                e0 = Qp[0] if Qp else 0; em = Qp[mp] if len(Qp) > mp else 0; lhs = ev(Qp, x, q); rhs = (e0 + zm * em) % q
                if lhs != (-gm * rhs) % q: h1 += 1
                lab += 'D' if dark[p] else ('H' if (lhs == 0 and rhs == 0) else 'L')
            top = Qs[M - 1]; qt = top[mp - 1] if len(top) > mp - 1 else 0
            if (x * ev(top, x, q)) % q != (-gm * zm * qt) % q: h1 += 1
            labels[lab] += 1
            den = (G[0] + zm * (G[mp] if len(G) > mp else 0)) % q
            if degK < M:
                if not den or (-ev(G, x, q) * pow(den, q - 2, q)) % q != gm: h3 += 1
                if len(K) > M - 1 and K[M - 1]:
                    ok = (x * den) % q == (zm * (G[mp - 1] if len(G) > mp - 1 else 0)) % q
                    h4_ok += ok; h4_fail += (not ok)
            if degK == M and M == 2 and K[1]:   # the pin G_0 = zeta^{j - e'} (section 57.1; j = m' on the standard line)
                ok = G[0] == pow(g, (jtw - (M // 2) * fu[1]) % n, q); pin_ok += ok; pin_fail += (not ok)
        if gm not in cl and not any(dark): h2 += 1
        if degK > M:   # non-periodic: anatomy (H6)
            cents = [cc for cc in range(n) if refl(S, cc)]
            A = frozenset(y for y in S if (y + h) % n in S); resid = S - A
            rcents = [cc for cc in range(n) if refl(resid, cc)] if resid else list(range(n))
            anat[('mirror' if cents else ('block+mirror' if rcents else 'neither'), len(A) // 2, len(resid))] += 1
        if gm in twist_g:
            tw_hor[gm].add(sum(T) % n)
            if len(tw_certs) < 600: tw_certs.append([sum(1 << i for i in T), gm])
    out.update(strata={f"{k[0]},{k[1]},{k[2]}": v for k, v in strata.items()}, labels=dict(labels), h1_violations=h1,
               h2_no_dark_offclique=h2, h3_gamma_mismatch=h3, h4_pin_ok=h4_ok, h4_pin_fail=h4_fail, m2_pin_ok=pin_ok, m2_pin_fail=pin_fail,
               nonperiodic_anatomy={f"{k[0]},{k[1]},{k[2]}": v for k, v in anat.items()},
               twist_horizons=Counter(len(v) for v in tw_hor.values()), twist_certs_sample=tw_certs,
               mult_hist=dict(sorted(mult.items())), seconds=round(time.time() - t0, 1))
    out['twist_horizons'] = {str(k): v for k, v in out['twist_horizons'].items()}
    return out


# ----------------------------------------------------------------------------- the line list, in priority order
def line_list():
    L = []; q0 = 1179649
    # A. (32,16,3), M = 2: every single-root carrier x every odd evaluation exponent; twist-index variants at r = 0
    for r in range(32):
        for e in (1, 3, 5, 7): L.append((32, 16, 3, 2, [r], ('ev', e), ('twist', 7, 7), q0))
    for i in range(1, 7):
        for j in (0, 7, 15): L.append((32, 16, 3, 2, [0], ('ev', 1), ('twist', i, j), q0))
    # E. (16,8,3) and (16,8,5): exhaustive over roots and odd exponents
    for r in range(16):
        for e in (1, 3, 5, 7): L.append((16, 8, 3, 2, [r], ('ev', e), ('twist', 3, 3), q0))
    for r in range(16):
        for e in (1, 3): L.append((16, 8, 5, 4, [r, (r + 1) % 16, (r + 2) % 16], ('ev', e), ('twist', 1, 1), q0))
    # B. (32,16,5), M = 4: three-root carriers -- consecutive, symmetric, diameters, then random
    trip = [[r, r + 1, r + 2] for r in range(8)] + [[0, 8, 16], [0, 16, 8], [0, 1, 31], [0, 2, 30], [0, 16, 1], [0, 4, 8], [1, 2, 3], [0, 10, 20], [0, 5, 27], [3, 11, 19]]
    rnd = random.Random(20260925)
    while len(trip) < 60:
        c = sorted(rnd.sample(range(32), 3))
        if c not in trip: trip.append(c)
    for c in trip:
        for e in (1, 3):
            for tw in ((3, 3), (1, 1)): L.append((32, 16, 5, 4, list(c), ('ev', e), ('twist',) + tw, q0))
    # C. other rungs at n = 32
    for a, M, roots in ((4, 2, [0]), (6, 4, [0, 1, 2]), (7, 4, [0, 1, 2]), (8, 4, [0, 1, 2]), (9, 8, list(range(7))), (6, 4, [0, 8, 16]), (7, 4, [0, 8, 16])):
        D = 16; mp = D // M - 1
        for e in (1, 3): L.append((32, 16, a, M, roots, ('ev', e), ('twist', mp, mp), q0))
    # D. prime control: repeat 24 lines at the second prime
    for rec in L[:8] + L[128:136] + L[230:238]:
        L.append(rec[:-1] + (268435649,))
    # F. random general lines (controls)
    for s in range(30): L.append((32, 16, 3, 2, None, ('rand', s), ('rand', s + 1000), q0))
    for s in range(30): L.append((32, 16, 5, 4, None, ('rand', s), ('rand', s + 2000), q0))
    # G. random one-root carriers with random folded syndromes (T1-type generic lines), M = 2 and 4
    for s in range(30): L.append((32, 16, 3, 2, [s % 32], ('rand', s), ('rand', s + 3000), q0))
    for s in range(30): L.append((32, 16, 5, 4, sorted(rnd.sample(range(32), 3)), ('rand', s), ('rand', s + 4000), q0))
    return L

def random_line(rnd):
    """open-ended phase: random three-root carriers at (32,16,5) and single roots at (32,16,3) with all exponents / twists"""
    if rnd.random() < 0.6:
        return (32, 16, 5, 4, sorted(rnd.sample(range(32), 3)), ('ev', rnd.choice([1, 3, 5, 7])), ('twist', rnd.choice([1, 2, 3]), rnd.randrange(32)), 1179649)
    return (32, 16, 3, 2, [rnd.randrange(32)], ('ev', rnd.choice([1, 3, 5, 7])), ('twist', rnd.choice(range(1, 8)), rnd.randrange(32)), 1179649)

def key(rec): return json.dumps([rec[0], rec[1], rec[2], rec[3], rec[4], list(rec[5]), list(rec[6]), rec[7]])

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--hours", type=float, default=8.0)
    ap.add_argument("--out", default=os.path.join(HERE, "..", "data", "o026_survey_20260925.jsonl")); ap.add_argument("--test", action="store_true")
    args = ap.parse_args(); deadline = time.time() + args.hours * 3600
    done = set()
    if os.path.exists(args.out):
        for ln in open(args.out):
            try: r = json.loads(ln); done.add(json.dumps([r['n'], r['N'], r['a'], r['M'], r['roots'], r['fu'], r['fw'], r['q']]))
            except Exception: pass
    L = line_list()
    if args.test: L = [L[0], L[128], L[230], L[-1]]
    print(f"survey: {len(L)} planned lines, {len(done)} already done, budget {args.hours} h", flush=True)
    rnd = random.Random(int(time.time()))
    i = 0
    while time.time() < deadline:
        rec = L[i] if i < len(L) else random_line(rnd); i += 1
        if args.test and i > len(L): break
        if key(rec) in done: continue
        try:
            out = analyse(*rec)
        except Exception as ex:
            print(f"FAILED {key(rec)}: {ex!r}", flush=True); continue
        with open(args.out, "a") as f: f.write(json.dumps(out) + "\n")
        done.add(key(rec))
        print(f"[{i}/{len(L)}] {key(rec)} -> bad {out['nbad']} certs {out['ncert']} (clique {out['clique_gammas']}, antip {out['antipodal_only_gammas']}, twist {out['twist_gammas']})"
              f" strata {out['strata']} H1v {out['h1_violations']} H2 {out['h2_no_dark_offclique']} H3 {out['h3_gamma_mismatch']} H4 {out['h4_pin_ok']}/{out['h4_pin_fail']}"
              f" pin {out['m2_pin_ok']}/{out['m2_pin_fail']} twist-hor {out['twist_horizons']} {out['seconds']}s", flush=True)
    print("survey: budget reached or list exhausted", flush=True)
