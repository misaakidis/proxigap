#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
verify_e2_polarization.py -- STEP 1 of the middle-band proceed-prompt.

QUESTION. The residual MCA kernel (after B2 scalar, B2+ near-code, B8 far) is
the MODERATE-e2, subgroup-structured middle band. Does the generator's excess
agreement e2 = m2 - k POLARIZE under FRI folding -- flow to near-0 (far, B8
catches) or near-max (near-code, B2+ catches) -- so the middle band is empty in
the O(log n)-fold limit?  Or is there a MODERATE FIXED POINT (e2 stays middle),
which would be the precise residual obstruction to name?

OBJECT DEFINITION (stated explicitly -- NOT automatic from the rung identity).
The rung identity is about agr(c, r); e2 is about the generator f2. We connect
them through the error. Let the committed word be r = c + e, c in RS[mu_m, k].
FRI folding with challenge b sends a word f on mu_m to f_e + b*f_o on mu_{m/2}
(pair split over fibers {x,-x}). Since codewords fold to codewords, r folds to
r' = c' + e' with c' a codeword and e' = e_e + b*e_o the folded ERROR. The line
at each stage is {(r_i)_e + gamma*(r_i)_o}; its GENERATOR is (r_i)_o, and
  (r_i)_o = (c_i)_o + (eps_i)_o  =  codeword + (odd part of folded error),
so the generator's distance to the half-code is <= wt((eps_i)_o), hence
  e2(generator_i)  is large  <=>  wt((eps_i)_o) is SMALL (near-code, B2+),
  e2(generator_i)  is ~0     <=>  wt((eps_i)_o) ~ (1-rho)*dim (far, B8).
So the descent reduces to tracking the RELATIVE WEIGHT of the folded error and
its odd part. No decoding, no codeword needed (c folds away). Rate rho = 1/2
throughout, so capacity distance = 1-rho = 1/2 and the middle band is rel.wt
~ 1/4 (halfway between near-code 0 and far 1/2).

CAVEAT (honest). wt(eps_i) UPPER-bounds dist(r_i, code) (r_i = c_i + eps_i), so
rel.wt -> 0 CONCLUSIVELY means near-code (e2 -> max). rel.wt staying moderate is
NECESSARY but not sufficient for "stays middle": the true e2 could be larger if
r_i drifts nearer a DIFFERENT codeword. So a moderate plateau here is a
CANDIDATE fixed point to confirm later by actual decoding; a flow to 0 or to
capacity is conclusive. Also n <= 256 is small: the Theta(1/log n) capacity
boundary is nearly invisible, so read trends, not thresholds.

