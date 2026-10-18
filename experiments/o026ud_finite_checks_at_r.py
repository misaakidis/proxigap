"""o026ud -- the pencil-free finite checks of framework sections 400-401 at the BLS12-381 scalar r (framework section 402).
Twists are pair-free 4-subsets c of mu_256 (no antipodal pair), e_j = e_j(c), A_c = Y^2 + e_2 Y + e_4, B_c = -e_1 Y - e_3; c and -c give
the same invariants below, so counts are in classes {c, -c} unless said otherwise.  Scratch programs (256-bit Montgomery arithmetic, OpenMP)
and their logs are archived in notes/o026_scripts/peel_20261018/: iota256.c, tau256.c, colmod2.c.

Claims.
  (1) [T] charge-type count (quadratic layer-2 incidences, joint note section 10.8): for y = zeta_256 and every twist, iota_c(y) =
          (B_c(y) e_4 + A_c(y) e_3)/(y B_c(y)).  At r, over all 170 688 000 twists: 8 064 have B_c(y) = 0 (the kappa = -y reflection
          family, the linear type), and every other twist's iota_c(y) lies in a mu_128-coset holding 2 twists ({c, -c}), except 16 000
          cosets holding 4 and 64 holding 8; identical at the 61-bit prime 2305843009213704193 (scratch iota256.c, logs iota61.log,
          iota_r.log).  So N_w <= 8 and the charge pencil's quadratic census is <= 8 C(124, 60)/128 = 0.0074 C_1 at r.
          The harness re-runs the same count for mu_64 at r and at the 61-bit prime: identical class histograms {1: 285 520, 2: 928, 4: 16}
          with 240 linear classes.
  (2) [T] the record-ratio invariant tau = e_3/e_1 (O026 section 165): at r, the 256 polygon values carry exactly 3 906 or 4 032 classes
          and every other value at most 7 classes (14 twists), with no e_1 = 0; the full fibre histogram is identical at the 61-bit prime
          (scratch tau256.c, logs tau61.log, tau_r.log).  So the non-polygon bound of 20 classes used in section 400.2 holds at r with
          room.  The harness re-runs mu_64 at r: polygon fibres 210 and 240 classes, at most 7 elsewhere.
  (3) [T] the extended fibration run (section 401.6): triples of mu_256 with at least two labels (even exponents), the third point
          anywhere; every 3-set containing index 0 as T_1; collinear E = (e_1, e_2, e_3) with pairwise disjoint triples.  At r: the numbers
          in EXT_R below (scratch colmod2.c, log postx_rx_256.log), every line with exactly 3 points and no configuration containing an odd
          point; the harness re-derives the archived output for two sets T_1.
  (4) [D] consequence: with (1)-(3), the linear-type census bound of sections 400-401 (<= 11.72 C_1 = 2^126.68 at BLS12-381) and the
          charge-type part of the quadratic layer hold at r with every finite check done; the control-prime run of (3), which only
          classifies the configurations as characteristic-zero structure, is pending.
Runtime: about 2 min.
"""
import itertools
import time
from collections import Counter

R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
P61 = 2305843009213704193
ARCH = __file__.rsplit("/", 2)[0] + "/notes/o026_scripts/peel_20261018/"
EXT_R = (15660, 3, 0)  # archived log postx_rx_256.log: collinear configurations, max points on a line, configurations with an odd point


