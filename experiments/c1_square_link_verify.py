#!/usr/bin/env python3
r"""Verify half-field factorization: |Nβ| = M_{n/2}(α)² always.

M_half = Norm_{Q(ζ_{n/2})/Q}(∑ f_e η^e), η=ζ².
Fold-OK Norm-square ⟺ |Nα| = M_half.

See notes/c1_square_link.md §6.
"""
from __future__ import annotations

import itertools
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_chebotarev_char0_lib import fD_of, orbit_rep_pair  # noqa: E402
from c1_chebotarev_oddpart import classify, is_prime_odd  # noqa: E402
from norm_rung_check import is_phi_n_divisible, norm_fD  # noqa: E402


def m_half(f: dict[int, int], n: int) -> int:
    half = n // 2
    h: dict[int, int] = {}
    for e, a in f.items():
        h[e % half] = h.get(e % half, 0) + a
    h = {e: a for e, a in h.items() if a}
    if not h or is_phi_n_divisible(h, half):
        return 0
    return abs(norm_fD(h, half))


def main() -> None:
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    n = 1 << v
    triples = list(itertools.combinations_with_replacement(range(n), 3))
    rng = random.Random(0)
    seen: set = set()
    both = 0
    sq_ok = 0
    fold_eq = 0
    fold_n = 0
    while both < samples and len(seen) < samples * 40:
        i, j = rng.sample(range(len(triples)), 2)
        rep = orbit_rep_pair(triples[i], triples[j], n)
        if rep in seen:
            continue
        seen.add(rep)
        a, b = sorted(rep)
        c = classify(a, b, n)
        if c is None or c["kind"] != "both":
            continue
        both += 1
        f = fD_of(a, b)
        mh = m_half(f, n)
        if c["Nb"] == mh * mh:
            sq_ok += 1
        o = int(c["odd"])
        if is_prime_odd(o) and c["Nb"] % o == 0:
            fold_n += 1
            if mh == c["Na"]:
                fold_eq += 1
    print(f"n={n} both={both}")
    print(f"  |Nβ|=M_half²: {sq_ok}/{both}")
    print(f"  fold-OK (q|Nβ): M_half==|Nα| in {fold_eq}/{fold_n}")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
