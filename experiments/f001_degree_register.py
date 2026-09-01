"""
F001 -- THE DEGREE REGISTER.

Working the QFT identification  C[mu_{2^v}] ~ (C^2)^{tensor v}  on the DEGREE
itself (not the dimension deg+1).

Four questions:
  Q1  Is the Schmidt rank at a place-value cut a function of deg alone,
      or of deg's binary expansion?           -> law check
  Q2  Where is the entanglement handle informative, and is it informative
      at the prize's rate 1/2?                -> saturation threshold
  Q3  Does the fold act on deg as an exact right shift (deg -> deg>>1),
      while the dimension needs ceil(k/2)?    -> the "+1" located
  Q4  When is RS_k a stabilizer code (frequency set an affine subspace of
      F_2^v)?  Count the tower levels that leave the stabilizer family.

No claim here is a theorem; every number is measured.
"""
import numpy as np
from itertools import product

rng = np.random.default_rng(20260901)


# ---------- states -------------------------------------------------------

def codeword_state(v, deg, rng):
    """|f> ~ sum_j f(w^j)|j>,  f a random complex poly of degree EXACTLY deg."""
    n = 1 << v
    w = np.exp(2j * np.pi / n)
    c = rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)
    c[deg] += 1.0                      # keep the leading coefficient nonzero
    j = np.arange(n)
    # f(w^j) = sum_i c_i w^{ij}
    return (c[None, :] * w ** (np.outer(j, np.arange(deg + 1)))).sum(axis=1)


def schmidt_rank(amp, v, k, tol=1e-9):
    """Rank across the place-value cut L = 2^k:  j = a*2^k + b."""
    M = amp.reshape(1 << (v - k), 1 << k)
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol * s[0]).sum()), s


def eps_rank(s, eps):
    return int((s > eps * s[0]).sum())


# ---------- Q1 / Q2 : the rank law and its saturation --------------------

def q1_q2(v, degrees, rng):
    n = 1 << v
    rows, viol = [], 0
    for deg in degrees:
        amp = codeword_state(v, deg, rng)
        for k in range(1, v):
            r, _ = schmidt_rank(amp, v, k)
            pred = min(deg + 1, 1 << k, 1 << (v - k))
            if r != pred:
                viol += 1
                rows.append((deg, k, r, pred))
    return viol, rows


def saturation_report(v):
    """A cut is SATURATED when the rank hits min(2^k,2^{v-k}) and so carries
    no information about deg.  Report the largest deg with some unsaturated cut."""
    out = []
    for deg in range(n_of(v)):
        sat = all(min(deg + 1, 1 << k, 1 << (v - k)) == min(1 << k, 1 << (v - k))
                  for k in range(1, v))
        out.append((deg, sat))
    last_informative = max((d for d, s in out if not s), default=None)
    return last_informative


def n_of(v):
    return 1 << v


# ---------- Q3 : the fold ------------------------------------------------

def fold_degree(coeffs, beta):
    """f(z) = A(z^2) + z B(z^2);  D_beta = A + beta B."""
    A, B = coeffs[0::2], coeffs[1::2]
    m = max(len(A), len(B))
    A = np.pad(A, (0, m - len(A)))
    B = np.pad(B, (0, m - len(B)))
    return A + beta * B


