"""Geometric classification of the N1=96 fiber-codim-1 configs (§15).

PREDICTIONS (recorded in s_census_pricing.md before run):
  P1: all 96 share one E-type (pair+sing 24 x 4, or 3-sing 32 x 3).
  P2: codim-1 = p-independent Boolean rule on (E,Sigma,signs).
  P3: same types at p=97 and p=641.
  P4: every N1 config has at least one full antipodal cell in Sigma.
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from itertools import combinations, product

sys.path.insert(0, "notes")
from verify_live_pair_delta import (  # noqa: E402
    all_configs,
    matrix_rank,
)
from verify_rung32 import build_domain  # noqa: E402
from verify_live_pair import H, N  # noqa: E402


def cell_of(y, p):
    return y * y % p


def antipode(y, p):
    return (p - y) % p


def e_type(E, p):
    """Return ('pair+sing', ...) or ('3-sing', ...) plus cell stats."""
    cells = {}
    for y in E:
        cells.setdefault(cell_of(y, p), []).append(y)
    full = [c for c, pts in cells.items() if len(pts) == 2]
    sings = [c for c, pts in cells.items() if len(pts) == 1]
    if len(full) == 1 and len(sings) == 1:
        return "pair+sing", frozenset(full), frozenset(sings)
    if len(full) == 0 and len(sings) == 3:
        return "3-sing", frozenset(), frozenset(sings)
    return f"other:{len(full)}f+{len(sings)}s", frozenset(full), frozenset(sings)


def sigma_features(E, Sigma, signs, p):
    S = list(Sigma)
    sign_map = {s: eps for s, eps in zip(S, signs)}
    cells = {}
    for y in S:
        cells.setdefault(cell_of(y, p), []).append(y)
    n_full = sum(1 for pts in cells.values() if len(pts) == 2)
    n_sing = sum(1 for pts in cells.values() if len(pts) == 1)
    # antipodal pairs inside Sigma with sign relation
    antip_sign_same = antip_sign_opp = 0
    seen = set()
    for y in S:
        ym = antipode(y, p)
        if ym in sign_map and y < ym:
            seen.add(frozenset((y, ym)))
            if sign_map[y] == sign_map[ym]:
                antip_sign_same += 1
            else:
                antip_sign_opp += 1
    # omitted point = the unique point of Dh \ (E u Sigma)
    return {
        "n_full_cells": n_full,
        "n_sing_cells": n_sing,
        "antip_pairs": antip_sign_same + antip_sign_opp,
        "antip_sign_same": antip_sign_same,
        "antip_sign_opp": antip_sign_opp,
    }


def classify(p=97):
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    assert len(Dh) == H
    cells = sorted({y * y % p for y in Dh})
    assert len(cells) == 4
    idx = {y: i for i, y in enumerate(Dh)}
    basis = [[1 if (y * y % p) == c else 0 for y in Dh] for c in cells]

    n1 = []
    e_type_counts = Counter()
    feat_counts = Counter()
    # finer keys for rule mining
    rule_counts = Counter()

    for E, Sigma, signs, rows in all_configs(Dh, p):
        pts = list(E) + list(Sigma)
        B7 = [[basis[j][idx[pt]] for j in range(4)] for pt in pts]
        aug = [rows[i][:] + B7[i][:] for i in range(7)]
        cd = matrix_rank(aug, p, ncols=9) - matrix_rank(rows, p, ncols=5)
        if cd != 1:
            continue
        et, full_e, sing_e = e_type(E, p)
        e_type_counts[et] += 1
        feat = sigma_features(E, Sigma, signs, p)
        feat_key = (
            et,
            feat["n_full_cells"],
            feat["n_sing_cells"],
            feat["antip_pairs"],
            feat["antip_sign_same"],
            feat["antip_sign_opp"],
        )
        feat_counts[feat_key] += 1
        # omitted point relative to E
        omitted = [y for y in Dh if y not in E and y not in Sigma]
        assert len(omitted) == 1
        om = omitted[0]
        om_cell = cell_of(om, p)
        # is omitted the antipode of the E-singleton (pair+sing case)?
        if et == "pair+sing":
            sing_pt = [y for y in E if cell_of(y, p) in sing_e][0]
            mate = antipode(sing_pt, p)
            rel = "omit_mate" if om == mate else (
                "omit_in_E_pair_cell" if om_cell in full_e else "omit_other"
            )
        elif et == "3-sing":
            # omitted cell: either a 4th cell (no E point) or mate of an E sing
            mates = [antipode(y, p) for y in E]
            if om in mates:
                rel = "omit_mate_of_E"
            elif om_cell not in sing_e:
                rel = "omit_fresh_cell"
            else:
                rel = "omit_other"
        else:
            rel = "n/a"
        rule_counts[(et, rel, feat["n_full_cells"], feat["antip_sign_opp"], feat["antip_sign_same"])] += 1
        n1.append((E, Sigma, signs, et, rel, feat))

    print(f"N1={len(n1)} (expect 96) p={p}")
    print(f"  E-type counts: {dict(e_type_counts)}")
    print(f"  feature histogram (et, n_full, n_sing, antip, same, opp):")
    for k, v in sorted(feat_counts.items(), key=lambda kv: -kv[1]):
        print(f"    {k}: {v}")
    print(f"  rule histogram (et, omit_rel, n_full, antip_opp, antip_same):")
    for k, v in sorted(rule_counts.items(), key=lambda kv: -kv[1]):
        print(f"    {k}: {v}")
    return n1, e_type_counts, rule_counts


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 641]
    summaries = {}
    for p in primes:
        print(f"\n=== classify N1 at p={p} ===")
        n1, et, rules = classify(p)
        summaries[p] = (len(n1), dict(et), dict(rules))
    print("\nCOMPARE across primes:")
    ps = list(summaries.keys())
    if len(ps) >= 2:
        a, b = ps[0], ps[1]
        print(f"  N1 equal: {summaries[a][0] == summaries[b][0]}")
        print(f"  E-types equal: {summaries[a][1] == summaries[b][1]}")
        print(f"  rules equal: {summaries[a][2] == summaries[b][2]}")
