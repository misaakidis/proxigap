#!/usr/bin/env python3
"""
field_staircase_profile.py  -- 2026-07-22, field-staircase research agent.

DIRECTION 1 (PROFILE, unconditional): compute the melting-curve minimum log2 p as a
function of depth down the decimation tower for the deployment points in
field_search_artifacts.md, using the (gamma, K) -> (gamma', K') transform derived from the
norm rigidity theorem (audit_norm_per_rung_PROMOTED.md).

Per one decimation step (fold mu_m -> mu_{m/2}, G4):
    n  -> n/2          (domain halves)
    w  -> floor(w/2)   (surviving window / degree halves)
    k  -> k/2          (|M Delta M'| halves; K = min(2m,n) or |MDeltaM'|)
    gamma = w/n  -> gamma           (PRESERVED exactly when w even; G4)
    K            -> K/2             (halves)

Two readings of the melting-curve minimum log2 p_min at layer r (both reported;
m-lens is the operative Diamantane optimum per field_search_artifacts.md sec.2):
  full-form (task-literal gamma=w/n):  log2 p_min = (1/(2 gamma_r)) (1 + log2 K_r),  K_r=min(2 w_r, n_r)
      -> drops by 1/(2 gamma) per step (gamma preserved, K halves). DOMINATED / not deployed.
  m-lens (low-weight resolved):        log2 p_min = (1 + log2(2 w_r)) / (2 gamma_J),  gamma_J = sqrt(rho)-rho
      -> drops by 1/(2 gamma_J) ~ 2.415 bits per step at rho=1/2. OPERATIVE.

Also: the available prime ladder at each layer. For domain mu_{n_r} to EXIST in F_p we need
n_r | p-1, i.e. p == 1 (mod n_r). As r grows the two-adicity requirement RELAXES, so smaller
primes become admissible deeper. The per-layer optimum = smallest prime p == 1 (mod n_r) with
log2 p > melting_min(r).

DIRECTION 3 (NET ACCOUNTING): idealized staircase savings minus crossing cost for the best
sound crossing candidate (b) CRT/base-decomposition re-encoding. Break-even reported.
"""

import sympy
from sympy import isprime, log, sqrt
import math

RHO = 0.5
GAMMA_J = math.sqrt(RHO) - RHO            # Johnson gap at rho=1/2 = 0.20710...

# deployment points from field_search_artifacts.md sec.2  (n, w)
POINTS = [
    (2**16, 2**6),
    (2**20, 2**8),
    (2**20, 2**10),
    (2**24, 2**12),
]

def melting_full(n, w):
    """full-form (task-literal gamma=w/n) melting minimum, bits.  K=min(2w,n)."""
    gamma = w / n
    K = min(2 * w, n)
    return (1.0 / (2 * gamma)) * (1 + math.log2(K))

def melting_mlens(w):
    """m-lens (operative) melting minimum, bits.  K=2w, threshold vs Johnson gap."""
    K = 2 * w
    return (1 + math.log2(K)) / (2 * GAMMA_J)

def smallest_admissible_prime(n_r, min_bits, cap_bits=64):
    """smallest prime p == 1 (mod n_r) with log2 p > min_bits (and <= cap_bits).
    Returns (p, log2 p) or (None, None) if none <= cap_bits."""
    # p = 1 + t*n_r, smallest t making log2 p > min_bits
    lo = 2 ** min_bits
    t = max(1, math.ceil((lo - 1) / n_r))
    while True:
        p = 1 + t * n_r
        if math.log2(p) > cap_bits:
            return None, None
        if isprime(p):
            return p, math.log2(p)
        t += 1

def tower_profile(n, w, reading="mlens"):
    """Return list of per-layer dicts down the tower until w_r < 1 (collision structure gone).
    Layer r: domain n_r=n/2^r, window w_r=floor(w/2^r)."""
    v = int(round(math.log2(n)))
    rows = []
    r = 0
    while True:
        n_r = n // (2 ** r)
        w_r = w // (2 ** r)
        if w_r < 1 or n_r < 2:
            break
        if reading == "mlens":
            mmin = melting_mlens(w_r)
        else:
            mmin = melting_full(n_r, w_r)
        min_bits_int = max(1, math.ceil(mmin))
        p, log2p = smallest_admissible_prime(n_r, min_bits_int)
        rows.append(dict(r=r, n_r=n_r, w_r=w_r, gamma=w_r / n_r,
                         melt_min=mmin, prime=p, log2p=log2p))
        r += 1
    return rows

def idealized_savings(rows, weight="layer"):
    """Sum over layers of over-provisioned bits vs a single field pinned at layer-0 melt_min.
    weight='layer': multiply per-element excess by n_r (FRI committed-layer elements).
    weight='syndrome': multiply by w_r (Diamantane syndromes per layer).
    weight='elem': per-element excess only (raw staircase profile)."""
    top = rows[0]["melt_min"]
    total = 0.0
    for row in rows:
        excess = top - row["melt_min"]          # bits/element the deep layer over-provisions
        if weight == "layer":
            total += excess * row["n_r"]
        elif weight == "syndrome":
            total += excess * row["w_r"]
        else:
            total += excess
    return total