def q3(vmax=12, trials=3, rng=rng):
    bad_deg, bad_dim, checked = 0, 0, 0
    for v in range(3, vmax + 1):
        for deg in range(0, (1 << v)):
            for _ in range(trials):
                c = rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)
                c[deg] += 1.0
                beta = rng.normal() + 1j * rng.normal()
                d2 = fold_degree(c, beta)
                nz = np.nonzero(np.abs(d2) > 1e-12)[0]
                got_deg = int(nz[-1]) if len(nz) else -1
                checked += 1
                if got_deg != deg >> 1:
                    bad_deg += 1
                if (got_deg + 1) != -(-(deg + 1) // 2):     # ceil(k/2)
                    bad_dim += 1
        if v >= 8:
            break
    return checked, bad_deg, bad_dim


# ---------- Q4 : stabilizer levels ---------------------------------------

def is_affine_subspace(S, v):
    """Is the frequency set S subseteq F_2^v an affine subspace?"""
    S = set(S)
    if not S:
        return False
    s0 = next(iter(S))
    V = {s ^ s0 for s in S}
    if len(V) & (len(V) - 1):
        return False                      # size not a power of two
    for a, b in product(V, V):
        if a ^ b not in V:
            return False
    return True


def tower(deg):
    t = []
    while deg > 0:
        t.append(deg)
        deg >>= 1
    t.append(0)
    return t


def q4(v, deg):
    """Walk the fold tower; at each level ask whether {0..deg} is a subcube."""
    rows = []
    for d in tower(deg):
        S = list(range(d + 1))
        rows.append((d, bin(d)[2:], is_affine_subspace(S, v), bin(d + 1).count('1')))
    return rows


# ---------- run ----------------------------------------------------------

if __name__ == "__main__":
    print("=" * 72)
    print("Q1  RANK LAW:  rank(cut k) == min(deg+1, 2^k, 2^{v-k}) ?")
    for v in (6, 8, 10):
        degs = range(0, 1 << v) if v <= 8 else range(0, 1 << v, 7)
        viol, rows = q1_q2(v, degs, rng)
        print(f"   v={v:2d}  degrees tested={len(list(degs)):5d}   violations={viol}")
        for r in rows[:5]:
            print("      MISMATCH deg=%d k=%d got=%d pred=%d" % r)

    print()
    print("Q1b DOES THE BINARY STRUCTURE OF deg MATTER?  (same deg+1, "
          "different bit patterns cannot be compared -- so: is rank a "
          "function of deg alone across 20 random f per deg?)")
    v = 8
    spread = 0
    for deg in range(0, 1 << v, 13):
        ranks = set()
        for _ in range(20):
            amp = codeword_state(v, deg, rng)
            ranks.add(tuple(schmidt_rank(amp, v, k)[0] for k in range(1, v)))
        if len(ranks) > 1:
            spread += 1
    print(f"   v=8: degrees whose rank vector varied over 20 random f: {spread}")

    print()
    print("Q2  SATURATION: largest deg with at least one UNSATURATED cut")
    for v in (6, 8, 10, 12):
        li = saturation_report(v) if v <= 12 else None
        thr = (1 << (v // 2)) - 2
        print(f"   v={v:2d}  n={1<<v:5d}  last informative deg = {li:5d}"
              f"   (2^floor(v/2)-2 = {thr})"
              f"   rate there = {(li+1)/(1<<v):.5f}")
    print("   PRIZE POINT v=8, deg=127 (rate 1/2):")
    amp = codeword_state(8, 127, rng)
    for k in range(1, 8):
        r, _ = schmidt_rank(amp, 8, k)
        print(f"      cut k={k}: rank={r:3d}  max possible={min(1<<k,1<<(8-k)):3d}"
              f"  {'SATURATED' if r == min(1<<k,1<<(8-k)) else 'informative'}")

    print()
    print("Q3  THE FOLD:  deg -> deg>>1 exact?   dim -> ceil(k/2)?")
    checked, bad_deg, bad_dim = q3()
    print(f"   folds checked={checked}   deg!=deg>>1 : {bad_deg}"
          f"   dim!=ceil(k/2) : {bad_dim}")

    print()
    print("Q4  STABILIZER LEVELS OF THE TOWER")
    for deg in (127, 100, 200, 255, 63):
        rows = q4(8, deg)
        stab = sum(1 for _, _, s, _ in rows if s)
        zeros = len(bin(deg)[2:]) - bin(deg).count('1')
        print(f"   deg={deg:3d} ({bin(deg)[2:]:>8s})  levels={len(rows)}"
              f"  stabilizer levels={stab}"
              f"  non-stabilizer={len(rows)-stab}"
              f"  zeros in deg={zeros}")
        for d, b, s, pc in rows:
            print(f"        deg={d:3d} {b:>8s}  subcube={str(s):5s}  popcount(deg+1)={pc}")

    print()
    print("Q5  EPS-RANK OF CONSECUTIVE SUPPORT (the flagged wrinkle)")
    v = 10
    for deg in (7, 15, 31, 63):
        amp = codeword_state(v, deg, rng)
        k = v // 2
        r, s = schmidt_rank(amp, v, k)
        print(f"   v={v} deg={deg:3d} cut k={k}: algebraic-tol rank={r:3d}"
              f"  eps-rank@1e-9={eps_rank(s,1e-9):3d}"
              f"  @1e-6={eps_rank(s,1e-6):3d}  @1e-3={eps_rank(s,1e-3):3d}"
              f"  bound deg+1={deg+1}")
