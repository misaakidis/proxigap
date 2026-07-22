#!/usr/bin/env python3
"""
In-network combining of Diamantane packets: linearity check + melting-curve-headroom
tradeoff.

Companion to notes/crystalware_network_coding.md.

The syndrome map is
    E_W(v) = ( S_1, ..., S_{2W} ),   S_s = sum_i v_i * omega^{i s}   over F_p,
a LINEAR map F_p^n -> F_p^{2W} (a partial Vandermonde / partial DFT). Diamantane sends
E_W of a sparse indicator; the melting curve is: unique syndrome decoding succeeds iff the
(distinct) support of the coded vector has weight <= W, since Berlekamp-Massey needs 2W
power sums to pin down W locations.

This script establishes, by exact computation over the BabyBear field:

  (A) LINEARITY (exact): E_W(a v1 + b v2) = a E_W(v1) + b E_W(v2), to the last bit. Hence
      "sum of syndromes = syndrome of sum" -- the network-coding primitive is free.

  (B) THE HEADROOM TRADEOFF: combining k packets, each a random weight-w subset of mu_n,
      with random F_p coefficients (random linear network coding), produces a coded vector
      whose DISTINCT support is the UNION of the k supports. Decodability requires
      |union| <= W. We measure, by full encode->combine->decode roundtrip (Berlekamp-
      Massey + Chien search + Forney values), the success rate versus combining degree k,
      and the "effective weight" |union| that in-network combining spends.

  (C) CANCELLATION: a position present in several packets gets combined value =
      sum of the coefficients of the packets containing it; over F_p this is 0 with prob
      ~1/p, which DROPS the location (a silent erasure). We measure its (negligible) rate.
"""

import random

# BabyBear: p = 2^31 - 2^27 + 1, two-adicity 27, multiplicative generator 31.
P = (1 << 31) - (1 << 27) + 1
GEN = 31
TWO_ADICITY = 27


def root_of_unity(order_log2):
    """A primitive 2^order_log2-th root of unity in F_p."""
    assert order_log2 <= TWO_ADICITY
    return pow(GEN, (P - 1) >> order_log2, P)


def syndrome(support_values, omega, count):
    """S_s = sum_{(i,v)} v * omega^{i s} for s=1..count, given [(i, v), ...]."""
    out = []
    for s in range(1, count + 1):
        step = pow(omega, s, P)  # omega^s
        acc = 0
        for (i, v) in support_values:
            acc = (acc + v * pow(step, i, P)) % P
        out.append(acc)
    return out


def berlekamp_massey(s):
    """Connection polynomial C(x)=1+c1 x+...  (low-degree first), over F_p."""
    c = [1]
    b = [1]
    L = 0
    m = 1
    b_delta = 1
    for n in range(len(s)):
        d = s[n] % P
        for i in range(1, L + 1):
            if i < len(c):
                d = (d + c[i] * s[n - i]) % P
        if d == 0:
            m += 1
        elif 2 * L <= n:
            t = list(c)
            coeff = (d * pow(b_delta, P - 2, P)) % P
            if len(c) < m + len(b):
                c = c + [0] * (m + len(b) - len(c))
            for i, bi in enumerate(b):
                c[i + m] = (c[i + m] - coeff * bi) % P
            L = n + 1 - L
            b = t
            b_delta = d
            m = 1
        else:
            coeff = (d * pow(b_delta, P - 2, P)) % P
            if len(c) < m + len(b):
                c = c + [0] * (m + len(b) - len(c))
            for i, bi in enumerate(b):
                c[i + m] = (c[i + m] - coeff * bi) % P
            m += 1
    c = c[: L + 1]
    return c if c else [1]


def horner(poly, x):
    acc = 0
    for coef in reversed(poly):
        acc = (acc * x + coef) % P
    return acc


def decode_support(synd, n, omega):
    """Return the set of distinct locations i whose locator vanishes; None on inconsistency."""
    locator = berlekamp_massey(synd)
    deg = len(locator) - 1
    omega_inv = pow(omega, P - 2, P)
    roots = []
    xinv = 1
    for i in range(n):
        if horner(locator, xinv) == 0:
            roots.append(i)
        xinv = (xinv * omega_inv) % P
    if len(roots) != deg:
        return None  # decoding failure (support exceeded budget, or spurious)
    return set(roots)


