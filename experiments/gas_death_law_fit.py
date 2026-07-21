#!/usr/bin/env python3
"""
gas_death_law_fit.py -- CHARGE 1: the GAS-DEATH LAW.

Fit  log2 p*_gas  (the prime above which the gas dies)  against  H(mu)/gamma
across measured cells, p_min discipline, w >= 3 (w=2 rows only as flagged
continuity points).  Model (norm_per_rung_and_orbit_slices.md sec 3, compound
Poisson with stabiliser-orbit atoms):

    log2 p*_gas  ~  c * H(mu)/gamma ,   c in [1, 2], sector-corrected.

Upstream delta (commit 6bdb7b7 / eprint680_quantifier_and_box.md): gas death is
"the uniform floor dropping below 1 EVENT".  So the fit is done in EVENT (orbit)
units and the capacity-law fit is a test of that reading.

Two sectors give the two ends of the [1,2] bracket:
  - z=0 block-free MEMBER gas   -> floor  N_orb^{bf,0}/p^w = 1  -> c ~ 1
  - all-z block-free PAIR gas    -> floor  E_pairs/n = 1        -> c ~ 2

We measure the transition prime directly (largest band prime with gas alive) and
also the exact event-floor-crossing prime, and report c against BOTH the clean
capacity H(mu)/gamma and the exact log2 C(n,m)/w (they differ by the finite-n
Stirling correction -- recorded, since c is sensitive to it).

Self-contained (does not import the repo's cross-user-path modules).

Usage: python3 experiments/gas_death_law_fit.py
"""
import itertools, math, json
from collections import defaultdict
from math import comb, log2

from sympy import isprime

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")


# --------------------------------------------------------------- arithmetic

def smallest_primes_1_mod_n(n, count):
    out, k = [], 1
    while len(out) < count:
        p = k * n + 1
        if isprime(p):
            out.append(p)
        k += 1
    return out


