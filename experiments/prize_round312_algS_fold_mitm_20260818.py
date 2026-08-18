"""ALGORITHM S, lever S-2 (the FOLD as a meet-in-the-middle split) -- implemented and run.

The relation lattice is the prime ideal  p-ideal = (p, zeta - alpha)  of  Z[zeta_n],  n = 2h:
      p-ideal = { eps in Z^h : sum_{i<h} eps_i alpha^i = 0  (mod p) }.
Write   D(z) = A(z^2) + z B(z^2),  gamma = alpha^2 of order n/2.  Then the residue splits as
      D(alpha) = A(gamma) + alpha * B(gamma),
so the EVEN and ODD coordinate blocks are ring data one level down the cyclotomic tower, and
"is there a ternary relation?" becomes a collision search between two sets of size 3^(h/2):
      A(gamma)  ==  -alpha * B(gamma)   (mod p).
This is EXHAUSTIVE over all 3^h ternary vectors at cost ~2 * 3^(h/2).

Design scaling of the prize is log2 p ~ n = 2h, so the proved floor p^(2/h) = 16 at EVERY level.
Cross-check levels h=8,16 against round 311's brute-force ground truth (zero relations), then
settle h=32 -- the level at which round 311's exhaustive loop (3^32 = 2^50.7) was hopeless.
"""
import numpy as np, math, sys, time

# ---------- primes, roots ----------
def is_prime(x):
    if x < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x % q == 0: return x == q
    d, r = x-1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        y = pow(a, d, x)
        if y in (1, x-1): continue
        for _ in range(r-1):
            y = y*y % x
            if y == x-1: break
        else: return False
    return True

def find_p_below(n, bits):
    """largest prime = 1 mod n strictly below 2**bits  (keeps p inside uint64 when bits=64)"""
    k = ((1 << bits) - 2) // n
    while True:
        p = k*n + 1
        if is_prime(p): return p
        k -= 1

def find_alpha(p, n):
    g = 2
    while True:
        a = pow(g, (p-1)//n, p)
        if pow(a, n//2, p) != 1:      # exact order n (n a power of two)
            return a
        g += 1

# ---------- uint64 modular addition, wrap-safe for p up to 2^64-1 ----------
def addmod(a, b, p):
    s = a + b                       # wraps mod 2^64
    return np.where((s < a) | (s >= p), s - p, s)

def block_values(consts, p):
    """all 3^m residues  sum_j c_j * consts[j],  c_j in {0,+1,-1}, in base-3 index order."""
    out = np.zeros(1, dtype=np.uint64)
    for c in consts:
        cu  = np.uint64(c % p)
        neg = np.uint64((-c) % p)
        out = np.concatenate([out, addmod(out, cu, p), addmod(out, neg, p)])
    return out

def digits_from_index(idx, m):
    """base-3 digits (lowest first) -> ternary coefficients 0,+1,-1"""
    d = []
    for _ in range(m):
        d.append((0, 1, -1)[idx % 3]); idx //= 3
    return d

def even_indices(target, lo_e, hi_e, p):
    """all base-3 indices of the even side whose residue equals target (rare; regenerates)"""
    out = []
    tg = np.uint64(target)
    for i, v in enumerate(hi_e):
        chunk = addmod(lo_e, v, p)
        for j in np.flatnonzero(chunk == tg):
            out.append(i*len(lo_e) + int(j))
    return out

# ---------- the fold MITM ----------
def fold_mitm(n, p, alpha, verbose=True):
    h = n // 2
    m = h // 2                                        # coords per half
    gamma = pow(alpha, 2, p)
    ev = [pow(gamma, j, p)             for j in range(m)]     # alpha^(2j)
    od = [alpha * pow(gamma, j, p) % p for j in range(m)]      # alpha^(2j+1)

    lo_e = block_values(ev[:m//2], p); hi_e = block_values(ev[m//2:], p)
    lo_o = block_values(od[:m//2], p); hi_o = block_values(od[m//2:], p)

    t0 = time.time()
    # even side, materialised and sorted IN PLACE (3^m entries; no index array -- memory)
    S = np.empty(len(hi_e)*len(lo_e), dtype=np.uint64)
    for i, v in enumerate(hi_e):
        S[i*len(lo_e):(i+1)*len(lo_e)] = addmod(lo_e, v, p)
    S.sort()
    t_build = time.time() - t0

    # odd side, streamed; look for  A(gamma) == -alpha*B(gamma)
    t0 = time.time()
    hits, nprobe = [], 0
    for i, v in enumerate(hi_o):
        t   = addmod(lo_o, v, p)
        tgt = np.where(t == 0, np.uint64(0), np.uint64(p) - t)   # negate mod p
        pos = np.searchsorted(S, tgt)
        pos = np.minimum(pos, len(S)-1)
        eq  = S[pos] == tgt
        nprobe += len(t)
        if eq.any():
            for j in np.flatnonzero(eq):
                b_idx = i*len(lo_o) + int(j)
                # index recovery by regeneration (hits are rare; keeps memory at one array)
                for a_idx in even_indices(int(tgt[j]), lo_e, hi_e, p):
                    hits.append((a_idx, b_idx))
    t_probe = time.time() - t0

    # decode + verify
    rels = []
    for a_idx, b_idx in hits:
        ce = digits_from_index(a_idx, m); co = digits_from_index(b_idx, m)
        eps = [0]*h
        for j in range(m): eps[2*j] = ce[j]; eps[2*j+1] = co[j]
        if any(eps):
            assert sum(e*pow(alpha, i, p) for i, e in enumerate(eps)) % p == 0
            rels.append(eps)
    return dict(h=h, m=m, p=p, alpha=alpha, size=len(S), nprobe=nprobe,
                t_build=t_build, t_probe=t_probe, rels=rels, nhits=len(hits))

if __name__ == "__main__":
    print(f"{'n':>5}{'h':>4}{'log2 p':>9}{'floor p^(2/h)':>15}{'3^h searched':>14}"
          f"{'MITM ops':>12}{'saving':>10}{'hits':>7}{'nontrivial':>12}{'sec':>8}")
    LEVELS = [(16, 65537), (32, 4294967681), (64, None)]
    for n, p_fixed in LEVELS:
        h = n//2
        p = p_fixed if p_fixed else find_p_below(n, n)
        a = find_alpha(p, n)
        r = fold_mitm(n, p, a)
        floor = p**(2.0/h)
        brute = h*math.log2(3.0)
        mitm  = math.log2(2.0*r['size'])
        print(f"{n:>5}{h:>4}{math.log2(p):>9.3f}{floor:>15.3f}{'2^%.1f'%brute:>14}"
              f"{'2^%.1f'%mitm:>12}{'2^%.1f'%(brute-mitm):>10}{r['nhits']:>7}"
              f"{len(r['rels']):>12}{r['t_build']+r['t_probe']:>8.1f}")
        sys.stdout.flush()
        if r['rels']:
            for e in r['rels'][:4]:
                print("      RELATION:", e, " weight", sum(1 for x in e if x))