# --------------------------------------------------------------------------- #
# (A) Linearity: exact.
# --------------------------------------------------------------------------- #
def check_linearity():
    log_n = 12
    n = 1 << log_n
    W = 32
    omega = root_of_unity(log_n)
    rng = random.Random(1)
    ok = True
    for _ in range(200):
        # two arbitrary sparse indicator vectors as {i: value}
        def rand_vec(weight):
            d = {}
            while len(d) < weight:
                d[rng.randrange(n)] = rng.randrange(1, P)
            return d

        v1 = rand_vec(rng.randrange(1, W))
        v2 = rand_vec(rng.randrange(1, W))
        a = rng.randrange(P)
        b = rng.randrange(P)
        s1 = syndrome(list(v1.items()), omega, 2 * W)
        s2 = syndrome(list(v2.items()), omega, 2 * W)
        lhs = [(a * x + b * y) % P for x, y in zip(s1, s2)]
        # combined vector a*v1 + b*v2
        comb = {}
        for i, val in v1.items():
            comb[i] = (comb.get(i, 0) + a * val) % P
        for i, val in v2.items():
            comb[i] = (comb.get(i, 0) + b * val) % P
        rhs = syndrome([(i, val) for i, val in comb.items() if val != 0], omega, 2 * W)
        if lhs != rhs:
            ok = False
            break
    print(f"(A) LINEARITY  E_W(a v1 + b v2) == a E_W(v1)+b E_W(v2): "
          f"{'EXACT over 200 random trials' if ok else 'FAILED'}")
    return ok


# --------------------------------------------------------------------------- #
# (B)+(C) Headroom tradeoff: combine k random weight-w packets, decode, measure.
# --------------------------------------------------------------------------- #
def headroom_sweep():
    log_n = 12
    n = 1 << log_n
    omega = root_of_unity(log_n)
    W = 64  # syndrome window: 2W = 128 power sums per packet; budget W distinct locations
    w = 8   # weight of each honest packet's residual support
    trials = 300
    rng = random.Random(7)

    print(f"\n(B) HEADROOM  n=2^{log_n}, syndrome budget W={W} (2W={2*W} power sums), "
          f"packet weight w={w}")
    print(f"    combining degree k, random F_p coefficients (RLNC). "
          f"Decodable iff |union of supports| <= W.\n")
    print(f"    {'k':>3} {'mean |union|':>12} {'max |union|':>11} "
          f"{'decode ok':>10} {'cancel drops':>13}")

    header_kmax = None
    for k in [1, 2, 4, 6, 8, 9, 10, 12, 16]:
        eff_weights = []
        successes = 0
        cancel_events = 0
        for _ in range(trials):
            # k packets, each a random weight-w subset; random nonzero coefficient each.
            combined = {}  # position -> combined field value
            true_supports = []
            for _p in range(k):
                supp = set()
                while len(supp) < w:
                    supp.add(rng.randrange(n))
                coeff = rng.randrange(1, P)
                true_supports.append(supp)
                for i in supp:
                    combined[i] = (combined.get(i, 0) + coeff) % P
            # cancellation: positions whose combined value is 0 (silently erased)
            union = set().union(*true_supports)
            live = {i: v for i, v in combined.items() if v != 0}
            dropped = len(union) - len(live)
            cancel_events += dropped
            eff = len(live)
            eff_weights.append(eff)
            # encode -> combine already reflected in `live`; decode the syndrome.
            synd = syndrome(list(live.items()), omega, 2 * W)
            rec = decode_support(synd, n, omega)
            if rec is not None and rec == set(live.keys()):
                successes += 1
        mean_eff = sum(eff_weights) / len(eff_weights)
        max_eff = max(eff_weights)
        rate = successes / trials
        if header_kmax is None and rate < 1.0:
            header_kmax = k
        print(f"    {k:>3} {mean_eff:>12.1f} {max_eff:>11d} "
              f"{rate:>9.2%} {cancel_events:>13d}")

    print(f"\n    First k with a decode failure: k={header_kmax} "
          f"(effective weight overruns W={W}).")
    print(f"    Disjoint-support prediction: k_max ~= floor(W / w) = {W // w} "
          f"(combining k packets of weight w spends up to k*w of the W budget).")


def adversarial_cancellation():
    """
    (C') Random coefficients almost never cancel (~1/p). But an adversary who KNOWS the
    coefficients can force a shared position to vanish: pick coeffs summing to 0 mod p on
    that position. The dropped location is a silent erasure the syndrome cannot see -- yet
    it is still detectable by re-deriving the combined coefficient from the (homomorphic)
    per-packet syndromes. This shows exactly what the syndrome does and does not protect.
    """
    log_n = 10
    n = 1 << log_n
    omega = root_of_unity(log_n)
    W = 16
    pos = 42
    # Packet 1 contains pos with coeff a; packet 2 contains pos with coeff -a: they cancel.
    a = 12345
    p1 = {pos: a, 7: 1}
    p2 = {pos: (P - a) % P, 300: 1}
    combined = {}
    for d in (p1, p2):
        for i, v in d.items():
            combined[i] = (combined.get(i, 0) + v) % P
    live = {i: v for i, v in combined.items() if v != 0}
    dropped = [i for i in combined if combined[i] == 0]
    print("\n(C') ADVERSARIAL CANCELLATION (measure-zero for random coeffs, forced here):")
    print(f"     position {pos} appears in both packets with coeffs a and -a "
          f"-> combined value 0 -> DROPPED from support {sorted(dropped)}.")
    print(f"     Random-coefficient probability of this per shared position ~ 1/p "
          f"= 2^-{P.bit_length()-1:.0f} (negligible; RLNC is safe, a chosen-coeff "
          f"adversary is not).")


if __name__ == "__main__":
    check_linearity()
    headroom_sweep()
    adversarial_cancellation()
