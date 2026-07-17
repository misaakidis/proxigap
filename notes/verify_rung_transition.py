"""Transition-edge rung census at (32,5), a in {8,9} (roadmap S6).

Even-word instance of the Rung Theorem (rung_theorem.md Cor. 1):
odd a uses ceil(a/2) for the even-sector half-level threshold.

PREDICTIONS (recorded in descent_certificate_roadmap.md before run):
  1. Identity exact: a=8 -> Lambda_4(16)+Curve_8; a=9 (odd) ->
     Lambda_5(16)+Curve_9 via ceil(a/2) lift of even-sector threshold.
  2. Curve sector interpolates annealed-dominated (a=6) -> empty (a=10):
     a=8: O(1)-O(10) ~ annealed proxy; a=9: 0 or handful.
  3. Direct C(32,a) and descent agree digit-exactly.

RESULT [FACT-C]: all three HOLD; 12/12 identity PASS; curve = O(10) at
a=8, empty at a=9. See roadmap S6 transition-edge RESULTS.

Both paths: direct subset/interpolation and descent (level-16 RS +
curve enumerator from verify_rung_curve).
"""
from __future__ import annotations

import sys
import time
from itertools import combinations, islice

import numpy as np
import sympy as sp

sys.path.insert(0, "notes")
from verify_rung32 import build_domain, interp_coeffs  # noqa: E402
from verify_rung_curve import (  # noqa: E402
    curve_census,
    make_fiber_word,
    rs_census,
)

N = 32
M = 5
BATCH = 200_000


def lam_set_batched(r, D, p, m, a, batch=BATCH):
    """Direct subset census with batch progress; same semantics as lam_set."""
    out = set()
    n = len(D)
    D_t = tuple(int(x) for x in D)
    r_t = tuple(int(r[i]) for i in range(n))
    total = 0
    t0 = time.time()
    combos = combinations(range(n), a)
    while True:
        chunk = list(islice(combos, batch))
        if not chunk:
            break
        for S in chunk:
            xs = [D_t[i] for i in S[:m]]
            ys = [r_t[i] for i in S[:m]]
            c = interp_coeffs(xs, ys, p, m)
            ok = True
            for i in S[m:]:
                v = 0
                for cf in reversed(c):
                    v = (v * D_t[i] + cf) % p
                if v != r_t[i]:
                    ok = False
                    break
            if ok:
                out.add(c)
        total += len(chunk)
        if total % (batch * 5) == 0 or not chunk:
            rate = total / max(time.time() - t0, 1e-9)
            print(f"      direct progress {total} subsets ({rate:.0f}/s, "
                  f"|L|={len(out)})", flush=True)
    return out


def even_project(c):
    """Even codeword <=> odd-degree coeffs vanish (m=5: c1=c3=0)."""
    return c[1] == 0 and c[3] == 0


def run_one(p, a, seed=7, nwords=3, do_direct=True):
    rng = np.random.default_rng(seed)
    D32 = build_domain(p, N)
    D16 = list({x * x % p for x in D32})
    assert len(D16) == 16
    sq = {}
    for x in D32:
        sq.setdefault(x * x % p, x)
    a_half = (a + 1) // 2  # ceil(a/2): even-sector threshold lift
    v2 = ((p - 1) & -(p - 1)).bit_length() - 1
    print(f"\n=== p={p} (v2={v2}) a={a}  even-sector <-> Lambda_{a_half}(16,3) ===")
    rows = []
    for w in range(nwords):
        t0 = time.time()
        r_vals, f = make_fiber_word(D32, p, rng)
        rt_vals = {y: f[pow(y, 2, p)] for y in D16}
        r32 = np.array([r_vals[x] for x in D32], dtype=np.int64)

        # --- descent ---
        t_d = time.time()
        even_desc = rs_census(rt_vals, D16, p, 3, a_half)
        curve = curve_census(rt_vals, D16, sq, p, a)
        t_desc = time.time() - t_d
        lam_desc = len(even_desc) + len(curve)

        # --- direct (optional; expensive at a=9) ---
        if do_direct:
            t_r = time.time()
            L32 = lam_set_batched(r32, D32, p, M, a)
            even_dir = {c for c in L32 if even_project(c)}
            mixed_dir = L32 - even_dir
            proj = {(c[0], c[2], c[4]) for c in even_dir}
            # curve keys: (q0_0,q0_1,q0_2,q1_0,q1_1) = (c0,c2,c4,c1,c3)
            mixed_keys = {(c[0], c[2], c[4], c[1], c[3]) for c in mixed_dir}
            ok_even = proj == even_desc
            ok_mixed = mixed_keys == curve
            ok_id = len(L32) == lam_desc and ok_even and ok_mixed
            t_dir = time.time() - t_r
            print(
                f"  word{w}: DIRECT |L|={len(L32)} even={len(even_dir)} "
                f"mixed={len(mixed_dir)} [{t_dir:.0f}s]; "
                f"DESCENT even={len(even_desc)} curve={len(curve)} "
                f"total={lam_desc} [{t_desc:.0f}s]; "
                f"identity {'PASS' if ok_id else 'FAIL'} "
                f"(even={'PASS' if ok_even else 'FAIL'} "
                f"mixed={'PASS' if ok_mixed else 'FAIL'}) "
                f"[{time.time()-t0:.0f}s]",
                flush=True,
            )
            rows.append(
                dict(
                    even=len(even_desc),
                    curve=len(curve),
                    total=lam_desc,
                    direct=len(L32),
                    ok=ok_id,
                )
            )
        else:
            print(
                f"  word{w}: DESCENT even={len(even_desc)} curve={len(curve)} "
                f"total={lam_desc} [{t_desc:.0f}s]",
                flush=True,
            )
            rows.append(
                dict(even=len(even_desc), curve=len(curve), total=lam_desc)
            )
    return rows


if __name__ == "__main__":
    # usage: python3 notes/verify_rung_transition.py [descent|both] [a ...]
    mode = sys.argv[1] if len(sys.argv) > 1 else "both"
    do_direct = mode != "descent"
    thresholds = [int(x) for x in sys.argv[2:]] or [8, 9]
    print(
        f"mode={mode} thresholds={thresholds} "
        f"(predictions in descent_certificate_roadmap.md)",
        flush=True,
    )
    for a in thresholds:
        for p in (97, 193):
            run_one(p, a, do_direct=do_direct)
