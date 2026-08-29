#!/usr/bin/env python3
"""S001 follow-up: structure of the solvable coarse objects at the 8->16 merge."""

import itertools
from collections import defaultdict

def rot(v, a, n):
    a %= n
    if a == 0:
        return v
    mask = (1 << n) - 1
    return ((v << a) | (v >> (n - a))) & mask

def e123_parity(slots, n):
    E1 = E2 = E3 = 0
    for a in slots:
        E3 ^= rot(E2, a, n)
        E2 ^= rot(E1, a, n)
        E1 ^= 1 << (a % n)
    return E1, E2, E3

def is_member(slots, n):
    return len(slots) >= 3 and e123_parity(slots, n)[2] == 0

H, N = 8, 16
c16 = [tuple(s for s in range(N) if (b >> s) & 1) for b in range(1 << N)]
c16 = [S for S in c16 if is_member(list(S), N)]
c16set = set(c16)

fibers = defaultdict(lambda: [0, 0])   # m -> [n_lifts, n_member_lifts]
members_by_m = defaultdict(list)
for bits in range(1 << N):
    S = tuple(s for s in range(N) if (bits >> s) & 1)
    m = [0] * H
    for s in S:
        m[s % H] += 1
    m = tuple(m)
    fibers[m][0] += 1
    if S in c16set:
        fibers[m][1] += 1
        members_by_m[m].append(S)

print("== the solvable coarse objects at 8 -> 16 ==")
n_inj_solvable = 0
gaussian = []
mixed = []
for m, (nl, nm) in sorted(fibers.items(), key=lambda kv: -kv[1][1]):
    if nm == 0:
        continue
    cells1 = [u for u in range(H) if m[u] == 1]
    cells2 = [u for u in range(H) if m[u] == 2]
    if max(m) <= 1:
        n_inj_solvable += 1
    full = (nm == nl)
    if not cells1:
        gaussian.append((m, cells2, nm))
    else:
        mixed.append((m, cells2, cells1, nm, full))
print(f"solvable with all mult <= 1 (injective): {n_inj_solvable}")
print(f"\nall-doubled solvable objects ({len(gaussian)}), base B = mult-2 cells:")
for m, B, nm in gaussian:
    e1, e2, e3 = e123_parity(list(B), H)
    memb8 = is_member(list(B), H)
    print(f"  B={tuple(B)} |B|={len(B)} lifts={nm}  B member(8)={memb8}")
print(f"\nmixed solvable objects ({len(mixed)}):")
for m, B, c1, nm, full in mixed:
    d = (c1[1] - c1[0]) % H if len(c1) == 2 else None
    print(f"  mult2={tuple(B)} mult1={tuple(c1)} (gap {d}) member-lifts={nm} full-cube={full}")

print("\n== masses of census(16) members split by type ==")
g_masses = defaultdict(int)
x_masses = defaultdict(int)
for m, (nl, nm) in fibers.items():
    if nm == 0:
        continue
    for S in members_by_m[m]:
        if all(v != 1 for v in m):
            g_masses[len(S)] += 1
        else:
            x_masses[len(S)] += 1
print(f"pullback/Gaussian-type members (all-doubled shadow): {dict(sorted(g_masses.items()))}")
print(f"mixed-shadow members: {dict(sorted(x_masses.items()))}")

print("\n== unsolvable coarse collisions: how close to solvable? ==")
n_coll = n_coll_inj = 0
for m, (nl, nm) in fibers.items():
    slots = [u for u in range(H) for _ in range(m[u])]
    if len(slots) >= 3 and e123_parity(slots, H)[2] == 0:
        n_coll += 1
        if max(m) <= 1 and nm == 0:
            n_coll_inj += 1
print(f"nontrivial coarse multiset collisions: {n_coll}; injective ones: "
      f"{sum(1 for m,(nl,nm) in fibers.items() if max(m)<=1 and len([u for u in range(H) if m[u]])>=3 and e123_parity([u for u in range(H) for _ in range(m[u])],H)[2]==0)} "
      f"(all unsolvable: {n_coll_inj})")
