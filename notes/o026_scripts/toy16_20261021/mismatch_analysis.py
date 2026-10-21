"""Per-line comparison of the binomial census at p = 114689 with characteristic 0 (reads census_binomial.json)."""
import json, collections
R = json.load(open("census_binomial.json"))
for a in sorted(R["rungs"], key=int):
    r = R["rungs"][a]
    kinds = collections.Counter(); deltas = collections.Counter(); lines = 0; worst = None
    for L, s0, l0, sp, lp in r["all"]:
        bad = False
        for s, l in zip(sp, lp):
            if s == s0 and l == l0:
                continue
            bad = True
            kind = "accident (more sets)" if s > s0 else ("lost sets" if s < s0 else "merge (same sets, fewer values)")
            kinds[kind] += 1; deltas[l - l0] += 1
            if worst is None or abs(l - l0) > abs(worst[0]):
                worst = (l - l0, L, s0, l0, s, l)
        lines += bad
    print(f"rung {a}: lines with a difference {lines}/{len(r['all'])}; (line, embedding) events {dict(kinds)}; Lambda_p - Lambda_0 {dict(sorted(deltas.items()))}; worst {worst}")