PRE-REGISTERED PREDICTIONS (before first run):
  P1 (sanity). Zero error stays weight 0 at every level (near-code fixed point);
     a fully generic FAR word (rel.wt ~ 1/2) stays ~1/2 under folding (FRI keeps
     far words far -- the proximity gap itself).
  P2 (generic middle seed, rel.wt ~ 1/4). Flows UP toward capacity 1/2: a
     random-support error hits ~ (1 - e^{-1/2}) ~ 0.39 fraction of fibers, so the
     folded error's relative weight rises each level. => polarizes to FAR (B8).
  P3 (antipodal-symmetric seed). e_o = 0 at the first fold, so folded error =
     e_e with rel.wt preserved; but e_e need not stay symmetric, so it should
     drift on later folds. Watch whether it holds moderate (candidate fixed
     point) or eventually polarizes.
  P4 (fiber-coset-aligned seed, support = union of mu_{m'}-cosets). Structure is
     fold-compatible (C2): rel.wt preserved or reduced. This is the prime
     CANDIDATE MIDDLE FIXED POINT -- or it collapses to near-code (0).

DISCIPLINE: predict-then-run; a moderate fixed point is a FIRST-CLASS result
(name it), not a failure.
"""

# ---------- field / domain ----------

P = 257  # 257 = 2^8 + 1, so mu_{2^v} subset F_257 for v <= 8 (n up to 256)


def inv(a):
    return pow(a % P, P - 2, P)


def primitive_root(p):
    # smallest g of multiplicative order p-1
    from math import gcd
    order = p - 1
    factors = set()
    m = order
    d = 2
    while d * d <= m:
        while m % d == 0:
            factors.add(d)
            m //= d
        d += 1
    if m > 1:
        factors.add(m)
    for g in range(2, p):
        if all(pow(g, order // f, p) != 1 for f in factors):
            return g
    raise RuntimeError("no primitive root")


G0 = primitive_root(P)  # order 256


def omega(n):
    """A generator of mu_n (n | 256)."""
    assert (P - 1) % n == 0
    return pow(G0, (P - 1) // n, P)


def mu(n):
    """Elements of mu_n as [w^0, w^1, ..., w^{n-1}] (index = exponent)."""
    w = omega(n)
    out = [1] * n
    for i in range(1, n):
        out[i] = (out[i - 1] * w) % P
    return out


# ---------- FRI fold on the ERROR (index = exponent in mu_m) ----------
# Fiber of index i (0 <= i < m/2) is {w^i, w^{i+m/2}} = {x, -x}; y = x^2 = w2^i.

def fold(e, m, beta):
    """e: length-m error (values, index=exponent). Returns (e_e, e_o, folded)."""
    half = m // 2
    dom = mu(m)                    # w^i
    inv2 = inv(2)
    e_e = [0] * half
    e_o = [0] * half
    for i in range(half):
        a = e[i]                   # value at x = w^i
        b = e[i + half]            # value at -x = w^{i+half}
        x = dom[i]
        e_e[i] = ((a + b) * inv2) % P
        e_o[i] = ((a - b) * inv2 % P) * inv(x) % P
    folded = [(e_e[i] + beta * e_o[i]) % P for i in range(half)]
    return e_e, e_o, folded


def wt(v):
    return sum(1 for x in v if x % P != 0)


# ---------- seed constructors (committed-word error at top level) ----------

def seed_zero(n):
    return [0] * n


def seed_generic(n, w, rng):
    e = [0] * n
    pos = rng.sample(range(n), w)
    for i in pos:
        e[i] = rng.randrange(1, P)
    return e


def seed_antipodal_symmetric(n, w, rng):
    # e(x) = e(-x): pick w/2 fibers, set both endpoints equal.
    e = [0] * n
    half = n // 2
    fibers = rng.sample(range(half), max(1, w // 2))
    for i in fibers:
        val = rng.randrange(1, P)
        e[i] = val
        e[i + half] = val          # symmetric => odd part zero on this fiber
    return e


def seed_fiber_coset(n, w, rng):
    # support = a union of mu_{m'}-cosets aligned with the squaring tower.
    # Take the subgroup mu_{sub} (sub | n) of size ~ w, values random.
    sub = 1
    while sub * 2 <= w and sub * 2 <= n:
        sub *= 2
    step = n // sub                # mu_sub = {w^{0}, w^{step}, ...}
    e = [0] * n
    for j in range(sub):
        e[(j * step) % n] = rng.randrange(1, P)
    return e


# ---------- descent ----------

def descend(e0, n, k_top, betas):
    """Fold e0 down the tower; report per-level rel.wt of error and of ITS ODD
    PART (the generator). Rate 1/2 assumed (k = m/2)."""
    rows = []
    e = e0[:]
    m = n
    lvl = 0
    while m >= 4:
        e_e, e_o, folded = fold(e, m, betas[lvl] if lvl < len(betas) else 1)
        # generator of the level-m line is the odd part on mu_{m/2}
        gen = e_o
        rows.append({
            "level": lvl,
            "m": m,
            "err_relwt": wt(e) / m,            # dist(committed word, code) proxy
            "gen_relwt": wt(gen) / (m // 2),   # dist(generator, half-code) proxy
        })
        e = folded
        m = m // 2
        lvl += 1
    return rows


# ---------- run ----------

def run(n, trials=12, seed=0):
    import random
    rng = random.Random(seed + n)
    w_mid = n // 4                 # rel.wt 1/4 = middle band (rate 1/2)
    w_far = n // 2                 # rel.wt 1/2 = capacity / far

    seeds = {
        "zero        ": lambda: seed_zero(n),
        "far-generic ": lambda: seed_generic(n, w_far, rng),
        "mid-generic ": lambda: seed_generic(n, w_mid, rng),
        "mid-antipod ": lambda: seed_antipodal_symmetric(n, w_mid, rng),
        "mid-fibcoset": lambda: seed_fiber_coset(n, w_mid, rng),
    }

    nlev = 0
    agg = {name: None for name in seeds}
    for name, mk in seeds.items():
        acc = None
        for _ in range(trials):
            betas = [rng.randrange(1, P) for _ in range(20)]
            rows = descend(mk(), n, n // 2, betas)
            nlev = len(rows)
            g = [r["gen_relwt"] for r in rows]
            if acc is None:
                acc = [[x] for x in g]
            else:
                for j, x in enumerate(g):
                    acc[j].append(x)
        agg[name] = [sum(c) / len(c) for c in acc]

    print(f"\n===== n = {n}  (rho = 1/2; middle band = generator rel.wt ~ 0.25;"
          f" near-code -> 0, far -> 0.5) =====")
    print("generator rel.wt (= dist of the line's odd-part generator to the"
          " half-code), averaged over %d trials:" % trials)
    header = "  seed          " + "".join(f"  L{j}(m={n//2**(j+1)})".rjust(12)
                                          for j in range(nlev))
    print(header)
    for name, series in agg.items():
        cells = "".join(f"{v:12.3f}" for v in series)
        print(f"  {name}  {cells}")
    # trend verdict per seed -- judged over NON-TRIVIAL levels only (drop the
    # bottom 2: m in {2,4} are degenerate, rel.wt there is a boundary artifact).
    print("\n  trend over non-trivial levels (m >= 8):")
    for name, series in agg.items():
        core = series[:-2] if len(series) > 2 else series
        lo, hi = min(core), max(core)
        end = core[-1]
        spread = hi - lo
        if end < 0.10:
            verdict = "-> near-code (B2+)  [polarize UP in e2]"
        elif end > 0.40:
            verdict = "-> FAR (B8)  [polarize DOWN in e2]"
        elif spread < 0.06:
            verdict = "** MODERATE PLATEAU -- FOLD-INVARIANT FIXED POINT **"
        else:
            verdict = "drifting (moderate, not yet resolved)"
        print(f"    {name}  core[{core[0]:.3f}..{core[-1]:.3f}] "
              f"spread={spread:.3f}  {verdict}")


if __name__ == "__main__":
    for n in (64, 128, 256):
        run(n)
    print("\nInterpretation key:")
    print("  gen rel.wt -> 0     : generator becomes near-code, B2+ neutralizes"
          " (polarize UP in e2).")
    print("  gen rel.wt -> ~0.5  : generator becomes far/generic, B8 anneals"
          " (polarize DOWN in e2).")
    print("  gen rel.wt stays ~0.25 across all levels: MIDDLE FIXED POINT -- the"
          " residual obstruction to name.")
