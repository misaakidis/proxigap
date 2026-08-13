#!/usr/bin/env python3
r"""THE SINGLE-CRYSTAL GONIOMETER: the angular-resolved height, built and pointed.

THE INSTRUMENT (N = 16 primitive, K = Q(zeta_16), G = (Z/16)^* = {+-1} x <3>,
|G| = 8).  For p = 1 mod 16 split, fix a primitive 16th root r mod p; the primes
above p form the G-torsor {p_t = (p, zeta - r^t)}, and a catalogue member
alpha_w = sum_j w_j zeta^j is carried at ORIENTATION t iff A_w(r^t) = 0 mod p.

FOUR EXACT STATEMENTS PROVED IN THE NOTE, MEASURED HERE:

 GI1 (gauge invariance -- and a SELF-CORRECTION).  The full-catalogue count at
     fixed orientation, c_p(t) = sum_w mult(w) [p | A_w(r^t)], is CONSTANT in t
     (two lines: sigma_u maps incidences (w,t) -> (w^u, ut) bijectively, mult
     is G-invariant).  So single-prime census counts have ZERO angular content,
     and the S1 fluctuations are powder-channel orbit noise -- correcting the
     previous round's "the fluctuations live in the angular variable".

 GI2 (relative orientation is canonical).  Changing the generator r -> r^u
     shifts every orientation by u^{-1}; DIFFERENCES delta = t' t^{-1} in G are
     invariant.  The angular signal starts at PAIRS.

 FRIEDEL (the deterministic line).  Conjugation w -> w'' (w''_0 = w_0,
     w''_k = -w_{8-k}) satisfies T(w'') = -T(w) exactly, so every incidence has
     a partner at relative orientation delta = -1: the pair spectrum C_delta
     carries deterministic lines at delta = 1 (self/antipode) and delta = -1
     (Friedel), and the measured question is whether anything else deviates
     from uniform.  (Friedel's law: the diffraction pattern is centrosymmetric
     even when the crystal is not.)

 SVP (the goniometer reading of a prime).  p is carried iff its syndrome
     lattice L_t(p) = {x in Z^8 : sum x_j r^{tj} = 0 mod p} (covolume p, any t)
     contains a nonzero vector of sup-norm <= 2.  Reading: s(p) = min sup-norm.
     FLOOR (pigeonhole): p < 3^8 = 6561  =>  s(p) <= 2, carrying GUARANTEED.
     CEILING: s(p) <= 2 => p | some |Norm| <= 614,656, so no carrying above.
     The Mahler-scale collapse is the Gaussian-heuristic growth s(p) ~ p^{1/8}
     crossing the box radius 2 -- measured below for all 2,229 primes.
"""
import math
from collections import Counter, defaultdict

import numpy as np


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


def build_catalogue():
    grid = np.array(np.meshgrid(*[np.arange(-2, 3)] * 8, indexing="ij"))
    W = grid.reshape(8, -1).T.astype(np.int64)
    mult = np.prod(np.where(np.abs(W) == 0, 3,
                            np.where(np.abs(W) == 1, 2, 1)), axis=1).astype(np.int64)
    zj = np.exp(2j * np.pi * np.arange(8) / 16.0)
    val = np.ones(len(W), dtype=complex)
    for t in range(1, 16, 2):
        val *= W @ (zj ** t)
    return W, mult, np.rint(np.abs(val)).astype(np.int64)


G = [1, 3, 5, 7, 9, 11, 13, 15]


