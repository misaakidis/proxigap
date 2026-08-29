#!/usr/bin/env python3
"""S001: the decode tree at one merge — fiber law, censuses, backlog items 1 & 7.

Everything in the ELEMENTARY FORM (SAFETY.md §1½ / R693): a phase member at conductor n
is a support S ⊆ ℤ/n (|S| ≥ 3) all of whose triple-sum counts (sums taken mod n) are even.
No rings beyond F₂[x]/(x^n−1) as parity masks; no Newton, no Gaussian strata, no masses.

Sections:
  A. censuses at n = 8, 16 (expect the banked 4 → 40)
  B. full 8→16 merge sweep: every fine support grouped by its coarse multiset;
     per coarse object: coherence, fiber-is-affine, fiber dim vs dim ker Ψ mod w^j
  C. backlog item 1 (R675 g=8 prediction): S' = {1,2,3,5,6,7}: middle band 17/20,
     ε(C) = 1, and NO injective (multiplicity-free) lift to a conductor-16 member
  D. 16→32 targeted: fibers over the 40 set-type coarse members (Gray-code walk);
     Frobenius transport check (2S member); doubled coarse objects (mult-2) single lifts
"""

import itertools
from collections import defaultdict

# ---------- parity state over F2[x]/(x^n - 1) ----------

def rot(v, a, n):
    a %= n
    if a == 0:
        return v
    mask = (1 << n) - 1
    return ((v << a) | (v >> (n - a))) & mask

def e123_parity(slots, n):
    """Parity vectors (n-bit masks) of e1, e2, e3 of a slot list (multiset) over Z/n."""
    E1 = E2 = E3 = 0
    for a in slots:
        E3 ^= rot(E2, a, n)
        E2 ^= rot(E1, a, n)
        E1 ^= 1 << (a % n)
    return E1, E2, E3

def is_member(slots, n):
    """Phase member: >= 3 slots and every triple-sum count even (E3 parity vector = 0)."""
    if len(slots) < 3:
        return False
    return e123_parity(slots, n)[2] == 0

# ---------- w-adic coordinates in F2[x]/(x^n - 1), w = 1 + x ----------

def w_coords(mask, n):
    """a_k = sum_{s superset of k in bits} f_s  (x^s = (1+w)^s, Lucas).  n a 2-power."""
    a = [0] * n
    for k in range(n):
        acc = 0
        for s in range(n):
            if (mask >> s) & 1 and (s & k) == k:
                acc ^= 1
        a[k] = acc
    return a

def w_depth(mask, n):
    if mask == 0:
        return n
    a = w_coords(mask, n)
    return next(k for k in range(n) if a[k])

# ---------- cyclic carryless multiplication ----------

def cmul(u, v, n):
    r = 0
    for s in range(n):
        if (u >> s) & 1:
            r ^= rot(v, s, n)
    return r

def sigma(mask, j, n):
    """position map s -> j*s (mod n) on the parity vector."""
    r = 0
    for s in range(n):
        if (mask >> s) & 1:
            r ^= 1 << ((j * s) % n)
    return r

def psi(d, e1, e2, n):
    """Psi(d) = sigma3(d) + e1 * d^2 + e2 * d   (SAFETY.md §3, j = 3; F2-linear in d)."""
    d2 = sigma(d, 2, n)          # Frobenius: squaring is the position doubling map
    return sigma(d, 3, n) ^ cmul(e1, d2, n) ^ cmul(e2, d, n)

# ---------- F2 linear algebra on bit-vectors ----------

def f2_rank(rows):
    rows = [r for r in rows if r]
    rank = 0
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
            basis.sort(reverse=True)
            rank += 1
    return rank

