#!/usr/bin/env python3
"""
repulsion_conditional_recheck.py -- conditional-null re-check of the block-free syndrome
repulsion (2026-07-21, measurement agent; charge item 2; exponent_race.md 4,
sieber_richter_measurements.md 8).

QUESTION. Block-free syndromes at n=16, w=3 were once measured "sub-random by >= 90x"
(0 observed collision pairs vs ~92 naively expected at p=97).  Upstream 8.2 already
corrected the units (orbit events, not pairs).  This script re-derives the null with the
THREE conditionings the charge names, all computed EXACTLY:

  (i)   WEIGHT (pair-distance) conditioning: the separation lemma [THM,
        collision_taxonomy.py] says distinct same-fibre pairs have |M \\ M'| >= w+1,
        so pairs at distance <= w are DETERMINISTICALLY ineligible.  At n=16 the
        radius-w ball is a large fraction of the space, so this is a big correction:
        E_elig = (#pairs with |M\\M'| >= w+1) / p^w  <  E_U = C(N_bf,2)/p^w.
  (ii)  BLOCK-OCCUPANCY-PROFILE conditioning: subsets classed by exact per-block
        occupancy vector (c_0..c_3).  Under any iid-syndrome null, profile conditioning
        cannot change E; what CAN change it is a profile-dependent syndrome marginal.
        We compute per-profile sector masses exactly (no shot noise) and the
        profile-pair composition of real collisions at the calibration prime p=17.
  (iii) DILATION-ORBIT conditioning: accidental collisions arrive in whole dilation
        multiplets; the Poissonizable unit is the orbit event.  Exact orbit
        decomposition of the block-free family gives the mean orbit size; at m = n/2
        complement duality halves independent events (conservative), as upstream.

  Plus SECTOR conditioning (F1 direction): E_sector = sum_s C(N_s,2)/cells_s using the
  exact observed sector masses -- can only RAISE the null vs uniform (Cauchy-Schwarz),
  computed to show the deficit is not a marginal artefact.

CELLS: n=16, w=3 (d0=4, B=4, blocks = residue classes mod 4), m in {6,7,8}
(m=7 is new -- adds clean cells whose complement leaves the census), all primes
p = 1 mod 16 in [17, 577] (p_min = 17 is the calibration cell where the gas exists).

UNITS: subset pairs unless marked ev.  Complement caveat: m=8 events are also
reported /2 (complement-conservative).  w=3, n=16 is NOT the challenge regime; this is
a null-methodology cell.

Output: SCRATCH/repulsion_conditional_recheck.json
"""
import os, json, math, itertools
from collections import Counter

import numpy as np
from sympy import isprime, primitive_root

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")
N, W, D0, B = 16, 3, 4, 4
PRIMES = [p for p in range(17, 578) if p % 16 == 1 and isprime(p)]


