#!/usr/bin/env python3
"""S002 Part 3: THE COMPLETE 16→32 MERGE MAP.

Vectorized sweep of all 3^16 coarse multisets on ℤ/16 (numpy DP, incremental
slot-adds on packed parity masks) → collision states (coarse E₃-parity ≡ 0,
≥ 3 slots) → per-state affine lift system at conductor 32 via the leave-one-out
column formula V_u = (1+x^h)·x^u·E₂(rest) [S002 derivation] → solvable states,
fiber dimensions, and the full census(32) reconstructed as Σ 2^dim.

Self-tests: (i) the same pipeline at 8→16 must reproduce S001 exactly
(627 collisions, 28 solvable, 40 = 24·2⁰ + 4·2²); (ii) V_u vs direct flip on a
sample; (iii) enumerated members re-checked directly; (iv) sampled non-collision
states have no member lifts (coherence).
"""

import numpy as np
import itertools, random, sys
from collections import defaultdict

# ---------- scalar helpers (Python ints as bit masks) ----------

def rot(v, a, n):
    a %= n
    if a == 0:
        return v
    return ((v << a) | (v >> (n - a))) & ((1 << n) - 1)

class State:
    """Incremental (E1,E2,E3) parity vectors over F2[x]/(x^n - 1)."""
    __slots__ = ("n", "E1", "E2", "E3")
    def __init__(self, n):
        self.n = n; self.E1 = self.E2 = self.E3 = 0
    def add(self, a):
        n = self.n
        self.E3 ^= rot(self.E2, a, n)
        self.E2 ^= rot(self.E1, a, n)
        self.E1 ^= 1 << (a % n)
    def remove(self, a):
        n = self.n
        self.E1 ^= 1 << (a % n)
        self.E2 ^= rot(self.E1, a, n)
        self.E3 ^= rot(self.E2, a, n)

def solve_affine(cols, t):
    """F2: is t in span(cols)? -> (solvable, rank, particular, kernel_basis) in d-coords."""
    m = len(cols)
    rows = []                     # (vector, dcombo) echelon by leading bit
    kernel = []
    for i, v in enumerate(cols):
        combo = 1 << i
        for bv, bc in rows:
            if v ^ bv < v:
                v ^= bv; combo ^= bc
        if v:
            rows.append((v, combo)); rows.sort(key=lambda rc: -rc[0])
        else:
            kernel.append(combo)
    combo = 0
    for bv, bc in rows:
        if t ^ bv < t:
            t ^= bv; combo ^= bc
    if t:
        return False, len(rows), None, kernel
    return True, len(rows), combo, kernel