def crossing_break_even(rows, C_per_elem):
    """Best sound crossing = candidate (b) CRT/base-decomposition re-encoding.
    Switch ONCE at layer r*: all layers r>=r* use prime p_{r*} (bits = melt_min(r*)).
    savings(r*)   = (log2p_0 - melt_min(r*)) * sum_{r>=r*} n_r      [bits saved below the switch]
    cost(r*)      = C_per_elem * n_{r*}                             [re-encode the crossing layer]
    Return the layer with max net, and whether any net>0 exists.
    C_per_elem in bits/element = cost of a sound digit-decomposition + range + recomposition
    consistency proof + fresh Merkle commitment per re-encoded element."""
    top = rows[0]["melt_min"]
    best = None
    results = []
    for i, row in enumerate(rows):
        rstar = row["r"]
        delta = top - row["melt_min"]
        savings = delta * sum(rw["n_r"] for rw in rows[i:])
        cost = C_per_elem * row["n_r"]
        net = savings - cost
        results.append((rstar, delta, savings, cost, net))
        if best is None or net > best[4]:
            best = (rstar, delta, savings, cost, net)
    return best, results


if __name__ == "__main__":
    print("=" * 78)
    print("FIELD STAIRCASE PROFILE  (rho=1/2, gamma_J = sqrt(rho)-rho = %.5f)" % GAMMA_J)
    print("Per decimation step: n->n/2, w->floor(w/2), gamma preserved, K halves.")
    print("m-lens drop/step = 1/(2 gamma_J) = %.3f bits ; full-form drop/step = 1/(2 gamma)." % (1/(2*GAMMA_J)))
    print("=" * 78)

    for (n, w) in POINTS:
        v = int(round(math.log2(n)))
        gamma = w / n
        print("\n" + "#" * 74)
        print(f"# DEPLOYMENT POINT  (n=2^{v}, w={w}=2^{int(round(math.log2(w)))})  gamma=w/n=2^{int(round(math.log2(gamma)))}")
        print("#" * 74)
        print(f"  full-form melt_min (layer 0, dominated) = {melting_full(n,w):8.1f} bits")
        print(f"  m-lens   melt_min (layer 0, operative)  = {melting_mlens(w):8.2f} bits")

        rows = tower_profile(n, w, reading="mlens")
        print("\n  m-lens STAIRCASE (per layer): smallest admissible prime p==1 mod n_r, log2p>melt_min")
        print("   r   n_r        w_r    gamma_r    melt_min   ceil  smallest_prime      log2p")
        for row in rows:
            ptxt = f"{row['prime']:<18}" if row['prime'] else "(> cap)           "
            l2 = f"{row['log2p']:6.2f}" if row['log2p'] else "  --  "
            print(f"  {row['r']:2d}  {row['n_r']:<9} {row['w_r']:<5}  {row['gamma']:.6f}  "
                  f"{row['melt_min']:8.2f}   {math.ceil(row['melt_min']):4d}  {ptxt} {l2}")

        # idealized savings (direction 1)
        s_elem = idealized_savings(rows, "elem")
        s_synd = idealized_savings(rows, "syndrome")
        s_layer = idealized_savings(rows, "layer")
        print(f"\n  IDEALIZED SAVINGS vs single field pinned at layer-0 melt_min ({rows[0]['melt_min']:.2f} b):")
        print(f"    per-element (sum of excess over layers)     = {s_elem:12.2f} bits")
        print(f"    syndrome-weighted (x w_r per layer)         = {s_synd:12.2f} bits")
        print(f"    FRI-layer-weighted (x n_r per layer)        = {s_layer:12.2f} bits")
        # depth
        print(f"    tower depth with live collision structure   = {len(rows)} layers (~log2 w = {math.log2(w):.1f})")

        # NET accounting (direction 3): best sound crossing = (b) CRT re-encode.
        # cost model: C_per_elem = one fresh field-element commitment + digit range/recomp witness.
        # optimistic  C = log2p_0  (~31 b, a single re-commit, no range-proof overhead)
        # realistic   C = 3*log2p_0 (digit decomposition + range proofs + recomposition + Merkle)
        top_bits = rows[0]["log2p"] or rows[0]["melt_min"]
        for label, C in [("optimistic C=1x log2p_0", top_bits),
                         ("realistic  C=3x log2p_0", 3 * top_bits)]:
            best, results = crossing_break_even(rows, C)
            rstar, delta, sav, cost, net = best
            verdict = "NET-POSITIVE" if net > 0 else "net-negative"
            print(f"\n  NET (one prime switch, {label} = {C:.1f} b/elem):")
            print(f"    best switch layer r*={rstar}: delta={delta:.2f}b/elem, "
                  f"savings={sav:.1f}b, cost={cost:.1f}b, NET={net:+.1f}b  -> {verdict}")

    print("\n" + "=" * 78)
    print("SUMMARY: m-lens over-provisioning is ~2.415 bits/element/layer; the descent is only")
    print("~log2(w) layers deep; the sound crossing (CRT re-encode) costs >= 1 field element per")
    print("re-encoded element. Per-element saving (O(bits)) << per-element crossing cost")
    print("(O(field size)). See field_staircase.md for the verdict.")
    print("=" * 78)
