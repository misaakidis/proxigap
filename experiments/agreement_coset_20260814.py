#!/usr/bin/env python3
r"""CAT TEST: are agreement sets on smooth domains coset-structured?

Jo (ePrint 2026/1432) SS5.4, verbatim: "Progress therefore requires new
structural information about agreement sets on smooth domains."  The program's
candidate for that information is the COSET AGREEMENT THEOREM (CAT):

  On mu_n, the agreement sets A = Agree(P_gamma, c) of the incidences that
  carry beyond-Johnson richness are unions of residue classes mod g (fibres of
  the quotient mu_n -> mu_{n/g}), for g | n, up to O(1) exceptional points --
  while generic (gas) agreement sets carry no coset structure.

If CAT holds, Jo's shortening can shorten along WHOLE COSETS: the shortened
domain keeps its group structure (the fold!), the exponential transfer factor
becomes a fold-level count (comb + gas -- computable), and the pipeline
  CAT -> coset shortening -> fold descent (= the program's levels, C3)
      -> parity+norms+Markov (almost-all fields) -> finite audits
is a complete elementary architecture for constant-width beyond-Johnson MCA
on smooth domains at the three rates where delta_comb survived.

MEASUREMENT at (q=97, n=16, k=2, t=11), L = 5.  For every witness agreement
set A (close gamma, codeword with agreement >= L):
  fib(A) := largest fibre size 16/g such that A is EXACTLY a union of
            residue classes mod g;   e4(A), e8(A) := minimal symmetric-
            difference to a union of classes mod 4 / mod 2 (fibre 4 / 8).
Families: three rich skeleton pencils; the (9,8) inside-member line; random
lines' witness sets (the gas baseline); planted-noise words (baseline 2).

PRE-REGISTERED: skeleton witness sets are dominated by fib >= 2 with many at
fib in {4, 8} and e = 0; gas witness sets are dominated by fib = 1.
"""
import random

import numpy as np

Q, N, T = 97, 16, 11
L = N - T


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


W16 = pow(primitive_root(Q), (Q - 1) // 16, Q)
DOM = np.array([pow(W16, i, Q) for i in range(N)], dtype=np.int64)
c0, c1 = np.meshgrid(np.arange(Q), np.arange(Q), indexing="ij")
CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * DOM[None, :]) % Q).astype(np.int16)


def mono(a):
    return np.array([pow(int(x), a, Q) for x in DOM], dtype=np.int64)


def witness_sets(f1, f2):
    g = np.arange(Q, dtype=np.int64)
    P = ((f1[None, :] + g[:, None] * f2[None, :]) % Q).astype(np.int16)
    agree = (CW[:, None, :] == P[None, :, :]).sum(axis=2)
    out = []
    for gam in np.nonzero(agree.max(axis=0) >= L)[0]:
        for w in np.nonzero(agree[:, gam] >= L)[0]:
            out.append(frozenset(np.nonzero(CW[w] == P[gam])[0].tolist()))
    return set(out)


def fib_stats(A):
    best = 1
    for g in (1, 2, 4, 8):                    # fibre size 16/g
        classes = [set(range(r, N, g)) for r in range(g)]
        if all(c <= A or not (c & A) for c in classes):
            best = max(best, N // g)
    def e_at(g):
        return sum(min(len(c & A), len(c - A))
                   for c in (set(range(r, N, g)) for r in range(g)))
    return best, e_at(4), e_at(2)


def report(name, sets):
    if not sets:
        print(f"  {name:>22}: no witness sets")
        return
    fibs = [fib_stats(A) for A in sets]
    hist = {}
    for f, _, _ in fibs:
        hist[f] = hist.get(f, 0) + 1
    e4z = sum(1 for _, e4, _ in fibs if e4 <= 1)
    e8z = sum(1 for _, _, e8 in fibs if e8 <= 1)
    tot = len(fibs)
    print(f"  {name:>22}: {tot:>3} sets | exact-fibre hist"
          f" {dict(sorted(hist.items(), reverse=True))} |"
          f" within 1 of mod-4 union: {e4z}/{tot},"
          f" of mod-2 union: {e8z}/{tot}")


def main():
    print("CAT TEST at (q=97, n=16, k=2, t=11): coset structure of witness"
          " agreement sets (fibre = size of exact residue classes)")
    for a, b in ((9, 4), (8, 5), (13, 4)):
        report(f"skeleton ({a},{b})", witness_sets(mono(a), mono(b)))
    report("inside-member (9,8)", witness_sets(mono(9), mono(8)))

    rng = np.random.default_rng(2)
    gas = set()
    tries = 0
    while len(gas) < 40 and tries < 4000:
        f1 = rng.integers(0, Q, N).astype(np.int64)
        f2 = rng.integers(0, Q, N).astype(np.int64)
        gas |= witness_sets(f1, f2)
        tries += 1
    report(f"gas (random lines x{tries})", gas)

    rr = random.Random(5)
    planted = set()
    for _ in range(40):
        cw = CW[rr.randrange(Q * Q)].astype(np.int64).copy()
        pos = rr.sample(range(N), T)
        for i in pos:
            cw[i] = rr.randrange(Q)
        u = cw
        ag = (CW == u.astype(np.int16)[None, :]).sum(1)
        for w in np.nonzero(ag >= L)[0]:
            planted.add(frozenset(np.nonzero(CW[w] == u.astype(np.int16))[0]
                                  .tolist()))
    report("planted-noise words", planted)
    print("\n  FORK: skeleton dominated by fibre >= 2 (many 4/8) with gas at"
          " fibre 1  =>  CAT holds at this cell and Jo's")
    print("  'structural information about agreement sets on smooth domains'"
          " is the coset law; otherwise CAT dies here.")


if __name__ == "__main__":
    main()