def affine_check(vecs):
    """vecs: set of ints (F2 vectors). Affine subspace iff closed under x^y^z.
    Returns (is_affine, dim) with dim = log2 |vecs| when affine."""
    vs = sorted(vecs)
    if not vs:
        return True, None
    v0 = vs[0]
    lin = {v ^ v0 for v in vs}
    # linear subspace check: closed under xor
    for x in lin:
        for y in lin:
            if (x ^ y) not in lin:
                return False, None
    m = len(lin)
    return (m & (m - 1)) == 0, m.bit_length() - 1


# ================= A. censuses =================

def census(n):
    out = []
    for bits in range(1 << n):
        S = [s for s in range(n) if (bits >> s) & 1]
        if is_member(S, n):
            out.append(tuple(S))
    return out

print("== A. censuses (elementary form: all triple-sum counts even, |S| >= 3) ==")
c8 = census(8)
print(f"census(8):  {len(c8)} members: {c8}")
c16 = census(16)
sizes16 = defaultdict(int)
for S in c16:
    sizes16[len(S)] += 1
print(f"census(16): {len(c16)} members; by mass: {dict(sorted(sizes16.items()))}")
mass_mod4 = {len(S) % 4 for S in c8} | {len(S) % 4 for S in c16}
print(f"masses mod 4 across both censuses: {sorted(mass_mod4)}  (banked sieve: {{2}})")

# ================= B. full 8 -> 16 merge sweep =================

print("\n== B. 8 -> 16 sweep: fibers over coarse multisets ==")
H, N = 8, 16
c16set = set(c16)
fibers = defaultdict(list)   # coarse multiset m (tuple of 8 mults) -> list of (dvec, member?)
for bits in range(1 << N):
    S = [s for s in range(N) if (bits >> s) & 1]
    m = [0] * H
    for s in S:
        m[s % H] += 1
    cells1 = [u for u in range(H) if m[u] == 1]
    dvec = 0
    for i, u in enumerate(cells1):
        if (bits >> (u + H)) & 1:
            dvec |= 1 << i
    fibers[tuple(m)].append((dvec, tuple(S) in c16set))

n_solvable = 0
n_coarse_collision_nontrivial = 0
total_members = 0
violations = []
fiber_dims = defaultdict(int)
precision_match = defaultdict(int)
unsolvable_collisions = 0

for m, lifts in fibers.items():
    slots = [u for u in range(H) for _ in range(m[u])]
    memb = [d for d, ok in lifts if ok]
    coarse_coll = len(slots) >= 3 and e123_parity(slots, H)[2] == 0
    if coarse_coll:
        n_coarse_collision_nontrivial += 1
    if memb:
        n_solvable += 1
        total_members += len(memb)
        # coherence: any member lift forces the coarse multiset to be a collision
        if not coarse_coll:
            violations.append(("coherence", m))
        ok_aff, dim = affine_check(memb)
        if not ok_aff:
            violations.append(("affine", m))
        else:
            fiber_dims[dim] += 1
            # compare with ker Psi on the mult-1 coordinate space at precisions w^j
            e1, e2, _ = e123_parity(slots, H)
            cells1 = [u for u in range(H) if m[u] == 1]
            cols = [psi(1 << u, e1, e2, H) for u in cells1]
            wc = [w_coords(cmask, H) for cmask in cols]
            match_js = []
            for j in range(H + 1):
                rows = []
                for k in range(j):
                    row = 0
                    for i in range(len(cells1)):
                        if wc[i][k]:
                            row |= 1 << i
                    rows.append(row)
                kdim = len(cells1) - f2_rank(rows)
                if kdim == dim:
                    match_js.append(j)
            precision_match[tuple(match_js)] += 1
    elif coarse_coll:
        unsolvable_collisions += 1

print(f"total member lifts found (should be |census(16)| = {len(c16)}): {total_members}")
print(f"coarse objects with >= 1 member lift (solvable): {n_solvable}")
print(f"nontrivial coarse multiset collisions: {n_coarse_collision_nontrivial} "
      f"(unsolvable among them: {unsolvable_collisions})")
