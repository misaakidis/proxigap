#!/usr/bin/env python3
"""
budget_sharing_probe.py -- test the orchestrator's BUDGET-SHARING intuition on the
B=4 block-free conspiracy strip (n=32, w=4, m in {8,10}).  2026-07-22.

THE INTUITION (session): the missing collective factor log n should show up as budget
sharing -- pairs that collide SIMULTANEOUSLY at one prime cannot all be Parseval/norm
saturated, so their per-pair utilization

        u_pair = log|N(f_D)| / log( (2k)^(n/4) ),   N = Res(Phi_n, f_D), k = |M Delta M'|

(the audit's exact convention, experiments/audit_norm_rung_independent.py section_A:
`log(abs(N))/log((2*k)**(n//4))`, where the p_min gas was measured at 82-94%) should be
SYSTEMATICALLY LOWER for high co-collision multiplicity than the solo saturation.  If
co-colliding pairs saturate just as fully, the intuition is WRONG.

This script MEASURES, deduplicated to dilation orbit events (the Poissonizable unit), for
every prime p = 1 mod 32 in the band that carries a w=4 block-free collision:

  * mu_p           = co-collision multiplicity = number of orbit events at p
  * per event:      k = |M Delta M'| (audit convention = len(f_D));
                    N = Res(Phi_32, f_D)  (REUSES norm_via_resultant from the audit script);
                    u      = log|N| / log((2k)^(n/4))          [full, audit convention]
                    u_odd  = log(oddpart N) / log((2k)^(n/4))  [2-part is core-invisible]
                    u_floor= log(p^ceil(w/2)) / log((2k)^(n/4))[the FORCED minimum: p^2|N]
                    excess = u_odd - u_floor  (surplus odd mass beyond the bare p^2)
                    monoprime: oddpart(N) == p^ceil(w/2)   (PTE-note discriminator)

  * NULL baseline:  u / u_odd distribution of RANDOM block-free pairs at matched k that do
                    NOT collide at any band prime -- "what does a generic pair saturate to".

Reuses SCRATCH/bf_combos_n32_m{8,10}.npy and the two prior scripts' machinery
(load_bf, order_n_element, colliding_pairs, canon_pair_dilation from blockfree_outlier_probe;
norm_via_resultant, fD_of from audit_norm_rung_independent).

Usage:  python3 experiments/budget_sharing_probe.py [m]        (m defaults to 8)
Output: SCRATCH/budget_sharing_probe_m{m}.json
"""
import sys, os, json, time, math, itertools, random
from collections import Counter, defaultdict
import numpy as np
from sympy import primerange, factorint

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_norm_rung_independent import norm_via_resultant, fD_of
from blockfree_outlier_probe import (SCRATCH, order_n_element, canon_pair_dilation)

N, W, D0, B = 32, 4, 8, 4
HARV = (W + 1) // 2                       # ceil(w/2) = forced v_p floor = 2

CHUNK = 4_000_000
EVENT_CAP = 400                           # cap events/prime for Res (dense primes)


def load_bf_m(m):
    path = os.path.join(SCRATCH, f"bf_combos_n32_m{m}.npy")
    # N_bf = C(32,m) - B*C(32-d0, m-d0) (single full mu8-coset; two cosets need 16>m elts)
    total = math.comb(32, m)
    bad = B * math.comb(32 - D0, m - D0) if m >= D0 else 0
    nbf = total - bad
    assert os.path.getsize(path) == nbf * m, (os.path.getsize(path), nbf * m)
    return np.memmap(path, dtype=np.int8, mode="r", shape=(nbf, m)), nbf, m


def w4_keys(bf, nbf, p, h, m):
    Hs = np.array([pow(h, e, p) for e in range(N)], dtype=np.int64)
    key = np.empty(nbf, dtype=np.int64)
    for a in range(0, nbf, CHUNK):
        b = min(a + CHUNK, nbf)
        Xv = Hs[bf[a:b].astype(np.intp)]
        k = Xv.sum(axis=1) % p
        Y = Xv.copy()
        for _ in range(2, W + 1):
            Y = (Y * Xv) % p
            k = k * p + (Y.sum(axis=1) % p)
        key[a:b] = k
    return key


def colliding_events(bf, nbf, p, h, m, cap=None):
    """Return (n_pairs, n_events, [reps]) where reps are one (A,B) per dilation orbit event.
    If cap given, at most `cap` events are materialised (uniform over the event list)."""
    key = w4_keys(bf, nbf, p, h, m)
    order = np.argsort(key, kind="stable")
    ks = key[order]
    bnd = np.flatnonzero(np.diff(ks)) + 1
    groups = np.split(order, bnd)
    n_pairs = 0
    seen = {}
    for g in groups:
        if len(g) < 2:
            continue
        idx = sorted(int(x) for x in g)
        for i, j in itertools.combinations(idx, 2):
            n_pairs += 1
            A = tuple(int(x) for x in bf[i]); Bs = tuple(int(x) for x in bf[j])
            c = canon_pair_dilation(A, Bs)
            if c not in seen:
                seen[c] = (A, Bs)
    reps = list(seen.values())
    n_events = len(reps)
    if cap is not None and n_events > cap:
        random.Random(p).shuffle(reps)
        reps = reps[:cap]
    return n_pairs, n_events, reps


