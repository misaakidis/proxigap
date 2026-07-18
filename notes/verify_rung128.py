"""Third rung 128->64 double descent (roadmap S6 / T3).

PREDICTIONS (recorded in descent_certificate_roadmap.md before run):
  p=257 (v2=8, 128|p-1; one w4 accident at s=16), a=14 fiber word:
  1. identity exact at both rungs (even-word Cor. 1);
  2. Curve_14(64) empty and Curve_7(32) empty;
  3. even sector 0 or handful;
  4. enumerator cost ~38x level-32 (not flat) — ~30-60 min 8-core
     exhaustive for C(64,5)*2^5 ~ 244M configs.

Double descent:
  Lambda_14(128,5) = Lambda_7(64,3) + Curve_14(64)
  Lambda_7(64,3)   = Lambda_4(32,2) + Curve_7(32)   [m=3 middle rung]
"""
from __future__ import annotations

import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from itertools import combinations, product
from math import comb

import numpy as np

sys.path.insert(0, "notes")
from verify_rung32 import build_domain, interp_coeffs  # noqa: E402
from verify_rung_curve import make_fiber_word, solve5  # noqa: E402


def v2(p: int) -> int:
    return ((p - 1) & -(p - 1)).bit_length() - 1


def rs_census_dict(r_vals, D, p, m, a):
    out = set()
    n = len(D)
    for S in combinations(range(n), a):
        xs = [D[i] for i in S[:m]]
        ys = [r_vals[D[i]] for i in S[:m]]
        c = interp_coeffs(xs, ys, p, m)
        ok = True
        for i in S[m:]:
            v = 0
            for cf in reversed(c):
                v = (v * D[i] + cf) % p
            if v != r_vals[D[i]]:
                ok = False
                break
        if ok:
            out.add(c)
    return out


def curve_census_m5_chunk(args):
    """Worker: enumerate a given list of 5-subsets (with all sign patterns)."""
    (Dh, sq_items, rt_items, p, a_units, subsets) = args
    sq = dict(sq_items)
    rt_vals = dict(rt_items)
    found = set()
    for S5 in subsets:
        ys = [Dh[i] for i in S5]
        for signs in product((1, -1), repeat=5):
            rows = []
            rhs = []
            for y, s in zip(ys, signs):
                x = sq[y] * s % p
                rows.append([1, y, y * y % p, x, x * y % p])
                rhs.append(rt_vals[y])
            sol = solve5(rows, rhs, p)
            if sol is None:
                continue
            q0 = (sol[0], sol[1], sol[2])
            q1 = (sol[3], sol[4])
            if q1[0] == 0 and q1[1] == 0:
                continue
            key = q0 + q1
            if key in found:
                continue
            twoE = Sc = 0
            for y in Dh:
                q0y = (q0[0] + q0[1] * y + q0[2] * y * y) % p
                q1y = (q1[0] + q1[1] * y) % p
                ry = rt_vals[y]
                if q1y == 0:
                    twoE += 2 * (q0y == ry)
                else:
                    Sc += ((ry - q0y) ** 2 - y * q1y * q1y) % p == 0
            if twoE + Sc >= a_units:
                found.add(key)
    return found


def curve_census_m5_parallel(rt_vals, Dh, sq, p, a_units, nworkers=8):
    """Exhaustive Curve census for parent m=5 (5 vars). CLAIM: exhaustive."""
    all_subs = list(combinations(range(len(Dh)), 5))
    ncomb = len(all_subs)
    chunk = (ncomb + nworkers - 1) // nworkers
    sq_items = tuple(sq.items())
    rt_items = tuple(rt_vals.items())
    Dh_l = list(Dh)
    tasks = []
    for w in range(nworkers):
        start = w * chunk
        stop = min(ncomb, (w + 1) * chunk)
        if start >= stop:
            continue
        tasks.append((Dh_l, sq_items, rt_items, p, a_units, all_subs[start:stop]))
    found = set()
    t0 = time.time()
    print(f"    dispatching {ncomb} 5-subsets across {len(tasks)} workers", flush=True)
    with ProcessPoolExecutor(max_workers=nworkers) as ex:
        futs = [ex.submit(curve_census_m5_chunk, t) for t in tasks]
        done = 0
        for fut in as_completed(futs):
            found |= fut.result()
            done += 1
            print(
                f"    curve worker done {done}/{len(tasks)} "
                f"|found|={len(found)} [{time.time()-t0:.0f}s]",
                flush=True,
            )
    return found


