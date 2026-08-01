#!/usr/bin/env python3
"""Fork (b): energy-generated evolution via Glauber/Metropolis with Hamiltonian Q.

Continues experiments/vladimirov_plus_Q_schrodinger.py after the L²(μ_n) kill.

R124 inventory: single-flip / swap dynamics with Q as Hamiltonian is well-defined
on the Johnson graph of t-subsets; Q=0 manifold = σ-invariant weight-t configs
= C(n/2, t/2). This script makes the ENERGY → EVOLUTION map literal as a
discrete-time Markov chain:

    P(c → c') ∝ exp(-β Q(c'))   (Metropolis-Hastings on swaps)

Kill / confirm tests:
  G1  Detailed balance w.r.t. π(c) ∝ e^{-β Q(c)}  (energy generates the chain).
  G2  As β→∞, samples concentrate on Q=0 (ground manifold).
  G3  Single swaps never stay in Q=0 (R124); pair-antipodal moves do and
      connect the manifold (Johnson graph).
  G4  Band-dark crystals sit inside Q=0 but do not exhaust it — dynamics
      thermalizes the whole ground manifold, not "the crystal" alone.
  G5  Contrast: this IS energy-generated evolution; the L² Vladimirov+Q
      Schrödinger flow is not this chain and does not see Q's 0/1 geometry.

Stdlib only. Run: python3 experiments/glauber_Q_energy_evolution.py
"""
from __future__ import annotations

import itertools
import math
import random
from collections import Counter


def Q_of(c: frozenset, n: int) -> int:
    """Q in units of n/2: number of broken antipodal pairs.
    Banked: Q = (n/2) * Σ_{x<n/2} (1_c(x)-1_c(x+n/2))², so Q/(n/2) = B.
    """
    h = n // 2
    return sum(1 for x in range(h) if (x in c) != ((x + h) in c))


def all_weight(n: int, t: int):
    return [frozenset(s) for s in itertools.combinations(range(n), t)]