def util_of(A, Bs, p):
    fD = fD_of(A, Bs)
    k = len(fD)
    Nres = norm_via_resultant(fD, N)
    if Nres == 0:
        return dict(k=k, N=0, char0=True)
    M = abs(Nres); a2 = 0
    while M % 2 == 0:
        M //= 2; a2 += 1
    vp = 0; t = M
    while t % p == 0:
        t //= p; vp += 1
    logb = (N // 4) * math.log(2 * k)
    u = math.log(abs(Nres)) / logb
    uodd = math.log(M) / logb
    ufloor = HARV * math.log(p) / logb
    return dict(k=k, N=int(Nres), two_part=a2, oddpart=int(M), vp=vp,
                rest=int(t), monoprime=(t == 1), u=u, uodd=uodd,
                ufloor=ufloor, excess=uodd - ufloor, char0=False)


def summ(vals):
    if not vals:
        return None
    vs = sorted(vals)
    n = len(vs)
    q = lambda f: vs[min(n - 1, int(f * n))]
    return dict(n=n, min=round(vs[0], 4), q25=round(q(.25), 4),
                med=round(q(.5), 4), q75=round(q(.75), 4), max=round(vs[-1], 4),
                mean=round(sum(vs) / n, 4))


def analyse_prime(bf, nbf, m, p):
    h = order_n_element(p)
    t0 = time.time()
    n_pairs, n_events, reps = colliding_events(bf, nbf, p, h, m, cap=EVENT_CAP)
    ev = [util_of(A, Bs, p) for (A, Bs) in reps]
    live = [e for e in ev if not e["char0"]]
    char0 = sum(1 for e in ev if e["char0"])
    E_U_events = (nbf * (nbf - 1) // 2) / p ** W / N   # uniform expectation, event units
    res = dict(
        p=p, mu_events=n_events, n_pairs=n_pairs, events_sampled=len(ev),
        char0_events=char0, E_U_events=round(E_U_events, 4),
        r_over_null=round(n_events / E_U_events, 3) if E_U_events > 0 else None,
        k_hist={int(k): int(c) for k, c in sorted(Counter(e["k"] for e in live).items())},
        monoprime_frac=round(sum(e["monoprime"] for e in live) / max(1, len(live)), 4),
        u=summ([e["u"] for e in live]),
        uodd=summ([e["uodd"] for e in live]),
        ufloor=summ([e["ufloor"] for e in live]),
        excess=summ([e["excess"] for e in live]),
        secs=round(time.time() - t0, 1))
    return res


def null_baseline(bf, nbf, m, nsamp=3000):
    """Generic block-free pairs (matched k) that do NOT collide at any band prime.
    Gives the 'typical' saturation of |N| relative to the ceiling, by k."""
    rng = random.Random(12345)
    byk = defaultdict(lambda: {"u": [], "uodd": []})
    got = 0; tries = 0
    while got < nsamp and tries < nsamp * 40:
        tries += 1
        i = rng.randrange(nbf); j = rng.randrange(nbf)
        if i == j:
            continue
        A = tuple(int(x) for x in bf[i]); Bs = tuple(int(x) for x in bf[j])
        fD = fD_of(A, Bs)
        k = len(fD)
        if k == 0:
            continue
        Nres = norm_via_resultant(fD, N)
        if Nres == 0:
            continue
        Mo = abs(Nres)
        while Mo % 2 == 0:
            Mo //= 2
        logb = (N // 4) * math.log(2 * k)
        byk[k]["u"].append(math.log(abs(Nres)) / logb)
        byk[k]["uodd"].append(math.log(Mo) / logb)
        got += 1
    return {int(k): {"u": summ(v["u"]), "uodd": summ(v["uodd"])}
            for k, v in sorted(byk.items())}


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    bf, nbf, m = load_bf_m(m)
    band = [p for p in primerange(97, 3200) if p % 32 == 1]
    out = dict(n=N, w=W, m=m, d0=D0, B=B, N_bf=int(nbf), harvest=HARV,
               convention="u=log|N|/log((2k)^(n/4)); N=Res(Phi_32,f_D); k=|M dM'|; "
                          "dedup to dilation orbit events; EVENT_CAP=%d" % EVENT_CAP,
               band=band, primes={})
    print(f"=== m={m} N_bf={nbf} ===")
    for p in band:
        r = analyse_prime(bf, nbf, m, p)
        out["primes"][str(p)] = r
        if r["mu_events"] > 0:
            print(f"p={p:4d} mu={r['mu_events']:5d} r/null={r['r_over_null']} "
                  f"mono={r['monoprime_frac']} "
                  f"u.med={r['u']['med'] if r['u'] else '-'} "
                  f"uodd.med={r['uodd']['med'] if r['uodd'] else '-'} "
                  f"ufloor.med={r['ufloor']['med'] if r['ufloor'] else '-'} "
                  f"exc.med={r['excess']['med'] if r['excess'] else '-'} [{r['secs']}s]")
        with open(os.path.join(SCRATCH, f"budget_sharing_probe_m{m}.json"), "w") as f:
            json.dump(out, f, indent=1)
    print("--- null baseline (generic block-free pairs, by k) ---")
    out["null_baseline"] = null_baseline(bf, nbf, m)
    for k, s in out["null_baseline"].items():
        print(f"  k={k}: u {s['u']}  uodd {s['uodd']}")
    with open(os.path.join(SCRATCH, f"budget_sharing_probe_m{m}.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("written", os.path.join(SCRATCH, f"budget_sharing_probe_m{m}.json"))


if __name__ == "__main__":
    main()
