"""Verify locked μ16 S_rel Boolean for one-mid A-live2 (§30).

Locked at p=641 [FACT-C mine]:
  Relative to log(om), S_rel ∈ {
    (1,3,12,15), (3,6,10,12), (4,6,10,13), (1,4,13,15)
  }
  Equiv: mid_rel ∈ {(1,15),(6,10)} and orp_rel ∈ {(3,12),(4,13)}.

PREDICTIONS:
  P1: Exact on one-mid stratum at p∈{449,641} (0 FP/FN).
  P2: Matches one-mid live counts at p∈{97,193,257}.
  P3: pred count 0 at p∈{577,673} (no one-mid live).
  P4: a(p) non-monotone: a(577)=0 but a(641)=4 (holdout FACT).
"""
from __future__ import annotations

import sys
from collections import Counter
from itertools import combinations

sys.path.insert(0, "notes")
from verify_live_pair_Alive2_dict import (  # noqa: E402
    census_onemid,
    dlog_mu16,
    mid_and_orphan,
    score_pred,
)
from verify_live_pair_lift32 import N  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402

S_REL_LIVE = {
    (1, 3, 12, 15),
    (3, 6, 10, 12),
    (4, 6, 10, 13),
    (1, 4, 13, 15),
}
MID_REL_LIVE = {(1, 15), (6, 10)}
ORP_REL_LIVE = {(3, 12), (4, 13)}


def attach_srel(recs, p):
    Dh = sorted({x * x % p for x in build_domain(p, N)})
    table, _ = dlog_mu16(Dh, p)
    for r in recs:
        om = r["om"]
        if om not in table or any(y not in table for y in r["Sigma"]):
            r["feat"]["S_rel"] = None
            r["feat"]["mid_rel"] = None
            r["feat"]["orp_rel"] = None
            continue
        lom = table[om]
        s_rel = tuple(sorted((table[y] - lom) % 16 for y in r["Sigma"]))
        r["feat"]["S_rel"] = s_rel
        mo = mid_and_orphan(r["Sigma"], om, p)
        if mo is None:
            r["feat"]["mid_rel"] = r["feat"]["orp_rel"] = None
            continue
        (a, b), (c, d) = mo
        r["feat"]["mid_rel"] = tuple(sorted(((table[a] - lom) % 16, (table[b] - lom) % 16)))
        r["feat"]["orp_rel"] = tuple(sorted(((table[c] - lom) % 16, (table[d] - lom) % 16)))


def pred_S(r):
    return r["feat"].get("S_rel") in S_REL_LIVE


def pred_MO(r):
    return (
        r["feat"].get("mid_rel") in MID_REL_LIVE
        and r["feat"].get("orp_rel") in ORP_REL_LIVE
    )


def check(p):
    live, dead = census_onemid(p, nproc=8)
    attach_srel(live + dead, p)
    # drop unmapped
    live = [r for r in live if r["feat"].get("S_rel") is not None]
    dead = [r for r in dead if r["feat"].get("S_rel") is not None]
    scS = score_pred(live, dead, pred_S)
    scMO = score_pred(live, dead, pred_MO)
    print(
        f"RESULT pred_A2 p={p}: one-mid live={len(live)} dead={len(dead)} "
        f"S_rel={scS} mid+orp={scMO} "
        f"S_rel types live={dict(Counter(r['feat']['S_rel'] for r in live))}",
        flush=True,
    )
    assert scS == scMO
    return scS, len(live)


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [449, 641, 97, 257, 577]
    results = {}
    for p in primes:
        assert (p - 1) % 32 == 0
        sc, n = check(p)
        results[p] = (sc["exact"], n, sc)
    print("SUMMARY", results)
    print("DONE")