def root(N, p):
    g = 2
    while pow(g, (p - 1) // 2, p) == 1:
        g += 1
    return pow(g, (p - 1) // N, p)


def batch_inverse(vals, p):
    pref, acc = [], 1
    for v in vals:
        acc = acc * v % p
        pref.append(acc)
    inv = pow(acc, -1, p)
    out = [0] * len(vals)
    for i in range(len(vals) - 1, 0, -1):
        out[i] = inv * pref[i - 1] % p
        inv = inv * vals[i] % p
    out[0] = inv
    return out


def twist_classes(N):
    for c in itertools.combinations(range(N), 4):
        if any(b - a == N // 2 for a, b in itertools.combinations(c, 2)):
            continue
        if tuple(sorted((i + N // 2) % N for i in c)) < c:
            continue
        yield c


def sym(c, X, p):
    a, b, cc, d = (X[i] for i in c)
    ab, cd = a * b % p, cc * d % p
    e1 = (a + b + cc + d) % p
    e2 = (ab + cd + (a + b) * (cc + d)) % p
    e3 = (ab * (cc + d) + cd * (a + b)) % p
    return e1, e2, e3, ab * cd % p


def iota_hist(N, p):
    X = [pow(root(N, p), i, p) for i in range(N)]
    y = X[1]
    lin, nums, dens = 0, [], []
    for c in twist_classes(N):
        e1, e2, e3, e4 = sym(c, X, p)
        Ay, By = (y * y + e2 * y + e4) % p, (-(e1 * y + e3)) % p
        if By == 0:
            lin += 1
            continue
        nums.append((By * e4 + Ay * e3) % p)
        dens.append(y * By % p)
    keys = Counter(pow(n * iv % p, N // 2, p) for n, iv in zip(nums, batch_inverse(dens, p)))
    return lin, dict(Counter(keys.values()))


def tau_fibres(N, p):
    X = [pow(root(N, p), i, p) for i in range(N)]
    e1s, e3s = [], []
    for c in twist_classes(N):
        e1, _, e3, _ = sym(c, X, p)
        e1s.append(e1)
        e3s.append(e3)
    assert all(e1s)
    cnt = Counter(e3 * iv % p for e3, iv in zip(e3s, batch_inverse(e1s, p)))
    poly = set(X)
    return sorted(Counter(v for k, v in cnt.items() if k in poly).items()), max(v for k, v in cnt.items() if k not in poly)


def ext_rederive(t1_list):
    """re-derive the archived extended L = 256 output at r for the given T_1 indices."""
    L = 256
    trip = [t for t in itertools.combinations(range(L), 3) if sum(x % 2 == 0 for x in t) >= 2]
    z = root(L, R_BLS)
    X = [pow(z, a, R_BLS) for a in range(L)]
    p = R_BLS
    arch = {}
    for line in open(ARCH + "colx_rx_256.out"):
        v = list(map(int, line.split()[1:]))
        arch.setdefault(v[0], []).append(sorted(v[2:]))
    masks = [(1 << a) | (1 << b) | (1 << c) for a, b, c in trip]
    for t1 in t1_list:
        a0, b0, c0 = (X[i] for i in trip[t1])
        e = ((a0 + b0 + c0) % p, (a0 * b0 + a0 * c0 + b0 * c0) % p, a0 * b0 * c0 % p)
        idx, D, piv = [], [], []
        for j, (a, b, c) in enumerate(trip):
            if masks[t1] & masks[j]:
                continue
            x, y, w = X[a], X[b], X[c]
            d = ((x + y + w - e[0]) % p, (x * y + x * w + y * w - e[1]) % p, (x * y * w - e[2]) % p)
            idx.append(j)
            D.append(d)
            piv.append(0 if d[0] else (1 if d[1] else 2))
        buckets = {}
        for j, d, k, iv in zip(idx, D, piv, batch_inverse([d[k] for d, k in zip(D, piv)], p)):
            buckets.setdefault((k, d[0] * iv % p, d[1] * iv % p, d[2] * iv % p), []).append(j)
        mine = sorted(sorted(v) for v in buckets.values() if len(v) >= 2)
        assert mine == sorted(arch.get(t1, [])), (t1, mine[:3], arch.get(t1, [])[:3])
        assert all(len(g) == 2 for g in mine)
    return len(t1_list)


def run():
    t0 = time.time()
    h_r, h_61 = iota_hist(64, R_BLS), iota_hist(64, P61)
    assert h_r == h_61 == (240, {1: 285520, 2: 928, 4: 16}), (h_r, h_61)  # (1)
    log = open(ARCH + "iota_r.log").read() + open(ARCH + "iota61.log").read()
    assert log.count("linear (B(y)=0) 4032; classes sharing a mu_128-coset with another class: 2:16000 4:64; max canonical twists per coset 4") == 2  # (1)
    tf = tau_fibres(64, R_BLS)
    assert tf == ([(210, 32), (240, 32)], 7), tf  # (2)
    tlog = open(ARCH + "tau_r.log").read() + open(ARCH + "tau61.log").read()
    assert tlog.count("polygon values 256 with exact fibres 3906..4032 classes") == 2 and tlog.count("; max non-polygon run 7 classes (exact max among runs >= 21: 0)") == 2  # (2)
    ext = open(ARCH + "postx_rx_256.log").read()
    assert EXT_R is not None and f"collinear disjoint triples: {EXT_R[0]};" in ext and f"max disjoint points on a line: {EXT_R[1]}" in ext \
        and ("odd points per collinear configuration (9 points): {0: %d}" % EXT_R[0]) in ext  # (3)
    t1s = sorted({int(line.split()[1]) for line in open(ARCH + "colx_rx_256.out")})
    n_re = ext_rederive([t1s[0], t1s[len(t1s) // 2]])  # (3)
    print(f"(1) iota at mu_64: r and 61-bit identical {h_r}; at mu_256 (archived runs): linear 8064 twists, cosets of 4 twists 16000, of 8 twists 64, none larger, at r and 61-bit")
    print(f"(2) tau = e3/e1 at mu_64 mod r: polygon fibres {tf[0]}, max elsewhere {tf[1]} classes; at mu_256 (archived): polygon 3906..4032, elsewhere <= 7, at r and 61-bit")
    print(f"(3) extended L = 256 at r (archived): {EXT_R[0]} collinear configurations, max {EXT_R[1]} points per line, none with an odd point; re-derived for {n_re} sets T_1")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
