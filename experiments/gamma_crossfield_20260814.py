#!/usr/bin/env python3
r"""CROSS-FIELD γ-MATCHING — the registered C4 test.

notes/FUNDAMENTALS_BRAINSTORM_20260814.md:
  Run the same pencil (a,b) at two primes p ≠ p' and check that the bad-γ
  sets are images of the same cyclotomic expressions (match γ at p to γ' at
  p' through the two embeddings of ζ_M).

E4 at (q=97, n=16, k=2, t=11) found:
  skeleton (9,4) and (8,5): every nonzero bad γ has order 96 (a torsion-coset
      signature, not 2-power torsion);
  skeleton (13,4): every bad γ has 2-power order (order | 32).

PRE-REGISTERED (before the run), at the same (n=16, k=2, t=11) cell, pencils
(9,4), (8,5), (13,4), on primes p ≡ 1 (mod 96) so that μ_96 sits in every F_p
and discrete logs are in the common group ℤ/96ℤ:

  H_match: there exists u ∈ (ℤ/96ℤ)* such that the exponent set of nonzero
      bad γ at p' equals u · (exponent set at p).  That is Gal(ℚ(ζ_96)/ℚ)
      identification of the same cyclotomic list.
  H_pin: some such u also lies in the subgroup ≡ 1 (mod 16), i.e. in
      Gal(ℚ(ζ_96)/ℚ(ζ_16)) — the match respects the identification of the
      evaluation domain μ_16.
  H_ratio: the pairwise-ratio exponent sets (a Galois-invariant) are EQUAL
      across fields with no u-twist.  Weaker than H_match, still catalogue.
  H_harvest: if a hybrid/greedy champion's bad-γ set also matches, C5's halo
      is catalogue-valued too.  (Registered as the extension; expected to
      FAIL — E4's hybrid was the whole F_p^*, which cannot match.)

A positive H_match on the skeleton pencils is direct evidence that skeleton
incidence data is catalogue-valued, which is what C4 needs to push
parity+norms+Markov from configurations to lines.
"""
from __future__ import annotations

import math
import os
from collections import Counter

import numpy as np

OUT = os.path.join(os.path.dirname(__file__), "..", "notes",
                   "data_gamma_crossfield.txt")

N, T = 16, 11
L = N - T
PENCILS = ((9, 4), (8, 5), (13, 4))
# 96 | (p-1); first four primes ≡ 1 (mod 96)
FIELDS = (97, 193, 577, 673)


def mr_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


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


def units_mod(m):
    return [u for u in range(1, m) if math.gcd(u, m) == 1]


def dlog_mod(base, x, p, order):
    """Discrete log of x base `base`, assuming x is in <base> of given order."""
    # baby-step for order 96 is trivial
    cur = 1
    for e in range(order):
        if cur == x:
            return e
        cur = (cur * base) % p
    return None


def setup(p):
    g = primitive_root(p)
    w16 = pow(g, (p - 1) // 16, p)
    w96 = pow(g, (p - 1) // 96, p)
    assert pow(w16, 16, p) == 1 and w16 != 1
    assert pow(w96, 96, p) == 1 and pow(w96, 48, p) != 1
    # pin: w16 should be a 16th-power of w96 (w96^6 has order 16)
    w16_from_96 = pow(w96, 6, p)
    # may differ from w16 by Gal(Q(ζ_16)/Q); record the exponent
    # w16 = (w96^6)^s for some odd s
    pin = None
    for s in range(16):
        if pow(w16_from_96, s, p) == w16:
            pin = s
            break
    dom = np.array([pow(w16, i, p) for i in range(N)], dtype=np.int64)
    c0, c1 = np.meshgrid(np.arange(p), np.arange(p), indexing="ij")
    cw = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * dom[None, :]) % p).astype(
        np.int16)
    return {"p": p, "g": g, "w16": w16, "w96": w96, "pin": pin,
            "dom": dom, "cw": cw}


def mono(ctx, a):
    return np.array([pow(int(x), a, ctx["p"]) for x in ctx["dom"]],
                    dtype=np.int64)


