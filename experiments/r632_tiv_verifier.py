#!/usr/bin/env python3
"""R632 -- THE PER-PRIME TIV VERIFIER, at the arena rank settled in R631.

R631 settled that the per-prime side cannot be made a theorem by the norm route at any field
size, and is what B140 already called it: a PER-INSTANCE DECISION.  This is that decision
procedure.  For a named prime p with N* | p-1 it asks

    does a nonzero ternary c in {-1,0,1}^L satisfy  sum_{i<L} c_i g^i = 0 (mod p) ?
    (g of order N* = 2L in F_p^*;  arena N* = 256, L = 128 at the menu row)

in three layers, in order of strength:

  L1  UNCONDITIONAL CERTIFICATES (exact, instant) -- R630 sections 3 and 4:
        log2 p > (L/2) log2 L      => PROVED FREE
        2^L > p                    => TIV EXISTS   (pigeonhole on the binary cube)
        w^(L/2) < p                => no TIV of weight <= w
  L2  WITNESS SEARCH (a found vector is a PROOF; exactly re-verified):
        (a) birthday collision on binary vectors      -- decisive for small p
        (b) LLL on random coordinate subsets          -- for medium p
  L3  HANDOFF: emit the exact lattice basis for an external BKZ/G6K run.

EXIT CODES  0 = proved TIV-free   1 = TIV exists (witness printed when found)
            2 = invalid input     3 = undecided at this effort

FENCE.  A run that finds nothing is EVIDENCE, NOT A CERTIFICATE: exact l-infinity SVP at
rank 128 is out of reach (R630 section 6, Door 2).  And a TIV existing does NOT break safety --
B150(iv)'s dichotomy says the FAILING DIFFERENCE must be a TIV, not that every TIV is one; what
a TIV kills is the blanket certificate.
"""
import argparse, math, random, sys

MENU = {
    'babybear':   (2**31 - 2**27 + 1,  'BabyBear 2^31-2^27+1'),
    'koalabear':  (2**31 - 2**24 + 1,  'KoalaBear 2^31-2^24+1'),
    'mersenne31': (2**31 - 1,          'Mersenne31 2^31-1'),
    'goldilocks': (2**64 - 2**32 + 1,  'Goldilocks 2^64-2^32+1'),
    'stark252':   (2**251 + 17*2**192 + 1, 'Stark252'),
    'bn254':      (21888242871839275222246405745257275088548364400416034343698204186575808495617, 'BN254 (Fr)'),
    'bls12-381':  (52435875175126190479447740508185965837690552500527637822603658699938581184513, 'BLS12-381 (Fr)'),
}