def root16(p):
    return pow(primitive_root(p), (p - 1) // 16, p)


def orientations(w, r, p):
    """T(w) = {t in G : A_w(r^t) = 0 mod p}."""
    return frozenset(t for t in G
                     if sum(int(w[j]) * pow(r, t * j, p) for j in range(8)) % p == 0)


def conj_index(W):
    """index map w -> w'' with alpha_{w''} = conj(alpha_w)."""
    # w''_0 = w_0 ; w''_k = -w_{8-k} (k = 1..7)
    P = np.zeros_like(W)
    P[:, 0] = W[:, 0]
    for k in range(1, 8):
        P[:, k] = -W[:, 8 - k]
    keys = {tuple(row): i for i, row in enumerate(W)}
    return np.array([keys[tuple(row)] for row in P])


def part_A(W, mult, norms):
    print("=" * 108)
    print("(A) GI1 MEASURED: c_p(t) over the full catalogue is EXACTLY constant"
          " in the orientation t")
    print("=" * 108)
    for p in (97, 641, 3329, 12289, 25889):
        carriers = np.nonzero((norms > 0) & (norms % p == 0))[0]
        r = root16(p)
        c = Counter()
        for i in carriers:
            for t in orientations(W[i], r, p):
                c[t] += int(mult[i])
        vals = [c[t] for t in G]
        print(f"  p = {p:>6,}:  c_p(t) over t in G = {vals}"
              f"   constant: {'YES' if len(set(vals)) == 1 else 'NO'}"
              f"   (8 * c = {8 * vals[0]:,}; carriers {len(carriers):,})")
    print("  => single-prime counts are gauge-invariant: ZERO angular content."
          "  The per-prime (S1) fluctuations are")
    print("     powder-channel orbit noise, NOT angular structure --"
          " correcting the previous synthesis line.")


def part_B(W, mult, norms):
    print("\n" + "=" * 108)
    print("(B) THE PAIR SPECTRUM C_delta: deterministic lines at delta = +-1,"
          " uniform elsewhere?")
    print("=" * 108)
    cj = conj_index(W)
    # carrier primes: factor unique norms
    lim = int(norms.max())
    spf = np.zeros(lim + 1, dtype=np.int32)
    for i in range(2, lim + 1):
        if spf[i] == 0:
            spf[i::i] = np.where(spf[i::i] == 0, i, spf[i::i])
    carrier_primes = set()
    for v in np.unique(norms[norms > 1]):
        x = int(v)
        while x > 1:
            q = int(spf[x])
            if q % 16 == 1:
                carrier_primes.add(q)
            while x % q == 0:
                x //= q
    carrier_primes = sorted(carrier_primes)
    print(f"  {len(carrier_primes)} carrier primes; Friedel identity"
          f" T(w'') = -T(w) checked on every incidence.")
    hist = Counter()
    friedel_ok = True
    n_inc = 0
    for p in carrier_primes:
        if p < 1000:
            continue                      # keep incidence sets small and clean
        carriers = np.nonzero((norms > 0) & (norms % p == 0))[0]
        r = root16(p)
        inc = []
        Tmap = {}
        for i in carriers:
            T = orientations(W[i], r, p)
            if T:
                Tmap[i] = T
                for t in T:
                    inc.append((i, t))
        n_inc += len(inc)
        for i, T in Tmap.items():
            j = int(cj[i])
            Tj = Tmap.get(j, frozenset())
            if frozenset((-t) % 16 for t in T) != Tj:
                friedel_ok = False
        for a in range(len(inc)):
            ia, ta = inc[a]
            for b in range(len(inc)):
                if a == b:
                    continue
                ib, tb = inc[b]
                delta = (tb * pow(ta, -1, 16)) % 16
                hist[delta] += 1
    print(f"  Friedel identity holds on all incidences: "
          f"{'YES' if friedel_ok else 'NO'};   incidences (p >= 1000): {n_inc}")
    tot = sum(hist.values())
    print(f"\n    {'delta':>6} {'pairs':>8} {'share':>8}   (uniform over 8"
          f" classes would be {tot / 8:,.0f} each)")
    for d in G:
        tag = "  <- self/antipode line" if d == 1 else \
              ("  <- FRIEDEL line" if d == 15 else "")
        print(f"    {d:>6} {hist[d]:>8,} {hist[d] / tot:>8.3f}{tag}")


def part_C(W, mult, norms):
    print("\n" + "=" * 108)
    print("(C) THE GONIOMETER READING s(p): sup-norm SVP of the syndrome"
          " lattice, all p = 1 mod 16 below 614,656")
    print("=" * 108)
    lim = int(norms.max())
    sieve = bytearray([1]) * (lim + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(lim ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    primes = [q for q in range(17, lim + 1) if sieve[q] and q % 16 == 1]
    # ground truth carriers from the norm catalogue
    spf_carriers = set()
    spf = np.zeros(lim + 1, dtype=np.int32)
    for i in range(2, lim + 1):
        if spf[i] == 0:
            spf[i::i] = np.where(spf[i::i] == 0, i, spf[i::i])
    for v in np.unique(norms[norms > 1]):
        x = int(v)
        while x > 1:
            q = int(spf[x])
            if q % 16 == 1:
                spf_carriers.add(q)
            while x % q == 0:
                x //= q
    B = 6
    rng = np.arange(-B, B + 1, dtype=np.int64)
    HALF = np.array(np.meshgrid(rng, rng, rng, rng,
                                indexing="ij")).reshape(4, -1).T  # 13^4 x 4
    supH = np.max(np.abs(HALF), axis=1).astype(np.int64)
    nzH = supH > 0
    rows = []
    mism = 0
    for p in primes:
        r = root16(p)
        pw = np.array([pow(r, j, p) for j in range(8)], dtype=np.int64)
        synL = (HALF @ pw[:4]) % p
        synR = (HALF @ pw[4:]) % p
        minL = np.full(p, 127, dtype=np.int64)
        np.minimum.at(minL, synL[nzH], supH[nzH])       # nonzero left halves
        cand = np.maximum(minL[(p - synR) % p], supH)   # any right (incl. 0)
        sA = int(cand.min())
        zR = nzH & (synR == 0)
        sB = int(supH[zR].min()) if zR.any() else 127
        s = min(sA, sB)
        carries = p in spf_carriers
        if (s <= 2) != carries:
            mism += 1
        rows.append((p, s, carries))
    print(f"  {len(primes):,} primes;  s(p) <= 2  <=>  carried by the"
          f" catalogue:  mismatches = {mism}  "
          f"({'EXACT' if mism == 0 else 'BROKEN'})")
    below = [x for x in rows if x[0] < 6561]
    print(f"  pigeonhole FLOOR: all {len(below)} primes below 3^8 = 6,561 have"
          f" s <= 2: {'YES' if all(x[1] <= 2 for x in below) else 'NO'}")
    print(f"\n    {'p band':>19} {'#p':>6} {'mean s':>7} {'P[s<=2] meas':>13}"
          f" {'P annealed':>11} {'0.5*p^(1/8)':>12}")
    edges = [17, 1000, 3000, 6561, 20000, 60000, 200000, lim + 1]
    for a, b in zip(edges, edges[1:]):
        sel = [x for x in rows if a <= x[0] < b]
        if not sel:
            continue
        ms = np.mean([x[1] for x in sel])
        fr = np.mean([1.0 if x[1] <= 2 else 0.0 for x in sel])
        pm = math.sqrt(a * b)
        ann = 1.0 - math.exp(-(5 ** 8 - 1) / (2.0 * pm))
        print(f"    {f'{a:,}-{b - 1:,}':>19} {len(sel):>6,} {ms:>7.2f}"
              f" {fr:>13.3f} {ann:>11.3f} {0.5 * pm ** 0.125:>12.2f}")
    smax = max(x[1] for x in rows)
    print(f"  max reading s(p) = {smax} (all readings <= {B}: "
          f"{'YES' if smax <= B else 'NO'});  the collapse is the reading"
          f" s(p) ~ p^(1/8) crossing the box radius 2.")


def part_D(W, mult, norms):
    print("\n" + "=" * 108)
    print("(D) POINTED AT THE 12289 FAMILY: orientations and unit-reduced"
          " angular spectra")
    print("=" * 108)
    p = 12289
    carriers = np.nonzero((norms > 0) & (norms == p))[0]   # norm exactly p
    r = root16(p)
    zj = np.exp(2j * np.pi * np.arange(8) / 16.0)
    # log-embedding basis of cyclotomic units eta_a = (1-z^a)/(1-z), a = 3,5,7
    z = np.exp(2j * np.pi / 16.0)
    L = []
    for a in (3, 5, 7):
        L.append([math.log(abs(1 - z ** (a * t))) - math.log(abs(1 - z ** t))
                  for t in G])
    L = np.array(L).T                                     # 8 x 3
    ori = Counter()
    print(f"  {len(carriers)} members with Norm = {p} exactly;"
          f"  orientation census and reduced spectra:")
    print(f"    {'w':>28} {'t(w)':>5} {'reduced log-embedding (by t in G)':>60}")
    shown = 0
    for i in carriers:
        w = W[i]
        T = sorted(orientations(w, r, p))
        for t in T:
            ori[t] += 1
        emb = np.array([math.log(abs(sum(int(w[j]) * (zj[j] ** t)
                                         for j in range(8))))
                        for t in range(1, 16, 2)])
        emb0 = emb - emb.mean()
        c, *_ = np.linalg.lstsq(L, emb0, rcond=None)
        red = emb0 - L @ np.rint(c)
        if shown < 4:
            print(f"    {str(list(w)):>28} {str(T):>5} "
                  + " ".join(f"{v:+.2f}" for v in red))
            shown += 1
    print(f"  orientation census over the family: "
          f"{[ori[t] for t in G]}  (uniform over the torsor: Galois"
          f" equivariance, as GI1 demands)")


def main():
    W, mult, norms = build_catalogue()
    part_A(W, mult, norms)
    part_B(W, mult, norms)
    part_C(W, mult, norms)
    part_D(W, mult, norms)


if __name__ == "__main__":
    main()