print(f"fiber-law violations (coherence / affine): {violations if violations else 'NONE'}")
print(f"fiber dimension histogram (solvable objects): {dict(sorted(fiber_dims.items()))}")
print("precision sets j where dim ker(Psi mod w^j) equals the measured fiber dim,")
print("  histogram over solvable objects:")
for js, cnt in sorted(precision_match.items(), key=lambda kv: -kv[1]):
    print(f"    match at j in {list(js)}: {cnt} objects")

# ================= C. backlog item 1: R675's g = 8 prediction =================

print("\n== C. backlog 1: R675 prediction at S' = {1,2,3,5,6,7} ==")
Sp = (1, 2, 3, 5, 6, 7)
tri = list(itertools.combinations(Sp, 3))
bands = defaultdict(int)
for t in tri:
    bands[sum(t) // H] += 1
print(f"S' coarse collision at n=8: {is_member(list(Sp), 8)}")
print(f"wrap bands q=0/1/2 of the {len(tri)} integer triple sums: "
      f"{bands[0]}/{bands[1]}/{bands[2]}  (R675: middle band 17)")
print(f"epsilon(C) = middle-band count mod 2 = {bands[1] % 2}  (R675: 1 => no injective lift)")
m_inj = tuple(1 if u in Sp else 0 for u in range(H))
inj_members = [d for d, ok in fibers[m_inj] if ok]
print(f"member lifts over the INJECTIVE coarse object 1_S': {len(inj_members)}  (predicted 0)")

# ================= D. 16 -> 32 targeted fibers =================

print("\n== D. 16 -> 32: fibers over the 40 set-type coarse members (Gray walk) ==")

def fiber_over_set(S, h):
    """All member lifts of the injective coarse object 1_S from conductor h to 2h."""
    n2 = 2 * h
    pts = list(S)
    k = len(pts)
    E1 = E2 = E3 = 0
    cur = list(pts)  # current lift, d = 0
    for a in cur:
        E3 ^= rot(E2, a, n2)
        E2 ^= rot(E1, a, n2)
        E1 ^= 1 << a
    members = []
    d = 0
    if E3 == 0:
        members.append(0)
    for g in range(1, 1 << k):
        i = (g ^ (g >> 1)) ^ ((g - 1) ^ ((g - 1) >> 1))
        i = i.bit_length() - 1          # flipped coordinate
        old = cur[i]
        new = old ^ h                   # u <-> u + h  (as integers < 2h)
        # remove old (inverse update order), then add new
        E1 ^= 1 << old
        E2 ^= rot(E1, old, n2)
        E3 ^= rot(E2, old, n2)
        E3 ^= rot(E2, new, n2)
        E2 ^= rot(E1, new, n2)
        E1 ^= 1 << new
        cur[i] = new
        d ^= 1 << i
        if E3 == 0:
            members.append(d)
    return members

dims32 = defaultdict(int)
bad32 = []
tot32 = 0
for S in c16:
    memb = fiber_over_set(S, 16)
    tot32 += len(memb)
    ok_aff, dim = affine_check(memb)
    if memb and not ok_aff:
        bad32.append(S)
    if memb:
        dims32[dim] += 1
    else:
        dims32["empty"] += 1
print(f"member lifts at conductor 32 over the 40 members: total {tot32}")
print(f"fiber dim histogram: {dict(sorted(dims32.items(), key=str))}")
print(f"affine violations: {bad32 if bad32 else 'NONE'}")

print("\nFrobenius transport check: 2S in census(16) for each S in census(8):")
for S in c8:
    dS = tuple(sorted((2 * s) % 16 for s in S))
    print(f"  2*{S} = {dS}: member(16) = {dS in c16set}")

print("\ndoubled coarse objects (mult 2 on a census(16) member; single forced lift S u (S+16)):")
doubled_hits = 0
for S in c16:
    lift = sorted(list(S) + [s + 16 for s in S])
    if is_member(lift, 32):
        doubled_hits += 1
print(f"  members among the 40 forced lifts: {doubled_hits}")

print("\nS001 done.")