def order_n_element(p, n=N):
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    assert pow(h, n // 2, p) != 1
    return h


def rot(mask, r):
    return ((mask << r) | (mask >> (N - r))) & 0xFFFF


def build_family(m):
    """Block-free m-subsets: masks (uint32), combos, profiles, orbit data."""
    masks, profiles = [], []
    for M in itertools.combinations(range(N), m):
        cnt = [0, 0, 0, 0]
        for e in M:
            cnt[e % B] += 1
        if max(cnt) == D0:      # contains a full block
            continue
        masks.append(sum(1 << e for e in M))
        profiles.append(tuple(cnt))
    masks = np.array(masks, dtype=np.uint32)
    # dilation orbit decomposition (exponent shift e -> e+1)
    canon = masks.copy()
    for r in range(1, N):
        canon = np.minimum(canon, ((masks << r) | (masks >> (N - r))) & 0xFFFF)
    orbs = Counter(canon.tolist())
    orbit_sizes = Counter(orbs.values())
    mean_orbit = len(masks) / len(orbs)
    return masks, profiles, mean_orbit, dict(orbit_sizes)


def pair_distance_profile(masks):
    """Exact histograms over all unordered pairs: |M \\ M'| = |Delta|/2, and the
    antipodally ANTIsymmetric pairs (Phi_16 = X^8+1 divides f_D, i.e.
    rot_8(M \\ M') = M' \\ M) per distance -- the exception branch of the odd-class
    norm dichotomy (norm_per_rung_and_orbit_slices.md 2.1)."""
    hist, anti = Counter(), Counter()
    nb = len(masks)
    for a in range(0, nb, 256):
        blk = masks[a:a + 256]
        for i, mi in enumerate(blk):
            rest = masks[a + i + 1:]
            x = np.bitwise_count(np.bitwise_xor(rest, mi)) // 2
            A = mi & ~rest
            Bb = rest & ~mi
            asym = (((A << 8) | (A >> 8)) & 0xFFFF) == Bb
            for d, c in zip(*np.unique(x, return_counts=True)):
                hist[int(d)] += int(c)
            if asym.any():
                for d, c in zip(*np.unique(x[asym], return_counts=True)):
                    anti[int(d)] += int(c)
    return dict(sorted(hist.items())), dict(sorted(anti.items()))


def syndromes(masks, p, h):
    mu = np.array([pow(h, e, p) for e in range(N)], dtype=np.int64)
    mu2 = mu * mu % p
    mu3 = mu2 * mu % p
    bits = ((masks[:, None] >> np.arange(N)[None, :]) & 1).astype(np.int64)
    z1 = bits @ mu % p
    z2 = bits @ mu2 % p
    z3 = bits @ mu3 % p
    return z1, z2, z3, (z1 * p + z2) * p + z3


def sector_of(z1, z2, z3):
    zero = (z1 == 0) & (z2 == 0) & (z3 == 0)
    short = (z1 == 0) & (z3 == 0) & ~zero
    out = np.full(len(z1), "bulk", dtype=object)
    out[short] = "short"
    out[zero] = "zero"
    return out


def main():
    out = dict(n=N, w=W, d0=D0, B=B, primes=PRIMES, n_primes=len(PRIMES),
               note="w=3 at n=16 is a null-methodology cell, not challenge regime",
               cells={})
    band_E_ev = 0.0          # conditioned expected events, p >= 97, all m
    band_E_ev_cons = 0.0     # with m=8 complement /2
    for m in (6, 7, 8):
        masks, profiles, mean_orbit, orbit_sizes = build_family(m)
        nb = len(masks)
        dist = pair_distance_profile(masks)
        all_pairs = nb * (nb - 1) // 2
        elig = sum(c for d, c in dist.items() if d >= W + 1)
        assert sum(dist.values()) == all_pairs
        pcls = Counter(profiles)
        cell = dict(N_bf=nb, C_nm=math.comb(N, m), all_pairs=all_pairs,
                    eligible_pairs=elig, eligible_fraction=elig / all_pairs,
                    pair_distance_hist=dist, mean_orbit_size=mean_orbit,
                    orbit_size_hist=orbit_sizes,
                    n_profile_classes=len(pcls),
                    per_p={})
        print(f"m={m}: N_bf={nb}, eligible pair fraction = {elig/all_pairs:.4f} "
              f"(separation lemma excludes {1-elig/all_pairs:.1%}), "
              f"mean orbit {mean_orbit:.2f}")
        for p in PRIMES:
            h = order_n_element(p)
            z1, z2, z3, key = syndromes(masks, p, h)
            sec = sector_of(z1, z2, z3)
            uk, inv, cnt = np.unique(key, return_inverse=True, return_counts=True)
            obs_pairs = int((cnt.astype(object) * (cnt - 1) // 2).sum())
            # sector masses and sector-conditioned null (F1: raises E)
            Ns = Counter(sec.tolist())
            cells_s = dict(zero=1, short=p - 1, bulk=p**3 - p)
            E_sector = sum(Ns[s] * (Ns[s] - 1) / 2 / cells_s[s] for s in Ns)
            E_U = all_pairs / p**3
            E_elig = elig / p**3
            # combined: eligibility fraction applied to the sector-conditioned null
            E_cond = E_sector * (elig / all_pairs)
            ev = dict(E_U_pairs=E_U, E_eligible_pairs=E_elig,
                      E_sector_pairs=E_sector, E_conditioned_pairs=E_cond,
                      E_U_events=E_U / mean_orbit,
                      E_conditioned_events=E_cond / mean_orbit,
                      observed_pairs=obs_pairs,
                      G0=int(cnt[uk == 0][0]) if (uk == 0).any() else 0,
                      sector_mass={s: int(Ns[s]) for s in Ns})
            # per-profile sector masses: exact, no shot noise (only at p=97 for report)
            if p == 97:
                prof_short = {}
                pa = np.array([hash(t) for t in profiles])  # class id via hash ok here
                for t in pcls:
                    sel = np.array([pr == t for pr in profiles])
                    prof_short[str(t)] = dict(
                        N=int(sel.sum()),
                        short_frac=float((sec[sel] == "short").mean()),
                        zero_frac=float((sec[sel] == "zero").mean()))
                ev["profile_sector_masses_p97"] = prof_short
            # calibration prime: decompose real collisions
            if p == 17 and obs_pairs:
                pair_orbits = set()
                prof_pairs = Counter()
                total = 0
                order = np.argsort(inv, kind="stable")
                bnd = np.flatnonzero(np.diff(inv[order])) + 1
                groups = np.split(order, bnd)
                for gidx in groups:
                    if len(gidx) < 2:
                        continue
                    for i, jj in itertools.combinations(gidx.tolist(), 2):
                        total += 1
                        prof_pairs[tuple(sorted((profiles[i], profiles[jj])))] += 1
                        cp = min(min(rot(int(masks[i]), r), rot(int(masks[jj]), r))
                                 * (1 << 16)
                                 + max(rot(int(masks[i]), r), rot(int(masks[jj]), r))
                                 for r in range(N))
                        pair_orbits.add(cp)
                ev["calibration"] = dict(
                    pairs=total, pair_orbit_events=len(pair_orbits),
                    mean_pair_multiplet=total / max(1, len(pair_orbits)),
                    top_profile_pairs=[(str(k), v) for k, v in
                                       prof_pairs.most_common(6)])
            cell["per_p"][p] = ev
            if p >= 97:
                e = E_cond / mean_orbit
                band_E_ev += e
                band_E_ev_cons += e / (2 if m == 8 else 1)
        out["cells"][f"m{m}"] = cell
    out["band_p_ge_97"] = dict(
        conditioned_expected_events=band_E_ev,
        conditioned_expected_events_complement_conservative=band_E_ev_cons,
        P0=math.exp(-band_E_ev), P0_conservative=math.exp(-band_E_ev_cons))
    with open(os.path.join(SCRATCH, "repulsion_conditional_recheck.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out["band_p_ge_97"], indent=1))


if __name__ == "__main__":
    main()
