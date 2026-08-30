#!/usr/bin/env python3
"""S006 Part 2: THE DICHOTOMY (solvable ⟹ flattenable), measured; and the twin-peel identity.

Slot-level throughout. For each multiset collision state Z (all triple counts even):
  slotSolv = Q ∈ im(A)   (some multiset member exists above Z)
  gIm      = γ ∈ im(A)
  fIm      = F = γ+Q ∈ im(A)   (some sign word makes Z mod-4 flat)
Dichotomy: slotSolv ⟹ fIm.  Stronger probes: twin ⟹ gIm?  injective ⟹ ¬fIm (safety)?

THE TWIN-PEEL IDENTITY (derived S006, exact, mod 2, per class):
  peeling a twin pair (slots i,i' at position p):
    γ(Z) = col_i + x^{2p}·dbl(rest) + halffloor(tripleCounts(rest))
  where dbl(rest) = indicator of doubled positions of Z∖{i,i'}, halffloor = ⌊count/2⌋ mod 2.
Verified here; then the localization probe: is the peeled term ∈ im(A)?
"""

import itertools, random
import numpy as np
from collections import defaultdict

def rot(v, a, n):
    a %= n
    if a == 0:
        return v
    return ((v << a) | (v >> (n - a))) & ((1 << n) - 1)

