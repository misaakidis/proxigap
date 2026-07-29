"""R20 Prong A falsifier: is the forced p-content a FILTRATION or flat?

For each sweep witness, the valuation profile v_ell(N(x_r)) across the band.
Accidental killers (ell = 1 mod n) carry the FORCED content; the designated
prime p carries forced + selection, so the contrast is the control.
"""
import json
from collections import Counter

def profile(row, ell):
    out = []
    for s in row['seps']:
        v, s = 0, abs(s)
        while s and s % ell == 0:
            s //= ell; v += 1
        out.append(v)
    return out

def run(path='experiments/results_pairsep_sweep.json'):
    d = json.load(open(path))
    for label, sel in [("accidental killers (ell = 1 mod n) -- FORCED content", 'extra'),
                       ("designated prime p -- forced + selection (control)", 'p')]:
        seen, flat, tot = Counter(), 0, 0
        for r in d:
            if sel == 'extra':
                for ls in (r.get('extra_primes') or {}):
                    ell = int(ls)
                    if (ell - 1) % r['n']: continue
                    pr = profile(r, ell); tot += 1; seen[tuple(pr)] += 1
                    if set(pr) == {1}: flat += 1
            else:
                if not r.get('observed_p_in_gcd'): continue
                pr = profile(r, r['p']); tot += 1; seen[tuple(pr)] += 1
                if set(pr) == {1}: flat += 1
        print(f"  {label}")
        print(f"    profiles: {dict(seen.most_common(8))}")
        print(f"    ALL-ONES (no filtration): {flat} of {tot} = {100*flat/tot:.0f}%")

if __name__ == '__main__':
    run()