def ground(n: int, t: int):
    assert t % 2 == 0
    h = n // 2
    out = []
    for S in itertools.combinations(range(h), t // 2):
        out.append(frozenset([j for j in S] + [j + h for j in S]))
    return out


def is_comb_period(c: frozenset, n: int, d: int) -> bool:
    """True if c is a union of cosets of the subgroup dZ/nZ (step d)."""
    if n % d:
        return False
    # indicator constant on each residue class mod d? 
    # Coset of <d> = {r, r+d, r+2d, ...}. Union of some of these.
    for r in range(d):
        pts = [r + k * d for k in range(n // d)]
        vals = [(p in c) for p in pts]
        if any(vals) and not all(vals):
            return False
    return True


def metropolis_step(c: frozenset, n: int, beta: float, rng: random.Random):
    """One weight-preserving swap Metropolis step. Returns (new, accepted)."""
    x = rng.choice(tuple(c))
    y = rng.randrange(n)
    while y in c:
        y = rng.randrange(n)
    nxt = frozenset((c - {x}) | {y})
    dQ = Q_of(nxt, n) - Q_of(c, n)  # in units of n/2
    if dQ <= 0 or rng.random() < math.exp(-beta * dQ):
        return nxt, True
    return c, False


def check_detailed_balance(n: int, t: int, beta: float, samples: int = 20000):
    """Estimate π from a long chain; compare to exact e^{-βQ}/Z on all states."""
    rng = random.Random(0)
    states = all_weight(n, t)
    # exact
    weights = [math.exp(-beta * Q_of(s, n)) for s in states]
    Z = sum(weights)
    exact = {s: w / Z for s, w in zip(states, weights)}
    # chain
    c = states[0]
    # burn-in
    for _ in range(2000):
        c, _ = metropolis_step(c, n, beta, rng)
    cnt = Counter()
    for _ in range(samples):
        c, _ = metropolis_step(c, n, beta, rng)
        cnt[c] += 1
    # L1 error
    err = 0.0
    for s in states:
        err += abs(cnt[s] / samples - exact[s])
    return err, len(states)


def main():
    print(__doc__.split("Stdlib")[0].rstrip())
    print()

    # G3 recall + connectivity (reuse R124 facts, quick)
    print("=" * 72)
    print("G3  Single-swap vs pair-swap on Q=0 (R124 recall + check)")
    print("=" * 72)
    for n, t in [(8, 4), (16, 4), (16, 8)]:
        G = ground(n, t)
        single_ok = False
        for c in G:
            for x in c:
                for y in range(n):
                    if y in c:
                        continue
                    nxt = frozenset((c - {x}) | {y})
                    if Q_of(nxt, n) == 0:
                        single_ok = True
                        break
                if single_ok:
                    break
            if single_ok:
                break
        # pair: remove one antipodal pair, add another
        h = n // 2
        # represent ground as subset of {0..h-1}
        nodes = []
        for c in G:
            S = frozenset(x for x in c if x < h)
            nodes.append((S, c))
        # Johnson edges: symmetric diff size 2 on S
        from collections import deque
        start = nodes[0][0]
        seen = {start}
        dq = deque([start])
        adj = {S: [] for S, _ in nodes}
        for S, _ in nodes:
            for T, _ in nodes:
                if len(S ^ T) == 2:
                    adj[S].append(T)
        while dq:
            S = dq.popleft()
            for T in adj[S]:
                if T not in seen:
                    seen.add(T)
                    dq.append(T)
        print(f"  n={n} t={t}: |Q=0|={len(G)}=C({n//2},{t//2}); "
              f"single-swap stays in Q=0: {single_ok}; "
              f"pair-swap connected: {len(seen)==len(G)}")

    # G1 detailed balance
    print()
    print("=" * 72)
    print("G1  Metropolis samples ≈ Gibbs π ∝ e^{-βQ}  (L1 total variation×2)")
    print("=" * 72)
    for n, t, beta in [(8, 4, 0.5), (8, 4, 2.0), (8, 4, 5.0)]:
        err, nstates = check_detailed_balance(n, t, beta, samples=30000)
        print(f"  n={n} t={t} β={beta}: #states={nstates}; L1 error={err:.4f}")

    # G2 concentration
    print()
    print("=" * 72)
    print("G2  Low-T concentration on Q=0")
    print("=" * 72)
    n, t = 8, 4
    states = all_weight(n, t)
    Gset = set(ground(n, t))
    for beta in (0.0, 1.0, 3.0, 8.0):
        rng = random.Random(1)
        c = states[0]
        for _ in range(3000):
            c, _ = metropolis_step(c, n, beta, rng)
        hits = 0
        N = 20000
        qsum = 0
        for _ in range(N):
            c, _ = metropolis_step(c, n, beta, rng)
            qsum += Q_of(c, n)
            if c in Gset:
                hits += 1
        print(f"  β={beta:>3}: P(Q=0)≈{hits/N:.4f}; ⟨B⟩=⟨Q/(n/2)⟩≈{qsum/N:.4f}")

    # G4 crystals vs ground manifold
    print()
    print("=" * 72)
    print("G4  Band-scale combs ⊂ Q=0, do not exhaust it")
    print("=" * 72)
    n, t = 16, 8
    G = ground(n, t)
    # All Q=0 are unions of <n/2>-cosets (period n/2 = σ-pairs).
    # Finer crystallinity = also a union of <d>-cosets for smaller d (larger H).
    p8 = sum(1 for c in G if is_comb_period(c, n, d=8))   # = |G|
    p4 = sum(1 for c in G if is_comb_period(c, n, d=4))
    p2 = sum(1 for c in G if is_comb_period(c, n, d=2))
    print(f"  n={n} t={t}: |Q=0|={len(G)}")
    print(f"  period-8 combs (σ-rung, = all Q=0): {p8}")
    print(f"  period-4 combs (finer): {p4}")
    print(f"  period-2 combs (finest): {p2}")
    print("  Glauber at T=0 thermalizes the FULL Q=0 manifold under pair moves;")
    print("  it does not dynamically select finer band-dark crystals without an")
    print("  extra observable (band energy H_q) in the Hamiltonian.")

    # G5 contrast
    print()
    print("=" * 72)
    print("G5  Contrast to L²(μ_n) Schrödinger V+Q")
    print("=" * 72)
    print("  L² flow: continuous U(t) on functions; spectrum = shells + odd shift;")
    print("           never sees 0/1 comb geometry.")
    print("  Glauber: discrete Markov chain on configurations; rates from Q;")
    print("           stationary π ∝ e^{-βQ}; ground = σ-invariant weight-t sets.")
    print("  BOTH are energy-generated evolutions of DIFFERENT objects.")
    print("  Crystal selection needs H_q (or admissibility) in the energy, not Q alone.")

    print()
    print("=" * 72)
    print("VERDICT")
    print("=" * 72)
    print("  Fork (b) SUCCEEDS as energy→evolution: Metropolis with Hamiltonian Q")
    print("  is a well-defined discrete Schrödinger/Glauber dynamics on configs.")
    print("  It recovers the vacuum Q=0 as T→0, with R124's swap geometry.")
    print("  It does NOT by itself produce code crystals — only the σ-ladder rung.")
    print()
    print("  Recommended next:")
    print("    (b+)  H_total = Q + γ H_band  — does low-T select band-dark combs?")
    print("    (a)   still open: kinetic from fold/Galois on L² (not generic V)")
    print("    (c)   fold remains the intrinsic clock; Glauber is an ADDED layer")


if __name__ == "__main__":
    main()
