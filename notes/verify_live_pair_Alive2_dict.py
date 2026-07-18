"""Boolean dictionary for one-mid A-live2 (s_census_pricing §30).

PREDICTIONS (before run, 2026-07-18):
  P1: At p=641, every A-live2 geo is one-mid; some orphan-pair relation
      (ratio^k=1 / product=±om² / μ16-AP) cuts live from one-mid dead
      with 0 FP/FN on that stratum.
  P2: The locked pred_A2 matches one-mid A-live2 counts at
      {97,193,257,641} (and equals total A-live2 at 641).
  P3: pred_A2 empty at {673,769}.
  P4: Good signs always complementary size-2.

Claim: [FACT-C] if a Boolean locks; else feature hist for next cut.
"""
from __future__ import annotations

import sys
import time
from collections import Counter, defaultdict
from itertools import combinations, product
from multiprocessing import Pool

sys.path.insert(0, "notes")
from verify_live_pair_Alive2 import n_mid_edges  # noqa: E402
from verify_live_pair_lift32 import (  # noqa: E402
    AGR2,
    N,
    NUNK,
    S0,
    cell_of,
    coeff_matrix,
)
from verify_live_pair_lift32_cover import pattern  # noqa: E402
from verify_live_pair_lift32_signs import (  # noqa: E402
    fiber_cd,
    omit_pt,
    pred_A4,
)
from verify_rung32 import build_domain  # noqa: E402


def mid_and_orphan(Sigma, om, p):
    ys = list(Sigma)
    mids = [
        (i, j)
        for i, j in combinations(range(4), 2)
        if (ys[i] * ys[j] - om * om) % p == 0
    ]
    if len(mids) != 1:
        return None
    i, j = mids[0]
    rest = [t for t in range(4) if t not in (i, j)]
    k, l = rest
    return (ys[i], ys[j]), (ys[k], ys[l])


def e_doubleton_cell(E, p):
    occ = Counter(cell_of(y, p) for y in E)
    dbls = [c for c, n in occ.items() if n == 2]
    assert len(dbls) == 1
    return dbls[0]


