#!/usr/bin/env python3
"""S001: the pullback-lift criterion.

Claim [P]: for B ⊆ ℤ/h, the pullback S = B ∪ (B+h) ⊆ ℤ/2h is a phase member at
conductor 2h  ⟺  σ₃(f) = f³ in F₂[x]/(x^h−1), f = Σ_{b∈B} x^b, |B| ≥ 3 odd... — the
derivation says the parity condition is exactly Σ_{b≠c∈B}(x^{2b+c}) ≡ 0, i.e.
f²·f + σ₃(f) ≡ 0 (triples with three distinct cells contribute evenly; only
pair-in-a-cell + third-point triples survive mod 2, at 2b+c and 2b+c+h).
Verified here exhaustively at h = 4, 8, 16 (i.e. merges 4→8, 8→16, 16→32),
with no parity restriction on |B| imposed a priori.
"""

def rot(v, a, n):
    a %= n
    if a == 0:
        return v
    return ((v << a) | (v >> (n - a))) & ((1 << n) - 1)

def e3_parity(slots, n):
    E1 = E2 = E3 = 0
    for a in slots:
        E3 ^= rot(E2, a, n)
        E2 ^= rot(E1, a, n)
        E1 ^= 1 << (a % n)
    return E3

def cmul(u, v, n):
    r = 0
    for s in range(n):
        if (u >> s) & 1:
            r ^= rot(v, s, n)
    return r

def sigma(mask, j, n):
    r = 0
    for s in range(n):
        if (mask >> s) & 1:
            r ^= 1 << ((j * s) % n)
    return r

for h in (4, 8, 16):
    n2 = 2 * h
    mism = 0
    n_crit = n_memb = 0
    sizes = {}
    for bits in range(1 << h):
        B = [b for b in range(h) if (bits >> b) & 1]
        if len(B) < 2:
            continue
        f = bits
        crit = (cmul(cmul(f, f, h), f, h) ^ sigma(f, 3, h)) == 0
        S = B + [b + h for b in B]
        memb = len(S) >= 3 and e3_parity(S, n2) == 0
        if crit:
            n_crit += 1
            sizes[len(B)] = sizes.get(len(B), 0) + 1
        if memb:
            n_memb += 1
        if crit != memb:
            mism += 1
    print(f"h={h:2d}: criterion solutions {n_crit} (by |B|: {dict(sorted(sizes.items()))}), "
          f"pullback members {n_memb}, mismatches {mism}")