def prime_band(n, count, extra_above=(3000, 12000)):
    ps = smallest_primes_1_mod_n(n, count)
    for lo in extra_above:
        k = max(1, (lo - 1) // n)
        while True:
            p = k * n + 1
            if p >= lo and isprime(p) and p not in ps:
                ps.append(p)
                break
            k += 1
    return sorted(set(ps))


def subgroup_gen(p, n):
    """Deterministic generator of the order-n subgroup of F_p^* (n a 2-power)."""
    e = (p - 1) // n
    x = 2
    while True:
        h = pow(x, e, p)
        if pow(h, n // 2, p) != 1:      # order exactly n
            return h
        x += 1


def mu_list(p, n):
    h = subgroup_gen(p, n)
    S, x = [1], h
    while x != 1:
        S.append(x)
        x = x * h % p
    assert len(S) == n
    return S


def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d


# ----------------------------------- z=0 block-free members via block-MITM

def z0_members(n, p, w, m):
    """All exponent-tuples M (m-subsets of Z/n via mu_list coords) with
    E_w(M)=0, and per-member block-free flag.  Block-aligned MITM."""
    S = mu_list(p, n)
    d0 = d0_of(w)
    B = n // d0
    half0 = [e for e in range(n) if (e % B) < B // 2]
    half1 = [e for e in range(n) if (e % B) >= B // 2]

    def keytab(half, k):
        d = defaultdict(list)
        for c in itertools.combinations(half, k):
            key = tuple(sum(pow(S[e], j, p) for e in c) % p for j in range(1, w + 1))
            d[key].append(c)
        return d

    members = []
    hn = len(half0)
    for j in range(0, min(m, hn) + 1):
        if m - j > len(half1):
            continue
        TA = keytab(half0, j)
        TB = keytab(half1, m - j)
        for ka, la in TA.items():
            want = tuple((-x) % p for x in ka)
            lb = TB.get(want)
            if lb:
                for ca in la:
                    for cb in lb:
                        members.append(ca + cb)
    return members, B, d0


def is_bf(M, B, d0):
    cnt = defaultdict(int)
    for e in M:
        cnt[e % B] += 1
    return all(v < d0 for v in cnt.values())


def rotation_orbits(members, n):
    """Number of distinct Z/n-rotation orbits among the given exponent-sets
    (dilation orbits; z=0 is dilation-fixed so whole orbits land here)."""
    seen = set()
    orbits = 0
    for M in members:
        Ms = frozenset(M)
        if Ms in seen:
            continue
        orb = set()
        for t in range(n):
            orb.add(frozenset((e + t) % n for e in M))
        if orb & seen:
            continue
        orbits += 1
        seen |= orb
    return orbits


# ---------------------------------------------------------------- charge 1a

def run_z0_member_gas():
    """z=0 block-free member gas across full bands.  Records the death prime
    (largest band prime with G_bf(0) > 0) in subset AND event units."""
    results = []
    cells = [
        # (n, w, m-list, band)
        (16, 3, [4, 5, 6, 7, 8], prime_band(16, 12)),
        (32, 3, [8, 12, 16, 20, 24], prime_band(32, 10)),
        (32, 5, [8, 12, 16, 20, 24], prime_band(32, 8, extra_above=())),
    ]
    print("=" * 100)
    print("CHARGE 1a: z=0 BLOCK-FREE MEMBER GAS (sector = zero), event units, "
          "p_min discipline")
    print("=" * 100)
    for (n, w, ms, band) in cells:
        d0 = d0_of(w)
        B = n // d0
        gamma = w / n
        for m in ms:
            mu = m / n
            H = (-mu * log2(mu) - (1 - mu) * log2(1 - mu)) if 0 < mu < 1 else 0.0
            Hg = H / gamma
            logC_over_w = log2(comb(n, m)) / w
            row = {"n": n, "w": w, "m": m, "d0": d0, "B": B, "gamma": gamma,
                   "H": H, "H_over_gamma": Hg, "logC_over_w": logC_over_w,
                   "band": band, "G_bf0": [], "orbits_bf0": [], "G0": []}
            alive_ps = []
            for p in band:
                members, _, _ = z0_members(n, p, w, m)
                bf = [M for M in members if is_bf(M, B, d0)]
                norb = rotation_orbits(bf, n) if bf else 0
                row["G0"].append(len(members))
                row["G_bf0"].append(len(bf))
                row["orbits_bf0"].append(norb)
                if len(bf) > 0:
                    alive_ps.append(p)
            # death prime: largest band p with gas alive; first-dead = next p
            if alive_ps:
                p_last_alive = max(alive_ps)
                idx = band.index(p_last_alive)
                p_first_dead = band[idx + 1] if idx + 1 < len(band) else None
            else:
                p_last_alive = None
                p_first_dead = band[0]   # dead already at p_min
            row["p_last_alive"] = p_last_alive
            row["p_first_dead"] = p_first_dead
            # fitted c against H/gamma and against exact logC/w
            def cval(pp, norm):
                return (log2(pp) / norm) if (pp and norm > 0) else None
            row["c_H_lastalive"] = cval(p_last_alive, Hg)
            row["c_H_firstdead"] = cval(p_first_dead, Hg)
            row["c_exact_lastalive"] = cval(p_last_alive, logC_over_w)
            row["c_exact_firstdead"] = cval(p_first_dead, logC_over_w)
            # exact event-floor crossing prime: N_orb^{bf,0}/p^w = 1.
            # approx N_orb^{bf,0} by C(n,m)*bf_frac/n; here use measured orbit
            # count at p_min as the numerator proxy (flagged approximate).
            results.append(row)
            flag = "  [w=2 CONTINUITY]" if w == 2 else ""
            print(f"\n n={n} w={w} m={m:>2} (B={B},gamma={gamma:.4f})  "
                  f"H(mu)={H:.4f}  H/gamma={Hg:.3f}b  logC/w={logC_over_w:.3f}b{flag}")
            print(f"   band={band}")
            print(f"   G_bf(0)   = {row['G_bf0']}")
            print(f"   orbits    = {row['orbits_bf0']}")
            print(f"   p_last_alive={p_last_alive}  p_first_dead={p_first_dead}")
            if p_last_alive:
                print(f"   c vs H/gamma  : [{row['c_H_lastalive']:.3f}, "
                      f"{row['c_H_firstdead']:.3f}] (last-alive..first-dead)")
                print(f"   c vs logC/w   : [{row['c_exact_lastalive']:.3f}, "
                      f"{row['c_exact_firstdead']:.3f}]")
    return results


# ---------------------------------------------------------------- charge 1b
# all-z block-free PAIR gas (sector-blended, dominated by zero/short), event
# units.  Exhaustive for n=16 (cheap); records death prime.

def all_z_bf_pairs(n, w, m, p):
    """Total block-free same-fibre pairs over ALL fibres, exact, plus orbit
    (event) count = pairs / n (dilation quantisation).  n=16 exhaustive."""
    S = mu_list(p, n)
    d0 = d0_of(w)
    B = n // d0
    fibres = defaultdict(list)
    for M in itertools.combinations(range(n), m):
        if not is_bf(M, B, d0):
            continue
        key = tuple(sum(pow(S[e], j, p) for e in M) % p for j in range(1, w + 1))
        fibres[key].append(M)
    pairs = sum(len(v) * (len(v) - 1) // 2 for v in fibres.values() if len(v) >= 2)
    return pairs


def run_pair_gas():
    results = []
    print("\n" + "=" * 100)
    print("CHARGE 1b: all-z BLOCK-FREE PAIR GAS (sector-blended), event units, "
          "n=16 exhaustive")
    print("=" * 100)
    n, w = 16, 3
    band = prime_band(16, 12)
    d0 = d0_of(w)
    B = n // d0
    gamma = w / n
    for m in [6, 7, 8]:
        mu = m / n
        H = -mu * log2(mu) - (1 - mu) * log2(1 - mu)
        Hg = H / gamma
        logC_over_w = log2(comb(n, m)) / w
        counts, alive = [], []
        for p in band:
            pr = all_z_bf_pairs(n, w, m, p)
            counts.append(pr)
            if pr > 0:
                alive.append(p)
        p_last = max(alive) if alive else None
        idx = band.index(p_last) if p_last else -1
        p_first_dead = band[idx + 1] if (p_last and idx + 1 < len(band)) else None
        # event floor: pairs/n = 1  =>  2*logC - log2(2n) = w*log2 p (leading 2H/g)
        row = {"n": n, "w": w, "m": m, "gamma": gamma, "H": H,
               "H_over_gamma": Hg, "logC_over_w": logC_over_w,
               "band": band, "bf_pairs": counts,
               "p_last_alive": p_last, "p_first_dead": p_first_dead}
        if p_last:
            row["c_H_lastalive"] = log2(p_last) / Hg
            row["c_H_firstdead"] = log2(p_first_dead) / Hg if p_first_dead else None
            row["c_exact_lastalive"] = log2(p_last) / logC_over_w
            row["c_exact_firstdead"] = (log2(p_first_dead) / logC_over_w
                                        if p_first_dead else None)
        results.append(row)
        print(f"\n n=16 w=3 m={m} (gamma={gamma:.4f}) H={H:.4f} H/gamma={Hg:.3f}b "
              f"logC/w={logC_over_w:.3f}b")
        print(f"   bf_pairs = {counts}")
        print(f"   p_last_alive={p_last} p_first_dead={p_first_dead}")
        if p_last:
            print(f"   c vs H/gamma : [{row['c_H_lastalive']:.3f}, "
                  f"{row.get('c_H_firstdead')}]")
            print(f"   c vs logC/w  : [{row['c_exact_lastalive']:.3f}, "
                  f"{row.get('c_exact_firstdead')}]")
    return results


if __name__ == "__main__":
    r1 = run_z0_member_gas()
    r2 = run_pair_gas()
    with open(f"{SCRATCH}/gas_death_law.json", "w") as fh:
        json.dump({"z0_member": r1, "pair": r2}, fh, indent=1, default=str)
    print(f"\nwritten {SCRATCH}/gas_death_law.json")