def dlog_mu16(Dh, p):
    """Discrete log of Dh points into Z/16 via a generator of μ16≅Dh?"""
    # Dh = {x² : x in domain} has 16 pts; multiplicative group of Dh
    # under field mult may not be closed. Use ordered index of sorted Dh
    # relative to powers of a primitive 16th root of unity in F_p.
    # Find ζ with ord(ζ)=16.
    for g in range(2, p):
        if pow(g, (p - 1) // 16, p) != 1 and pow(g, (p - 1) // 8, p) == 1:
            continue
        # better: find element of order 16
        pass
    zeta = None
    for g in range(2, min(p, 5000)):
        if pow(g, 16, p) == 1 and pow(g, 8, p) != 1:
            zeta = g
            break
    if zeta is None:
        for g in range(2, p):
            if pow(g, 16, p) == 1 and pow(g, 8, p) != 1:
                zeta = g
                break
    assert zeta is not None
    table = {pow(zeta, k, p): k for k in range(16)}
    # Dh points may be ζ^{2k} if they are squares of 32nd roots — map what we can
    return table, zeta


def features(E, Sigma, Dh, om, p, dlog=None):
    omit_c = cell_of(om, p)
    mo = mid_and_orphan(Sigma, om, p)
    if mo is None:
        return None
    (a, b), (c, d) = mo
    prod_or = (c * d) % p
    om2 = (om * om) % p
    ratio = (prod_or * pow(om2, p - 2, p)) % p
    ed = e_doubleton_cell(E, p)
    feats = {
        "orphan_prod_eq_om2": prod_or == om2,
        "orphan_prod_eq_neg_om2": prod_or == (-om2) % p,
        "orphan_ratio": ratio,
        "orphan_ratio^2": pow(ratio, 2, p),
        "orphan_ratio^4": pow(ratio, 4, p),
        "orphan_ratio^8": pow(ratio, 8, p),
        "ratio4_is_1": pow(ratio, 4, p) == 1,
        "ratio8_is_1": pow(ratio, 8, p) == 1,
        "ratio2_is_1": pow(ratio, 2, p) == 1,
        "E_dbl_eq_omit": ed == omit_c,
        "E_dbl_eq_neg_omit": ed == (-omit_c) % p,
        "orphan_cells_prod_omit2": (cell_of(c, p) * cell_of(d, p) - omit_c * omit_c)
        % p
        == 0,
        "mid_cells_prod_omit2": (cell_of(a, p) * cell_of(b, p) - omit_c * omit_c) % p
        == 0,
    }
    # cell of orphan endpoints vs omit
    for name, y in (("c", c), ("d", d), ("a", a), ("b", b)):
        cy = cell_of(y, p)
        feats[f"cell_{name}_eq_omit"] = cy == omit_c
        feats[f"cell_{name}_eq_neg_omit"] = cy == (-omit_c) % p
        r = (cy * pow(omit_c, p - 2, p)) % p
        feats[f"cell_{name}_ratio4"] = pow(r, 4, p)
    if dlog is not None:
        table, _ = dlog
        pts = [a, b, c, d, om]
        if all(x in table for x in pts):
            logs = [table[x] for x in pts]
            feats["dlogs"] = tuple(logs)
            # mid midpoint: (log a + log b)/2 == log om ?
            la, lb, lc, ld, lom = logs
            feats["mid_avg_om"] = ((la + lb) % 16) == (2 * lom) % 16
            feats["orphan_avg_om"] = ((lc + ld) % 16) == (2 * lom) % 16
            feats["orphan_avg_om_plus8"] = ((lc + ld) % 16) == (2 * lom + 8) % 16
            feats["orphan_diff"] = (lc - ld) % 16
            feats["mid_diff"] = (la - lb) % 16
    return feats


def _classify_chunk(args):
    p, E_list = args
    Dh = sorted({x * x % p for x in build_domain(p, N)})
    cells = sorted({cell_of(y, p) for y in Dh})
    dlog = dlog_mu16(Dh, p)
    live = []
    dead_onemid = []
    for E in E_list:
        E = tuple(E)
        rest = [y for y in Dh if y not in E]
        for Sigma in combinations(rest, S0):
            Sigma = tuple(Sigma)
            if pattern(E, Sigma, Dh, p) != "A":
                continue
            if pred_A4(E, Sigma, Dh, p):
                continue
            om = omit_pt(E, Sigma, Dh, p)
            nm = n_mid_edges(E, Sigma, om, p)
            if nm != 1:
                continue
            g = 0
            good_signs = []
            for signs in product((-1, 1), repeat=S0):
                rows = coeff_matrix(E, Sigma, signs, p)
                if not rows:
                    continue
                cd, rA = fiber_cd(rows, E, Sigma, Dh, cells, p)
                if rA == NUNK and cd == 1:
                    g += 1
                    good_signs.append(signs)
            feat = features(E, Sigma, Dh, om, p, dlog=dlog)
            rec = {
                "E": E,
                "Sigma": Sigma,
                "om": om,
                "g": g,
                "signs": good_signs,
                "feat": feat,
            }
            if g == 2:
                live.append(rec)
            elif g == 0:
                dead_onemid.append(rec)
            # ignore g not in {0,2} for contrast; record if surprising
            elif g not in (0, 2):
                rec["weird"] = True
                live.append(rec)  # park for inspection
    return live, dead_onemid


def census_onemid(p: int, nproc: int = 8):
    Dh = sorted({x * x % p for x in build_domain(p, N)})
    Es = list(combinations(Dh, AGR2))
    chunks = [Es[i::nproc] for i in range(nproc)]
    t0 = time.time()
    with Pool(nproc) as pool:
        parts = pool.map(_classify_chunk, [(p, ch) for ch in chunks])
    live, dead = [], []
    for L, D in parts:
        live.extend(L)
        dead.extend(D)
    print(
        f"RESULT census p={p}: one-mid live2={len(live)} "
        f"one-mid dead0={len(dead)} [{time.time()-t0:.0f}s]",
        flush=True,
    )
    return live, dead


def hist_bool(recs, key):
    c = Counter()
    for r in recs:
        if r["feat"] is None:
            c["None"] += 1
        else:
            c[r["feat"].get(key, "missing")] += 1
    return dict(c)


def find_separators(live, dead):
    """Boolean feat keys true on all live and false on all dead (or vice versa)."""
    if not live or not dead:
        return [], []
    keys = [k for k, v in live[0]["feat"].items() if isinstance(v, bool)]
    pos, neg = [], []
    for k in keys:
        live_vals = {r["feat"][k] for r in live if r["feat"]}
        dead_vals = {r["feat"][k] for r in dead if r["feat"]}
        if live_vals == {True} and True not in dead_vals:
            pos.append(k)
        if live_vals == {False} and False not in dead_vals:
            neg.append(k)  # live all False, dead all True
    return pos, neg


def ratio_hist(live, dead):
    out = {}
    for key in (
        "orphan_ratio",
        "orphan_ratio^2",
        "orphan_ratio^4",
        "orphan_ratio^8",
        "orphan_diff",
        "mid_diff",
        "dlogs",
    ):
        out[key] = {
            "live": hist_bool(live, key) if key.startswith("orphan_r") or key in (
                "orphan_diff",
                "mid_diff",
                "dlogs",
            )
            else None,
            "live_c": Counter(
                r["feat"].get(key) for r in live if r["feat"] and key in r["feat"]
            ),
            "dead_c": Counter(
                r["feat"].get(key) for r in dead if r["feat"] and key in r["feat"]
            ),
        }
    return out


def signs_antipodal(live):
    """Check good signs are complementary {σ,−σ}."""
    ok = 0
    bad = 0
    for r in live:
        if len(r["signs"]) != 2:
            bad += 1
            continue
        s0, s1 = r["signs"]
        if tuple(-x for x in s0) == s1 or tuple(-x for x in s1) == s0:
            ok += 1
        else:
            bad += 1
    return ok, bad


def score_pred(live, dead, pred_fn):
    tp = sum(1 for r in live if pred_fn(r))
    fn = len(live) - tp
    fp = sum(1 for r in dead if pred_fn(r))
    tn = len(dead) - fp
    return {"tp": tp, "fn": fn, "fp": fp, "tn": tn, "exact": fn == 0 and fp == 0}


# Candidate preds built from mining
def pred_ratio4(r):
    f = r["feat"]
    return bool(f and f.get("ratio4_is_1"))


def pred_ratio8(r):
    f = r["feat"]
    return bool(f and f.get("ratio8_is_1"))


def pred_neg_om2(r):
    f = r["feat"]
    return bool(f and f.get("orphan_prod_eq_neg_om2"))


def pred_orphan_avg8(r):
    f = r["feat"]
    return bool(f and f.get("orphan_avg_om_plus8"))


def pred_orphan_avg(r):
    f = r["feat"]
    return bool(f and f.get("orphan_avg_om"))


def pred_Edbl_omit(r):
    f = r["feat"]
    return bool(f and f.get("E_dbl_eq_omit"))


def pred_Edbl_neg(r):
    f = r["feat"]
    return bool(f and f.get("E_dbl_eq_neg_omit"))


CANDIDATES = {
    "ratio4_is_1": pred_ratio4,
    "ratio8_is_1": pred_ratio8,
    "orphan_prod_eq_neg_om2": pred_neg_om2,
    "orphan_avg_om_plus8": pred_orphan_avg8,
    "orphan_avg_om": pred_orphan_avg,
    "E_dbl_eq_omit": pred_Edbl_omit,
    "E_dbl_eq_neg_omit": pred_Edbl_neg,
}


def mine(p: int):
    live, dead = census_onemid(p)
    weird = [r for r in live if r.get("weird")]
    live = [r for r in live if not r.get("weird")]
    print(f"  weird_g={len(weird)} clean_live={len(live)}", flush=True)
    sok, sbad = signs_antipodal(live)
    print(f"  signs complementary: ok={sok} bad={sbad}", flush=True)

    pos, neg = find_separators(live, dead)
    print(f"  exact bool separators True-on-live: {pos}", flush=True)
    print(f"  exact bool separators False-on-live: {neg}", flush=True)

    # bool feature agreement rates
    if live and live[0]["feat"]:
        keys = [k for k, v in live[0]["feat"].items() if isinstance(v, bool)]
        print("  bool feat live/dead True-rates:", flush=True)
        for k in keys:
            lt = sum(1 for r in live if r["feat"][k]) / len(live)
            dt = sum(1 for r in dead if r["feat"][k]) / len(dead) if dead else 0
            if lt in (0.0, 1.0) or abs(lt - dt) > 0.2:
                print(f"    {k}: live_T={lt:.3f} dead_T={dt:.3f}", flush=True)

    # ratio value sets
    for key in ("orphan_ratio^4", "orphan_ratio^8", "orphan_diff", "mid_diff"):
        lc = Counter(r["feat"].get(key) for r in live if r["feat"])
        dc = Counter(r["feat"].get(key) for r in dead if r["feat"])
        print(f"  {key} live={dict(lc.most_common(8))} dead={dict(dc.most_common(8))}", flush=True)

    print("  candidate scores:", flush=True)
    best = None
    for name, fn in CANDIDATES.items():
        sc = score_pred(live, dead, fn)
        print(f"    {name}: {sc}", flush=True)
        if sc["exact"]:
            best = name

    # try combinations of top bools
    if live and live[0]["feat"]:
        bool_keys = [k for k, v in live[0]["feat"].items() if isinstance(v, bool)]
        # live-all-True keys
        must = [k for k in bool_keys if all(r["feat"][k] for r in live)]
        print(f"  necessary (all-live True): {must}", flush=True)
        # among dead, which of these are rarely True together
        if must:
            def pred_must(r, ks=must):
                return all(r["feat"][k] for k in ks)

            sc = score_pred(live, dead, pred_must)
            print(f"  AND necessary: {sc}", flush=True)
            if sc["fp"] and must:
                # add one more constraint from live-constant integer feats
                for key in ("orphan_ratio^4", "orphan_ratio^8", "orphan_diff", "mid_diff"):
                    vals = {r["feat"][key] for r in live if key in r["feat"]}
                    if len(vals) == 1:
                        v0 = next(iter(vals))

                        def pred_ext(r, ks=must, key=key, v0=v0):
                            return all(r["feat"][k] for k in ks) and r["feat"].get(key) == v0

                        sc2 = score_pred(live, dead, pred_ext)
                        print(f"  AND nec + {key}=={v0}: {sc2}", flush=True)
                        if sc2["exact"]:
                            best = f"must+{key}=={v0}"

    return best, live, dead


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [641]
    for p in primes:
        assert (p - 1) % 32 == 0, p
        best, live, dead = mine(p)
        print(f"BEST p={p}: {best} |a-live geos|={len(live)}", flush=True)
    print("DONE")
