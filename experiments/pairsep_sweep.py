#!/usr/bin/env python3
"""Sweep experiments/pairsep_certificate.py's certify() over every stored
sporadic witness in the pte_pair_census checkpoint (coordinator request,
mid S/T-job addition). Scratchpad-only driver, not a house-convention
deliverable (pairsep_certificate.py itself is the deliverable, already
committed).
"""
import sys
import json
import re

sys.path.insert(0, "/home/user/proxigap")
from experiments.pairsep_certificate import certify

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "pte_pair_census_CHECKPOINT.json")


def bits_from_bin_str(s, n):
    v = int(s, 2)
    return sorted(i for i in range(n) if v & (1 << i))


def factor(n):
    fs = {}
    m, d = n, 2
    while d * d <= m:
        while m % d == 0:
            fs[d] = fs.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        fs[m] = fs.get(m, 0) + 1
    return fs


def main():
    state = json.load(open(CHECKPOINT_PATH))
    results = []
    n_checked = 0
    for cellkey, res in state.items():
        n = res["n"]
        q = res["q"]
        for pstr, entry in res.get("per_prime", {}).items():
            p = int(pstr)
            for (abin, bbin, cls, kind) in entry.get("witnesses", []):
                if kind != "sporadic":
                    continue
                A = bits_from_bin_str(abin, n)
                B = bits_from_bin_str(bbin, n)
                seps, g = certify(n, q, A, B)
                odd_factors = {pf: e for pf, e in factor(g).items() if pf != 2} if g else {}
                observed_p_in_gcd = (g % p == 0) if g else False
                extra_primes = {pf: e for pf, e in odd_factors.items() if pf != p}
                results.append(dict(
                    cell=cellkey, n=n, q=q, p=p, A=A, B=B, seps=seps, gcd=g,
                    odd_factors=odd_factors, observed_p_in_gcd=observed_p_in_gcd,
                    extra_primes=extra_primes))
                n_checked += 1

    print(f"certified {n_checked} stored sporadic witnesses across "
          f"{len(state)} cells\n")

    n_isolated = 0        # gcd's only odd prime is the one observed
    n_unobserved_flag = 0  # gcd has an odd prime NOT equal to observed p
    n_p_missing = 0        # observed p doesn't even divide the gcd (should not happen)
    max_gcd = 0
    max_factor_count = 0
    biggest = None
    for r in results:
        odd_primes = set(r["odd_factors"].keys())
        if odd_primes == {r["p"]}:
            n_isolated += 1
        if r["extra_primes"]:
            n_unobserved_flag += 1
        if not r["observed_p_in_gcd"]:
            n_p_missing += 1
        if r["gcd"] > max_gcd:
            max_gcd = r["gcd"]
        if len(odd_primes) > max_factor_count:
            max_factor_count = len(odd_primes)
            biggest = r

    print(f"isolated (gcd's ONLY odd prime = the observed p): {n_isolated}/{n_checked}")
    print(f"flagged (gcd has an odd prime factor OTHER than the observed p): "
          f"{n_unobserved_flag}/{n_checked}")
    print(f"ANOMALY (observed p does not even divide gcd -- should never happen "
          f"if census and certificate agree): {n_p_missing}/{n_checked}")
    print(f"max gcd found: {max_gcd}")
    print(f"max # distinct odd prime factors in any gcd: {max_factor_count}")

    if n_unobserved_flag:
        print(f"\nflagged witnesses (extra odd primes beyond the observed one):")
        for r in results:
            if r["extra_primes"]:
                print(f"  {r['cell']} p={r['p']}: A={r['A']} B={r['B']} gcd={r['gcd']} "
                      f"odd_factors={r['odd_factors']} extra={r['extra_primes']}")

    if n_p_missing:
        print(f"\n*** ANOMALIES (observed p not in gcd) ***")
        for r in results:
            if not r["observed_p_in_gcd"]:
                print(f"  {r['cell']} p={r['p']}: A={r['A']} B={r['B']} seps={r['seps']} gcd={r['gcd']}")

    print(f"\nlargest-factor-count witness: {biggest}")

    with open("/tmp/pairsep_sweep_results.json", "w") as f:
        json.dump(results, f, indent=1)
    print(f"\nfull results written to /tmp/pairsep_sweep_results.json ({len(results)} entries)")


if __name__ == "__main__":
    main()
