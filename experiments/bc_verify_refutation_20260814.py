#!/usr/bin/env python3
r"""VERIFY THE REFUTATION: reproduce the n=32 line with B = 58 > 57 and
re-count it by an INDEPENDENT algorithm.

The predictions run reported best-found 58 at (n=32, a=8), exceeding the
registered B_max = 2n-a+1 = 57 and thereby refuting the sharp form.  A
refutation must not rest on an unsaved witness produced by one engine, so
this script:
  (1) deterministically replays the same hill-climb (seeds 300/301/302,
      3000 iterations, no wall-clock cap -- the original completed all
      9000, so the replay is exact);
  (2) saves the first line reaching B >= 58 to notes/data_bc_witness.txt;
  (3) re-counts that line by EXHAUSTIVE CODEWORD ENUMERATION (all q^2
      codewords, agreement by direct comparison) -- an algorithm sharing
      no code path with the hashing engine that found it.
Agreement of the two counts confirms the refutation; disagreement means
the engine, not the law, is what broke.
"""
import sys
import time

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from bc_band_census_20260814 import bad_count, domain, fits_line, mono

T0 = time.time()


def exhaustive_bad_count(f1, f2, dom, q, a):
    """Independent: enumerate ALL q^2 codewords, no hashing."""
    n = len(dom)
    c0, c1 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * dom[None, :]) % q
          ).astype(np.int32)
    B = 0
    for g in range(q):
        val = ((f1 + g * f2) % q).astype(np.int32)
        ag = (CW == val[None, :]).sum(axis=1)
        rows = np.nonzero(ag >= a)[0]
        for r_ in rows:
            A = np.nonzero(CW[r_] == val)[0]
            ok1 = bool((CW[:, A] == f1[A].astype(np.int32)[None, :])
                       .all(axis=1).any())
            ok2 = bool((CW[:, A] == f2[A].astype(np.int32)[None, :])
                       .all(axis=1).any())
            if not (ok1 and ok2):
                B += 1
                break
    return B


def main():
    q, n, a = 97, 32, 8
    dom = domain(q, n)
    target = 58
    found = None
    for seed in (300, 301, 302):
        r2 = np.random.default_rng(seed)
        f1, f2 = mono(17, dom, q).copy(), mono(8, dom, q).copy()
        b = bad_count(f1, f2, dom, q, a)
        for _ in range(3000):
            tgt = f1 if r2.integers(0, 2) == 0 else f2
            pos = int(r2.integers(0, n))
            old = int(tgt[pos])
            tgt[pos] = int(r2.integers(0, q))
            nb = bad_count(f1, f2, dom, q, a)
            if nb >= b:
                b = nb
            else:
                tgt[pos] = old
        print(f"  seed {seed}: climb reached B = {b}"
              f"   ({time.time() - T0:.0f}s)")
        if found is None and b >= target:
            found = (seed, b, f1.copy(), f2.copy())
    if found is None:
        print("\n  REPLAY DID NOT REPRODUCE B >= 58 -- the reported"
              " refutation is NOT confirmed; treat 58 as unverified.")
        return
    seed, b, f1, f2 = found
    print(f"\n  witness from seed {seed}, hashing engine: B = {b}")
    bb = exhaustive_bad_count(f1, f2, dom, q, a)
    print(f"  independent exhaustive recount:            B = {bb}")
    print(f"  ENGINES AGREE: {b == bb}"
          f"   -> refutation of B_max = 57 {'CONFIRMED' if bb > 57 else 'NOT confirmed'}")
    with open("/home/user/proxigap/notes/data_bc_witness.txt", "w") as fh:
        fh.write(f"# extremal line at (q={q}, n={n}, a={a}), seed {seed}\n")
        fh.write(f"# hashing engine B = {b}; exhaustive recount B = {bb}\n")
        fh.write(f"# registered prediction was 2n-a+1 = 57\n")
        fh.write("f1 = " + ",".join(str(int(x)) for x in f1) + "\n")
        fh.write("f2 = " + ",".join(str(int(x)) for x in f2) + "\n")
    print(f"  witness saved to notes/data_bc_witness.txt")
    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
