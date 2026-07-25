#!/usr/bin/env python3
"""k0 as an automaton over the BITS of k -- explains the n-independent geometric law.

Cor N' gives v2 = k0 = min{k : #{e in E : k submask-of e} odd},  E = supp(f mod 2).
Reading the bits of k from MSB down, define the state after position j as

    T_j = { e in E : bits j..v-1 of e contain bits j..v-1 of k }.

Transitions:  bit 0 -> T unchanged;   bit 1 -> T := {e in T : bit_j(e) = 1}.
Output at the end: |T| mod 2.

So this is a width-<= 2^{|E|} branching automaton whose STATE SPACE AND TRANSITION
STRUCTURE DO NOT DEPEND ON n -- only on |E| and the bit patterns of E. That is the
mechanism behind the measured n-independence of the k0 distribution
(c1_pi_newton_identity.md 2p Step 2).

Distinct from c1_automata_lens.md, whose automaton reads ROOTS of mu_n (transfer
matrix / Pascal recurrence for fibre occupancy). This one reads BIT POSITIONS and
computes the mod-2 zeta (superset) transform -- the Reed-Muller / decreasing-
monomial structure of section 3.

Payoff: k0 in O(2^{|E|} * log n) instead of O(n).
"""
import sys, random

def k0_bruteforce(E, n):
    for k in range(n):
        if sum(1 for e in E if (k & e) == k) % 2:
            return k
    return None

def k0_automaton(E, v):
    """DFS over bit positions, 0-branch first => first accepting k is the least."""
    E = list(E)
    best = [None]
    def go(j, T, kacc):
        if best[0] is not None:
            return
        if j < 0:
            if len(T) % 2:
                best[0] = kacc
            return
        go(j - 1, T, kacc)                                   # bit j of k = 0
        if best[0] is not None:
            return
        T1 = [e for e in T if (e >> j) & 1]                  # bit j of k = 1
        go(j - 1, T1, kacc | (1 << j))
    go(v - 1, E, 0)
    return best[0]

def reachable_states(E, v):
    seen = set(); frontier = {frozenset(E)}
    for j in range(v - 1, -1, -1):
        nxt = set()
        for T in frontier:
            nxt.add(T)
            nxt.add(frozenset(e for e in T if (e >> j) & 1))
        seen |= nxt; frontier = nxt
    return len(seen)

if __name__ == "__main__":
    rng = random.Random(7)
    print("agreement with brute force, and reachable-state counts:")
    for v in (6, 8, 10):
        n = 1 << v; bad = 0; mx = 0
        for _ in range(3000):
            A = [rng.randrange(n) for _ in range(3)]; B = [rng.randrange(n) for _ in range(3)]
            f = {}
            for e in A: f[e] = f.get(e, 0) + 1
            for e in B: f[e] = f.get(e, 0) - 1
            E = sorted(e for e, c in f.items() if c % 2)
            if not E: continue
            a, b = k0_bruteforce(E, n), k0_automaton(E, v)
            if a != b: bad += 1
            mx = max(mx, reachable_states(E, v))
        print(f"  n={n:5d} (v={v:2d})  mismatches {bad}   max reachable states {mx}"
              f"   (bound 2^|E| = {2**6})")
    # timing contrast at a large n
    import time
    v = 20; n = 1 << v
    E = sorted({rng.randrange(n) for _ in range(6)})
    t0 = time.time(); a = k0_bruteforce(E, n); t1 = time.time()
    b = k0_automaton(E, v); t2 = time.time()
    print(f"\n  n=2^20: brute force {t1-t0:.3f}s -> k0={a}    automaton {t2-t1:.6f}s -> k0={b}"
          f"   agree={a==b}")