def slot_system(pos, h):
    N = len(pos)
    cols = [0] * N
    Q = 0
    c = [0] * h
    for i, j, k in itertools.combinations(range(N), 3):
        sig = pos[i] + pos[j] + pos[k]
        s = sig % h
        c[s] += 1
        if sig // h == 1:
            Q ^= 1 << s
        bit = 1 << s
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
    gamma = sum(1 << s for s in range(h) if (c[s] // 2) & 1)
    return cols, Q, gamma, c

def span_has(cols, t):
    basis = []
    for v in cols:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0

def analyze(mvec, h):
    """mvec: multiplicity vector over Z/h (values 0,1,2). Returns record dict or None."""
    pos = [u for u in range(h) for _ in range(mvec[u])]
    if len(pos) < 3:
        return None
    cols, Q, gamma, c = slot_system(pos, h)
    if any(v % 2 for v in c):
        return None
    twins = sum(1 for u in range(h) if mvec[u] == 2)
    return {
        "N": len(pos), "twins": twins,
        "solv": span_has(cols, Q),
        "gIm": span_has(cols, gamma),
        "fIm": span_has(cols, gamma ^ Q),
        "pos": pos, "cols": cols, "Q": Q, "gamma": gamma, "c": c, "mvec": mvec,
    }

def peel_check(rec, h):
    """Verify the twin-peel identity for the first twin; return (ok, peeled_in_im)."""
    mvec = rec["mvec"]
    p = next((u for u in range(h) if mvec[u] == 2), None)
    if p is None:
        return None, None
    rest = [u for u in range(h) for _ in range(mvec[u])]
    rest.remove(p); rest.remove(p)
    # col_i: column of one twin slot
    i = rec["pos"].index(p)
    col_i = rec["cols"][i]
    # dbl(rest) shifted by 2p
    mult = defaultdict(int)
    for u in rest:
        mult[u] += 1
    term2 = 0
    for u, m in mult.items():
        if m >= 2:
            term2 ^= 1 << ((2 * p + u) % h)
    # halffloor of rest's triple counts
    cr = [0] * h
    for a, b, cc in itertools.combinations(rest, 3):
        cr[(a + b + cc) % h] += 1
    term3 = sum(1 << s for s in range(h) if (cr[s] // 2) & 1)
    pred = col_i ^ term2 ^ term3
    ok = pred == rec["gamma"]
    peeled_in = span_has(rec["cols"], term2 ^ term3)
    return ok, peeled_in

def tabulate(records, label):
    tab = defaultdict(int)
    dich_viol = twin_gIm_viol = inj_f = inj_solv = 0
    peel_bad = peel_out = peel_tested = 0
    for r in records:
        key = (r["twins"] > 0, r["solv"], r["gIm"], r["fIm"])
        tab[key] += 1
        if r["solv"] and not r["fIm"]:
            dich_viol += 1
        if r["twins"] > 0 and not r["gIm"]:
            twin_gIm_viol += 1
        if r["twins"] == 0:
            if r["fIm"]:
                inj_f += 1
            if r["solv"]:
                inj_solv += 1
    print(f"[{label}] states: {len(records)}")
    print(f"  (twin?, solv, γ∈im, F∈im) table:")
    for k, v in sorted(tab.items()):
        print(f"    {k}: {v}")
    print(f"  DICHOTOMY violations (solv ∧ ¬F∈im): {dich_viol}")
    print(f"  'twin ⟹ γ∈im' violations: {twin_gIm_viol}")
    print(f"  injective states with F∈im (safety says 0): {inj_f}; solvable injective: {inj_solv}")

# ---------- 8 -> 16 exhaustive ----------
print("== 8->16: all coarse multiset collision states, exhaustive ==")
H = 8
records = []
for idx in range(3 ** H):
    mvec = [(idx // 3 ** u) % 3 for u in range(H)]
    r = analyze(mvec, H)
    if r:
        records.append(r)
tabulate(records, "8->16")
pb = po = pt = 0
for r in records:
    if r["twins"] == 0:
        continue
    ok, inim = peel_check(r, H)
    pt += 1
    if not ok:
        pb += 1
    if not inim and r["gIm"]:
        po += 1
print(f"  twin-peel identity: tested {pt}, failures {pb}; "
      f"peeled-term ∉ im while γ∈im (must be 0): {po}")

# ---------- 16 -> 32: solvable + injective + sample ----------
print("\n== 16->32: numpy sweep for collision states, then sampled analysis ==")
Hh = 16
E1 = np.zeros(1, np.uint32); E2 = np.zeros(1, np.uint32); E3 = np.zeros(1, np.uint32)
ns = np.zeros(1, np.uint8)
MASK = np.uint32((1 << Hh) - 1)
def vrot(A, a):
    if a % Hh == 0:
        return A.copy()
    return ((A << np.uint32(a)) | (A >> np.uint32(Hh - a))) & MASK
for u in range(Hh):
    outs = []
    e1, e2, e3, k = E1, E2, E3, ns
    for mult in range(3):
        outs.append((e1, e2, e3, k))
        if mult < 2:
            e3 = e3 ^ vrot(e2, u); e2 = e2 ^ vrot(e1, u)
            e1 = e1 ^ np.uint32(1 << u); k = k + np.uint8(1)
    E1 = np.concatenate([o[0] for o in outs]); E2 = np.concatenate([o[1] for o in outs])
    E3 = np.concatenate([o[2] for o in outs]); ns = np.concatenate([o[3] for o in outs])
coll = np.flatnonzero((E3 == 0) & (ns >= 3))
del E1, E2, E3, ns
print(f"collision states: {len(coll)}")

rng = random.Random(9)
sample = set(rng.sample(range(len(coll)), 9000))
records32 = []
peel_stats = [0, 0, 0]
for ci, idx in enumerate(coll):
    mvec = [(int(idx) // 3 ** u) % 3 for u in range(Hh)]
    inj = all(v <= 1 for v in mvec)
    if ci not in sample and not inj:
        continue
    r = analyze(mvec, Hh)
    if not r:
        continue
    records32.append(r)
    if r["twins"] > 0 and (ci % 7 == 0):
        ok, inim = peel_check(r, Hh)
        peel_stats[0] += 1
        if not ok:
            peel_stats[1] += 1
        if r["gIm"] and not inim:
            peel_stats[2] += 1
tabulate(records32, "16->32 sampled")
print(f"  twin-peel at 16->32: tested {peel_stats[0]}, identity failures {peel_stats[1]}, "
      f"peeled∉im-while-γ∈im: {peel_stats[2]}")