def merge_map(H, verbose_name, census_out=None, selftest=False):
    """Complete merge map H -> 2H. Returns dict of aggregates."""
    N3 = 3 ** H
    # ---- vectorized coarse sweep ----
    E1 = np.zeros(1, np.uint32); E2 = np.zeros(1, np.uint32); E3 = np.zeros(1, np.uint32)
    ns = np.zeros(1, np.uint8)
    MASK = np.uint32((1 << H) - 1)
    def vrot(A, a):
        if a % H == 0:
            return A.copy()
        return ((A << np.uint32(a)) | (A >> np.uint32(H - a))) & MASK
    for u in range(H):
        outs = []
        e1, e2, e3, k = E1, E2, E3, ns
        for mult in range(3):
            outs.append((e1, e2, e3, k))
            if mult < 2:
                e3 = e3 ^ vrot(e2, u)
                e2 = e2 ^ vrot(e1, u)
                e1 = e1 ^ np.uint32(1 << u)
                k = k + np.uint8(1)
        E1 = np.concatenate([o[0] for o in outs])
        E2 = np.concatenate([o[1] for o in outs])
        E3 = np.concatenate([o[2] for o in outs])
        ns = np.concatenate([o[3] for o in outs])
    coll = np.flatnonzero((E3 == 0) & (ns >= 3))
    n_noncoll_sample = np.flatnonzero((E3 != 0) & (ns >= 3))[:2000]
    del E1, E2, E3, ns
    print(f"[{verbose_name}] coarse multisets: {N3}; collision states: {len(coll)}")

    # ---- per-state lift system at conductor 2H ----
    n2 = 2 * H
    n_solv = 0
    total_members = 0
    dim_hist = defaultdict(int)
    shape_hist = defaultdict(int)      # (n_doubled, n_free) of solvable states
    proper_cosets = 0                  # solvable with dim < n_free
    inj_coll = inj_solv = 0
    members = []
    rng = random.Random(7)
    check_states = set(rng.sample(range(len(coll)), min(200, len(coll))))
    for ci, idx in enumerate(coll):
        idx = int(idx)
        mvec = [(idx // 3 ** u) % 3 for u in range(H)]
        cells1 = [u for u in range(H) if mvec[u] == 1]
        cells2 = [u for u in range(H) if mvec[u] == 2]
        injective = not cells2
        if injective:
            inj_coll += 1
        st = State(n2)
        for u in cells1:
            st.add(u)
        for u in cells2:
            st.add(u); st.add(u + H)
        cols = []
        for u in cells1:
            st.remove(u)
            t = rot(st.E2, u, n2)
            cols.append(t ^ rot(t, H, n2))
            st.add(u)
        target = st.E3
        solvable, rank, part, kernel = solve_affine(cols, target)
        if ci in check_states and cells1:
            # self-test: V_u vs direct flip for one random u
            iu = rng.randrange(len(cells1))
            u = cells1[iu]
            st.remove(u); st.add(u + H)
            direct = st.E3 ^ target
            st.remove(u + H); st.add(u)
            assert direct == cols[iu], f"V_u formula mismatch at state {idx}"
        if not solvable:
            continue
        n_solv += 1
        dim = len(cells1) - rank
        dim_hist[dim] += 1
        shape_hist[(len(cells2), len(cells1))] += 1
        if dim < len(cells1):
            proper_cosets += 1
        if injective:
            inj_solv += 1
        total_members += 1 << dim
        # enumerate the members
        for kbits in range(1 << len(kernel)):
            d = part
            for j in range(len(kernel)):
                if (kbits >> j) & 1:
                    d ^= kernel[j]
            fine = sorted([u + H * ((d >> i) & 1) for i, u in enumerate(cells1)]
                          + [u for u in cells2] + [u + H for u in cells2])
            members.append(tuple(fine))
            if ci in check_states:
                st2 = State(n2)
                for p in fine:
                    st2.add(p)
                assert st2.E3 == 0, f"member self-check failed at state {idx}"
    print(f"[{verbose_name}] solvable states: {n_solv}; members = sum 2^dim: {total_members}")
    print(f"[{verbose_name}] fiber dim histogram: {dict(sorted(dim_hist.items()))}")
    print(f"[{verbose_name}] proper cosets (dim < #free cells): {proper_cosets}")
    print(f"[{verbose_name}] solvable shapes (#doubled, #free): {dict(sorted(shape_hist.items()))}")
    print(f"[{verbose_name}] injective collision states: {inj_coll}, solvable among them: {inj_solv}")

    # coherence spot check: non-collision states must have no member lifts
    bad = 0
    for idx in n_noncoll_sample[:60]:
        idx = int(idx)
        mvec = [(idx // 3 ** u) % 3 for u in range(H)]
        cells1 = [u for u in range(H) if mvec[u] == 1]
        cells2 = [u for u in range(H) if mvec[u] == 2]
        if len(cells1) > 12:
            continue
        base = [u for u in cells2] + [u + H for u in cells2]
        for d in range(1 << len(cells1)):
            fine = base + [u + H * ((d >> i) & 1) for i, u in enumerate(cells1)]
            st2 = State(n2)
            for p in fine:
                st2.add(p)
            if st2.E3 == 0 and len(fine) >= 3:
                bad += 1
                break
    print(f"[{verbose_name}] coherence spot check (sampled non-collision states with a member lift): {bad}")

    if census_out:
        members = sorted(set(members))
        with open(census_out, "w") as f:
            for S in members:
                f.write(",".join(map(str, S)) + "\n")
        print(f"[{verbose_name}] wrote {len(members)} distinct members to {census_out}")
    return total_members

print("== self-test: the 8->16 merge (must reproduce S001) ==")
t = merge_map(8, "8->16")
assert t == 40, t

print("\n== the complete 16->32 merge ==")
merge_map(16, "16->32", census_out="experiments/s002_census32_members.txt")
print("\nsweep done.")