# ---------------------------------------------------------------- preconditions
def find_generator(p, N, rng):
    """g in F_p^* of exact order N (N a power of two dividing p-1)."""
    if (p - 1) % N: return None
    e = (p - 1) // N
    for _ in range(200):
        h = rng.randrange(2, p - 1)
        g = pow(h, e, p)
        if g != 1 and pow(g, N // 2, p) != 1:
            return g
    return None

# ---------------------------------------------------------------- L1
def unconditional(p, L):
    K = math.log2(p)
    cert_bits = (L / 2) * math.log2(L)
    out = {'log2p': K, 'cert_needs': cert_bits,
           'proved_free': K > cert_bits,
           'tiv_forced': K < L,
           'heuristic_log2_count': L * math.log2(3) - K}
    w = 1                                        # largest w with w^{L/2} < p
    while (L / 2) * math.log2(w + 1) < K: w += 1
    out['weight_floor'] = w                      # no TIV of weight <= w
    return out

# ---------------------------------------------------------------- exact check
def check(c, powers, p):
    if all(t == 0 for t in c): return False
    if any(t not in (-1, 0, 1) for t in c): return False
    return sum(t * a for t, a in zip(c, powers)) % p == 0

# ---------------------------------------------------------------- L2a birthday
def birthday(powers, p, samples, rng):
    """Two binary vectors with equal sum mod p; their difference is a TIV."""
    L = len(powers); seen = {}
    for _ in range(samples):
        mask = rng.getrandbits(L)
        s = 0
        for i in range(L):
            if (mask >> i) & 1: s += powers[i]
        s %= p
        prev = seen.get(s)
        if prev is not None and prev != mask:
            c = [((mask >> i) & 1) - ((prev >> i) & 1) for i in range(L)]
            if check(c, powers, p): return c
        seen[s] = mask
    return None

# ---------------------------------------------------------------- LLL
def lll(B, delta_num=99, delta_den=100):
    """INTEGRAL LLL (Cohen 2.6.7) -- exact integer arithmetic throughout, so no float
    precision loss on 31..256-bit entries.  Search heuristic only: every candidate is
    re-verified exactly, so this can cost a miss, never a false hit."""
    n = len(B); m = len(B[0])
    B = [row[:] for row in B]
    lam = [[0] * n for _ in range(n)]
    d = [1] * (n + 1)
    for i in range(n):
        for j in range(i + 1):
            u = sum(B[i][t] * B[j][t] for t in range(m))
            for k in range(j):
                u = (d[k + 1] * u - lam[i][k] * lam[j][k]) // d[k]
            if j < i: lam[i][j] = u
            else:
                if u == 0: return B          # dependent rows: give up cleanly
                d[i + 1] = u

    def redi(k, l):
        if 2 * abs(lam[k][l]) > d[l + 1]:
            q = (2 * lam[k][l] + d[l + 1]) // (2 * d[l + 1])   # nearest integer
            Bk = B[k]; Bl = B[l]
            for t in range(m): Bk[t] -= q * Bl[t]
            lam[k][l] -= q * d[l + 1]
            for i in range(l): lam[k][i] -= q * lam[l][i]

    k = 1; steps = 0
    while k < n and steps < 300000:
        steps += 1
        redi(k, k - 1)
        if (delta_den * d[k + 1] * d[k - 1] <
                delta_num * d[k] * d[k] - delta_den * lam[k][k - 1] ** 2):
            lam_ = lam[k][k - 1]
            Bnew = (d[k - 1] * d[k + 1] + lam_ * lam_) // d[k]
            B[k], B[k - 1] = B[k - 1], B[k]
            for j in range(k - 1): lam[k][j], lam[k - 1][j] = lam[k - 1][j], lam[k][j]
            for i in range(k + 1, n):
                t = lam[i][k]
                lam[i][k] = (d[k + 1] * lam[i][k - 1] - lam_ * t) // d[k]
                lam[i][k - 1] = (Bnew * t + lam_ * lam[i][k]) // d[k + 1]
            d[k] = Bnew
            k = max(k - 1, 1)
        else:
            for l in range(k - 2, -1, -1): redi(k, l)
            k += 1
    return B

def kernel_basis(sub_pow, p):
    """rows spanning {c : sum c_i a_i = 0 mod p} for a_i = sub_pow[i]."""
    d = len(sub_pow)
    inv0 = pow(sub_pow[0], -1, p)
    B = [[p] + [0] * (d - 1)]
    for kk in range(1, d):
        row = [(-sub_pow[kk] * inv0) % p] + [0] * (d - 1)
        row[kk] = 1
        B.append(row)
    return B

LAST_REDUCTION = {}

def lattice_search(powers, p, d, tries, rng):
    """LLL on random d-subsets of the coordinates; scan rows and small combinations."""
    L = len(powers); best2 = None; bestinf = None
    for _ in range(tries):
        idx = sorted(rng.sample(range(L), d))
        R = lll(kernel_basis([powers[i] for i in idx], p))
        cands = list(R)
        for a in range(min(6, len(R))):                       # small combinations
            for b in range(a + 1, min(8, len(R))):
                cands.append([x + y for x, y in zip(R[a], R[b])])
                cands.append([x - y for x, y in zip(R[a], R[b])])
        for v in cands:
            if any(v):
                n2 = sum(x * x for x in v); ninf = max(abs(x) for x in v)
                if best2 is None or n2 < best2: best2 = n2
                if bestinf is None or ninf < bestinf: bestinf = ninf
            if all(t in (-1, 0, 1) for t in v) and any(v):
                c = [0] * L
                for j, i in enumerate(idx): c[i] = v[j]
                if check(c, powers, p): return c
    LAST_REDUCTION.update(dim=d, min_norm=math.sqrt(best2) if best2 else None, min_linf=bestinf)
    return None

def report_witness(w, how, L):
    supp = [i for i, t in enumerate(w) if t]
    print(f"    [L2] WITNESS ({how}): weight {len(supp)}")
    print(f"         support {supp if len(supp) <= 20 else supp[:20] + ['...']}")
    print(f"         c = {''.join('0+-'[t] for t in w)}")
    print("    VERDICT: TIV EXISTS (witness verified exactly)")

# ---------------------------------------------------------------- driver
def verify_prime(p, label, L=128, effort=1, seed=0, emit=False):
    N = 2 * L
    rng = random.Random(seed)
    print(f"--- {label}   log2 p = {math.log2(p):.1f}   arena N* = {N}, rank L = {L}")
    if (p - 1) % N:
        print(f"    INVALID: {N} does not divide p-1 (no conductor-{N} domain)"); return 2
    g = find_generator(p, N, rng)
    if g is None:
        print("    INVALID: no element of exact order N*"); return 2
    powers = [pow(g, i, p) for i in range(L)]

    u = unconditional(p, L)
    print(f"    [L1] certificate needs log2 p > {u['cert_needs']:.1f}"
          f"   |  pigeonhole forces below {L}   |  heuristic log2 #TIV = {u['heuristic_log2_count']:+.1f}")
    print(f"    [L1] proved: no TIV of weight <= {u['weight_floor']}")
    if u['proved_free']:
        print("    VERDICT: PROVED TIV-FREE (norm certificate, R630 s.3)"); return 0

    if u['tiv_forced']:
        print("    [L1] pigeonhole: a TIV EXISTS unconditionally (R630 s.4) -- searching for a witness")

    # (b) the real instance: reduce at the full arena rank.  This IS the question.
    w = lattice_search(powers, p, L, tries=max(1, effort), rng=rng)
    if w:
        report_witness(w, 'LLL at full rank L', L); return 1

    # (a) birthday, only where it is cheap
    if p < 2 ** 46:
        samples = min(1 << 22, 4 * math.isqrt(p))
        w = birthday(powers, p, samples, rng)
        if w:
            report_witness(w, f'birthday, {samples} samples', L); return 1

    # (b') sublattices where witnesses are plentiful -- easier to exhibit, same proof value
    for d in (48, 64, 80, 96, 112):
        if d >= L: continue
        if d * math.log2(3) < math.log2(p) + 4: continue        # no solution expected there
        w = lattice_search(powers, p, d, tries=max(1, effort), rng=rng)
        if w:
            report_witness(w, f'LLL on a {d}-coordinate sublattice', L); return 1

    if u['tiv_forced']:
        print("    VERDICT: TIV EXISTS (pigeonhole); no witness found at this effort"); return 1
    gh = math.sqrt(L / (2 * math.pi * math.e)) * p ** (1.0 / L)
    if LAST_REDUCTION.get('min_norm'):
        print(f"    [L2] full-rank LLL found nothing ternary; shortest vector seen"
              f" |v| = {LAST_REDUCTION['min_norm']:.1f} (|v|_inf = {LAST_REDUCTION['min_linf']}),"
              f" against a ternary bound sqrt(L) = {math.sqrt(L):.1f} and Gaussian lambda_1 ~ {gh:.1f}")
        print(f"          -> LLL quality {LAST_REDUCTION['min_norm']/gh:.1f}x the heuristic;"
              f" {'in' if LAST_REDUCTION['min_norm'] <= math.sqrt(L) else 'NOT in'} the regime where a"
              f" ternary vector would have been seen")
    # what reduction quality would actually decide it
    delta0 = (math.sqrt(L) / p ** (1.0 / L)) ** (1.0 / L)
    TABLE = [(1.0219, 'LLL'), (1.0128, 'BKZ-20'), (1.0109, 'BKZ-28'), (1.0094, 'BKZ-40'),
             (1.0083, 'BKZ-60'), (1.0075, 'BKZ-85')]
    need = next((nm for dd, nm in TABLE if dd <= delta0), 'BKZ-100+')
    print(f"    [L3] to decide: a reduction reaching root-Hermite delta_0 <= {delta0:.5f}"
          f" at rank {L} -- about {need}. That is a routine fpylll/g6k run.")
    print(f"    VERDICT: UNDECIDED at this effort. Heuristic says free by"
          f" {-u['heuristic_log2_count']:.1f} bits; density {L*math.log2(3)/math.log2(p):.4f}"
          f" < 0.9408 so the instance is low-density -- hand it to BKZ/G6K.")
    if emit:
        B = kernel_basis(powers, p)
        fn = f"tiv_basis_{label.split()[0].lower()}_L{L}.txt"
        with open(fn, 'w') as f:
            f.write(f"# TIV lattice, {label}, p = {p}, g = {g}, rank {L}; rows span the kernel\n")
            for row in B: f.write(' '.join(map(str, row)) + '\n')
        print(f"    [L3] basis written to {fn} ({L}x{L}, det = p) -- reduce and look for an l-inf <= 1 vector")
    return 3

def main():
    ap = argparse.ArgumentParser(description="per-prime TIV verifier at the arena rank (R631)")
    ap.add_argument('--prime', choices=sorted(MENU), help='named deployed prime')
    ap.add_argument('--p', type=int, help='explicit prime')
    ap.add_argument('--all', action='store_true', help='run the whole deployed menu')
    ap.add_argument('--rank', type=int, default=128, help='arena rank L (default 128 = the menu row)')
    ap.add_argument('--effort', type=int, default=1, help='search effort (1..3)')
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--emit-basis', action='store_true', help='write the lattice for an external tool')
    a = ap.parse_args()
    if a.all:
        codes = []
        for k in sorted(MENU):
            p, lab = MENU[k]
            codes.append(verify_prime(p, lab, a.rank, a.effort, a.seed, a.emit_basis))
        print(f"\nsummary: {codes.count(0)} proved free, {codes.count(1)} TIV exists,"
              f" {codes.count(3)} undecided, {codes.count(2)} invalid")
        return 0
    if a.prime: p, lab = MENU[a.prime]
    elif a.p:   p, lab = a.p, f"p = {a.p}"
    else:       ap.error('need --prime, --p or --all')
    return verify_prime(p, lab, a.rank, a.effort, a.seed, a.emit_basis)

if __name__ == '__main__':
    sys.exit(main())