def bad_gammas(ctx, f1, f2):
    p = ctx["p"]
    P = ((f1[None, :] + np.arange(p, dtype=np.int64)[:, None] * f2[None, :])
         % p).astype(np.int16)
    cw = ctx["cw"]
    hits = []
    ch = 32 if p > 200 else p
    for s in range(0, p, ch):
        e = min(s + ch, p)
        agree = (cw[:, None, :] == P[None, s:e, :]).sum(axis=2)
        hits.extend(int(x + s) for x in np.nonzero(agree.max(axis=0) >= L)[0])
    return hits


def exponents(ctx, gams):
    """Map nonzero bad γ into ℤ/96ℤ via dlog base w96.  None if not in μ_96."""
    out = []
    missing = 0
    for x in gams:
        if x == 0:
            out.append(None)  # the additive 0, not in G_m
            continue
        e = dlog_mod(ctx["w96"], x, ctx["p"], 96)
        if e is None:
            missing += 1
        out.append(e)
    return out, missing


def order_in_fp(x, p):
    if x == 0:
        return 0
    m = p - 1
    o = m
    # factor m enough for 96-smooth fields
    for q in (2, 3, 5, 7, 11, 13):
        while o % q == 0 and pow(x, o // q, p) == 1:
            o //= q
    return o


def galois_match(S, T, modulus=96, pin_mod=None):
    """Does some u ∈ (ℤ/m)* send S to T?  If pin_mod, restrict u ≡ 1 mod pin_mod
    (or more generally u ≡ unit that could be 1 mod 16 after accounting for
    the two fields' μ_16 pins — handled by the caller).
    Returns (ok, list of u).
    """
    S = {e for e in S if e is not None}
    T = {e for e in T if e is not None}
    if S == T and not S:
        return True, [1]
    hits = []
    for u in units_mod(modulus):
        if pin_mod is not None and u % pin_mod != 1:
            continue
        if {(u * e) % modulus for e in S} == T:
            hits.append(u)
    return bool(hits), hits


def ratio_set(exps, modulus=96):
    S = [e for e in exps if e is not None]
    return frozenset((a - b) % modulus for a in S for b in S)


def mu16_coset(ctx, gams):
    """Nonzero bad γ form a single right-coset of μ_16 iff all pairwise
    ratios lie in μ_16.  Field-independent; does not need 96 | (p-1)."""
    p, w16 = ctx["p"], ctx["w16"]
    nz = [g for g in gams if g]
    if len(nz) < 2:
        return True, 0, 0
    inv = pow(nz[0], p - 2, p)
    in_h = 0
    for a in nz:
        r = (a * inv) % p
        if dlog_mod(w16, r, p, 16) is not None:
            in_h += 1
    return in_h == len(nz), in_h, len(nz)


def report_pencil(name, table, ctxs):
    lines = [f"\n=== pencil {name} ==="]
    for p, info in table.items():
        gams = info["gams"]
        ords = info["ords"]
        exps = [e for e in info["exps"] if e is not None]
        n0 = sum(1 for g in gams if g == 0)
        lines.append(
            f"  p={p:>4}: {len(gams):>3} bad γ  (0 appears {n0} times); "
            f"orders {Counter(ords)}; "
            f"in μ_96: {len(exps)}/{len(gams)-n0} nonzero; "
            f"exponents {sorted(exps)}")
    # μ_16-coset test — the field-independent statement
    lines.append("  μ_16-coset (pairwise ratios in μ_16; independent of 96 | p-1):")
    for p, info in table.items():
        ok, nh, n = mu16_coset(ctxs[p], info["gams"])
        lines.append(f"    p={p}: {ok}  ({nh}/{n} ratios from γ0 land in μ_16)")
    ps = list(table)
    p0 = ps[0]
    S0 = table[p0]["exps"]
    lines.append(f"\n  H_match vs p={p0} (any Gal(ℚ(ζ_96)/ℚ) = (ℤ/96ℤ)*):")
    for p in ps[1:]:
        ok, us = galois_match(S0, table[p]["exps"], 96, pin_mod=None)
        lines.append(f"    p={p}: {ok}  u={us[:12]}{'...' if len(us)>12 else ''}"
                     f"  ({len(us)} units)")
    lines.append(f"  H_pin vs p={p0} (u ≡ 1 mod 16, Gal over ℚ(ζ_16)):")
    for p in ps[1:]:
        ok, us = galois_match(S0, table[p]["exps"], 96, pin_mod=16)
        lines.append(f"    p={p}: {ok}  u={us}")
    R0 = ratio_set(S0)
    lines.append(f"  H_ratio (pairwise exponent differences, no twist):")
    for p in ps[1:]:
        Rp = ratio_set(table[p]["exps"])
        lines.append(f"    p={p}: equal={Rp == R0}  |R|={len(Rp)} vs {len(R0)}")
        # still try a Galois twist on the ratio set (should be unnecessary)
        ok, us = galois_match(list(R0), list(Rp), 96, pin_mod=None)
        lines.append(f"           equal up to Gal: {ok}  n_u={len(us)}")
    return lines


def main():
    lines = []

    def emit(s=""):
        print(s, flush=True)
        lines.append(s)

    emit("CROSS-FIELD γ-MATCHING  (n=16, k=2, t=11; pencils "
         f"{PENCILS}; fields {FIELDS})")
    emit("PRE-REGISTERED: H_match (Gal(ℚ(ζ_96)/ℚ)); H_pin (over ℚ(ζ_16)); "
         "H_ratio (pairwise, no twist); H_harvest FAIL expected")
    emit("")

    ctxs = {}
    for p in FIELDS:
        assert mr_prime(p) and (p - 1) % 96 == 0
        ctxs[p] = setup(p)
        emit(f"  field p={p}: g={ctxs[p]['g']}  w16={ctxs[p]['w16']}  "
             f"w96={ctxs[p]['w96']}  μ_16-pin s={ctxs[p]['pin']} "
             f"(w16 = (w96^6)^s)")

    for a, b in PENCILS:
        table = {}
        for p, ctx in ctxs.items():
            gams = bad_gammas(ctx, mono(ctx, a), mono(ctx, b))
            ords = [order_in_fp(x, p) for x in gams]
            exps, missing = exponents(ctx, gams)
            table[p] = {"gams": gams, "ords": ords, "exps": exps,
                        "missing": missing}
            if missing:
                emit(f"  WARNING pencil ({a},{b}) p={p}: {missing} nonzero "
                     f"bad γ not in μ_96")
        for row in report_pencil(f"({a},{b})", table, ctxs):
            emit(row)

    # H_harvest: one greedy hybrid at p=97, then ask whether THAT set of
    # cyclotomic exponents matches the same greedy construction at p=193.
    # The registered expectation is FAIL (E4 hybrid filled F_p^*).
    emit("\n=== H_harvest: greedy hybrid at 97 vs 193 (expected FAIL) ===")
    import random
    rng = random.Random(9)

    def greedy(ctx):
        f1, f2 = mono(ctx, 9).copy(), mono(ctx, 4).copy()
        for _ in range(2):
            (f1 if rng.random() < 0.5 else f2)[rng.randrange(N)] = rng.randrange(
                ctx["p"])
        best = bad_gammas(ctx, f1, f2)
        for _ in range(80):
            which, i = rng.randrange(2), rng.randrange(N)
            tgt = f1 if which == 0 else f2
            old = tgt[i]
            tgt[i] = rng.randrange(ctx["p"])
            v = bad_gammas(ctx, f1, f2)
            if len(v) >= len(best):
                best = v
            else:
                tgt[i] = old
        return best

    h97 = greedy(ctxs[97])
    rng = random.Random(9)
    h193 = greedy(ctxs[193])
    e97, m97 = exponents(ctxs[97], h97)
    e193, m193 = exponents(ctxs[193], h193)
    ok, us = galois_match(e97, e193, 96)
    emit(f"  hybrid 97: {len(h97)} bad γ, {sum(e is not None for e in e97)} "
         f"in μ_96, missing {m97}")
    emit(f"  hybrid 193: {len(h193)} bad γ, {sum(e is not None for e in e193)} "
         f"in μ_96, missing {m193}")
    emit(f"  H_harvest Galois match: {ok}  n_u={len(us)}  "
         f"(expected False — halo is not catalogue-valued)")

    emit("\nVERDICT LINES (filled after the numbers above):")
    emit("  see the H_match / H_pin / H_ratio rows per pencil.")
    text = "\n".join(lines) + "\n"
    with open(OUT, "w") as f:
        f.write(text)
    print(f"\nwrote {OUT}", flush=True)


if __name__ == "__main__":
    main()