def curve_census_m3(rt_vals, Dh, sq, p, a_units):
    """Middle-rung curve for m=3: q0 deg<=1, q1 constant (3 vars).
    q1!=0 => E=0, need S>=a; enumerate C(h,3)*2^3 (exhaustive)."""
    found = set()
    h = len(Dh)
    for S3 in combinations(range(h), 3):
        ys = [Dh[i] for i in S3]
        for signs in product((1, -1), repeat=3):
            M = []
            for y, s in zip(ys, signs):
                x = sq[y] * s % p
                M.append([1, y, x, rt_vals[y]])
            singular = False
            for col in range(3):
                piv = next((r for r in range(col, 3) if M[r][col] % p), None)
                if piv is None:
                    singular = True
                    break
                M[col], M[piv] = M[piv], M[col]
                inv = pow(M[col][col], p - 2, p)
                M[col] = [v * inv % p for v in M[col]]
                for r in range(3):
                    if r != col and M[r][col] % p:
                        f = M[r][col]
                        M[r] = [(M[r][j] - f * M[col][j]) % p for j in range(4)]
            if singular:
                continue
            q00, q01, q10 = M[0][3], M[1][3], M[2][3]
            if q10 == 0:
                continue
            key = (q00, q01, q10)
            if key in found:
                continue
            Sc = sum(
                ((rt_vals[y] - (q00 + q01 * y) % p) ** 2 - y * q10 * q10) % p == 0
                for y in Dh
            )
            if Sc >= a_units:
                found.add(key)
    return found


def rung_128(p=257, a=14, seed=7, nworkers=8):
    assert (p - 1) % 128 == 0, p
    t_all = time.time()
    rng = np.random.default_rng(seed)
    D128 = build_domain(p, 128)
    D64 = list({x * x % p for x in D128})
    assert len(D64) == 64
    D32 = list({y * y % p for y in D64})
    assert len(D32) == 32
    sq64 = {}
    for x in D128:
        sq64.setdefault(x * x % p, x)
    sq32 = {}
    for y in D64:
        sq32.setdefault(y * y % p, y)

    # fiber word r=f(x^4) on mu_128; pushdowns r~(y)=f(y^2), r~~(z)=f(z)
    _, f = make_fiber_word(D128, p, rng)
    rt64 = {y: f[pow(y, 2, p)] for y in D64}
    rt32 = {z: f[z] for z in D32}

    a_half = (a + 1) // 2
    a_quarter = (a_half + 1) // 2

    print(
        f"p={p} v2={v2(p)} a={a}: double descent "
        f"Lambda_{a}(128,5) = Lambda_{a_half}(64,3) + Curve_{a}(64)",
        flush=True,
    )
    print(
        f"  and Lambda_{a_half}(64,3) = Lambda_{a_quarter}(32,2) "
        f"+ Curve_{a_half}(32)",
        flush=True,
    )

    t0 = time.time()
    even32 = rs_census_dict(rt32, D32, p, 2, a_quarter)
    curve32 = curve_census_m3(rt32, D32, sq32, p, a_half)
    lam64 = len(even32) + len(curve32)
    print(
        f"  middle (64->32): even=Lambda_{a_quarter}(32,2)={len(even32)} "
        f"curve_{a_half}(32)={len(curve32)} => Lambda_{a_half}(64,3)={lam64} "
        f"[{time.time()-t0:.1f}s]",
        flush=True,
    )

    print(
        f"  top Curve_{a}(64): exhaustive C(64,5)*32={comb(64,5)*32} "
        f"with {nworkers} workers (CLAIM: exhaustive)",
        flush=True,
    )
    t1 = time.time()
    curve64 = curve_census_m5_parallel(rt64, D64, sq64, p, a, nworkers=nworkers)
    t_curve = time.time() - t1
    total = lam64 + len(curve64)
    print(
        f"  DESCENT TOTAL Lambda_{a}(128,5) = {lam64} + {len(curve64)} = {total} "
        f"[curve {t_curve:.0f}s; wall {time.time()-t_all:.0f}s]",
        flush=True,
    )
    return dict(
        even64=lam64,
        curve64=len(curve64),
        total=total,
        even32=len(even32),
        curve32=len(curve32),
        t_curve=t_curve,
    )


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 257
    a = int(sys.argv[2]) if len(sys.argv) > 2 else 14
    nw = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    rung_128(p=p, a=a, nworkers=nw)
