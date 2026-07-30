#!/usr/bin/env python3
"""R104 (task, the generators/gauge/least-action synthesis) item 1 --
IS harith CONFINED TO THE sigma-ANTI (ODD) SECTOR?

THE CANDIDATE (DEEP e8f37e7): Z/n as the discrete circle has two spin
structures (a torsor over H^1(S^1; Z/2) = Z/2, sourced), and the
sigma-fixed / sigma-anti-fixed decomposition of R89 IS that pair, so
harith -- which R89 measured to have its EXTREMAL class on the anti
sector -- is "confined to the odd spin structure, as fermions live in
the anti-periodic sector".

THE COVER, CORRECTED FIRST (the note names Z/2n -> Z/n; that is the
wrong level).  sigma(x) = x + n/2 is the deck transformation of
        pi : Z/n  -->  Z/(n/2),      x  |-->  x mod n/2
whose fibres are exactly {x, x + n/2} = the mu_2-BLOCKS, i.e. PI IS THE
FOLD.  Pullbacks along pi are the sigma-INVARIANT functions and the
anti-invariant ones are the "anti-periodic" sections, so the two
isotypic pieces of pi_* are the sections of the two Z/2-line-bundles on
the BASE circle Z/(n/2).  On Z/2n -> Z/n the analogous split is by the
parity of the Z/2n-frequency, and every pullback of a Z/n-character has
EVEN Z/2n-frequency -- so that cover collapses sigma-parity entirely and
cannot carry the identification.

EXACT SECTOR TEST (no Fourier needed, pure integer arithmetic):
  c is sigma-EVEN  <=>  c(x) = c(x + n/2)  for all x   <=> chat supported
                                                          on even m
  c is sigma-ODD   <=>  c(x) = -c(x + n/2) for all x   <=> chat supported
                                                          on odd m
(equivalent by chat_sigma(m) = (-1)^m chat(m); the pointwise form is
exact over Z and is what is used here).

WHAT THIS SCRIPT MEASURES, over the EXHAUSTIVE sporadic set at several
cells: how many sporadic pairs are pure-even, pure-odd, and mixed.

TWO PREDICTIONS GOING IN, both provable:
  (P1) PURE-EVEN IS ALWAYS EMPTY.  c = 1_A - 1_B with A, B disjoint and
       c(x) = c(x+n/2) forces every block to lie wholly in A, wholly in
       B, or wholly outside -- so A and B are BLOCK UNIONS and the pair
       is a block pair, not sporadic.  One line, any n, t, q.
  (P2) PURE-ODD IS EMPTY AT t = 2 BUT NOT IN GENERAL.  c(x) = -c(x+n/2)
       forces B = sigma(A) with A disjoint from sigma(A); band-vanishing
       at an ODD row r then reads chat(r) = 2*syn_r(A) = 0, i.e.
       syn_r(A) = 0.  At t = 2, q = 1 that forces A to be a block
       (R102 step (i)), contradicting A disjoint from sigma(A) -- so
       EMPTY.  At t >= 4 a zero-syndrome A with no antipodal pair can
       exist, so the sector should be POPULATED.
If (P2) holds the confinement claim is refuted twice over: the odd
sector is not where harith lives, and it is not even empty in the way
t = 2 suggested.

Run: python3 experiments/r104_spin_sectors.py
"""
import json
import sys
from itertools import combinations

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, d0, is_block_config)

OUT_JSON = "/home/user/proxigap/experiments/results_r104_spin_sectors.json"


def sector(cvec, n):
    """exact sigma-sector of c: 'even', 'odd', or 'mixed'."""
    h = n // 2
    ev = all(cvec[x] == cvec[(x + h) % n] for x in range(n))
    od = all(cvec[x] == -cvec[(x + h) % n] for x in range(n))
    if ev and od:
        return "zero"
    if ev:
        return "even"
    if od:
        return "odd"
    return "mixed"


def cell(n, t, q, p):
    assert is_prime(p) and (p - 1) % n == 0
    D = d0(q)
    g = order_n_generator(p, n)
    pts = [pow(g, i, p) for i in range(n)]
    pw = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]

    by_syn = {}
    for S in combinations(range(n), t):
        key = tuple(sum(pw[x][r] for x in S) % p for r in range(q))
        by_syn.setdefault(key, []).append(S)

    counts = {"even": 0, "odd": 0, "mixed": 0, "zero": 0}
    n_block, n_spor = 0, 0
    odd_examples = []
    for _, fam in by_syn.items():
        for A, B in combinations(fam, 2):
            if set(A) & set(B):
                continue
            bmA = sum(1 << x for x in A)
            bmB = sum(1 << x for x in B)
            if is_block_config(bmA, n, D) and is_block_config(bmB, n, D):
                n_block += 1
                continue
            n_spor += 1
            c = [0] * n
            for x in A:
                c[x] = 1
            for x in B:
                c[x] = -1
            s = sector(c, n)
            counts[s] += 1
            if s == "odd" and len(odd_examples) < 3:
                odd_examples.append(dict(A=list(A), B=list(B)))
    return dict(n=n, t=t, q=q, p=p, D=D,
                block_pairs=n_block, sporadic=n_spor,
                sectors=counts, odd_examples=odd_examples,
                pure_fraction=(0 if n_spor == 0 else
                               (counts["even"] + counts["odd"]) / n_spor))


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    cells = [(16, 2, 1, 97), (16, 4, 1, 97), (16, 4, 3, 97),
             (32, 2, 1, 193), (32, 4, 1, 193), (32, 4, 3, 193),
             (32, 4, 1, 97)]
    # (32, 6, 1, 193) was attempted and ABANDONED: at q = 1 the C(32,6) =
    # 906,192 subsets fall into only p = 193 syndrome buckets, so the
    # within-bucket pairing is ~2.1e9 pairs -- not a scale problem worth
    # solving here, since t = 4 already populates the pure-odd sector and
    # settles the question.
    out = []
    print(f"{'n':>4} {'t':>3} {'q':>3} {'p':>5} {'block':>7} {'sporadic':>9} "
          f"{'even':>6} {'odd':>6} {'mixed':>8} {'pure%':>7}")
    for (n, t, q, p) in cells:
        r = cell(n, t, q, p)
        out.append(r)
        s = r["sectors"]
        print(f"{n:>4} {t:>3} {q:>3} {p:>5} {r['block_pairs']:>7} "
              f"{r['sporadic']:>9} {s['even']:>6} {s['odd']:>6} "
              f"{s['mixed']:>8} {100*r['pure_fraction']:>6.3f}%")
        if r["odd_examples"]:
            print(f"        pure-ODD example: A={r['odd_examples'][0]['A']} "
                  f"B={r['odd_examples'][0]['B']}")

    print()
    print("  (P1) pure-EVEN total over all cells:",
          sum(r["sectors"]["even"] for r in out), "  [predicted 0]")
    print("  (P2) pure-ODD at t=2:",
          [r["sectors"]["odd"] for r in out if r["t"] == 2], " [predicted 0]")
    print("  (P2) pure-ODD at t>=4:",
          [(r["n"], r["t"], r["q"], r["p"], r["sectors"]["odd"])
           for r in out if r["t"] >= 4])
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwrote {OUT_JSON}")


if __name__ == "__main__":
    main()
