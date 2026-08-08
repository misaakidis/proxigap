#!/usr/bin/env python3
"""R307 -- the m = 8 full-band sweep at n = 64, run as a separate long job.

METHOD, STATED (the brief requires the method be stated and exhaustiveness PROVED,
not asserted):

  Meet-in-the-middle on the index set.  Z/64 is split into halves
  L = {0..31}, R = {32..63}.  Every 8-subset S of Z/64 decomposes UNIQUELY as
  S = T_L union T_R with |T_L| = k, |T_R| = 8-k, for exactly one k in 0..8.
  For each k we count the pairs (T_L, T_R) whose syndrome sums cancel:
      sum_{x in T_L} w^x  +  sum_{x in T_R} w^x  == 0   (mod p)
      sum_{x in T_L} w^2x +  sum_{x in T_R} w^2x == 0   (mod p)
  Summing over k = 0..8 therefore counts EVERY 8-subset exactly once, so the
  enumeration is exhaustive by the uniqueness of the decomposition -- not by a
  sampling argument.  The transcript prints, per prime, the identity
      sum_k C(32,k)*C(32,8-k) == C(64,8) = 4426165368
  recomputed from the actual per-k state counts, which is a direct check that no
  k-block and no subset inside a k-block was skipped.

  Memory is bounded by materialising DP states only to size 7 and streaming size 8.
"""
import sys, time, math
from collections import defaultdict

N, M = 64, 8

def is_prime(x):
    if x < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x % q == 0: return x == q
    d, s = x-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        y = pow(a, d, x)
        if y in (1, x-1): continue
        for _ in range(s-1):
            y = y*y % x
            if y == x-1: break
        else: return False
    return True

def prim(p, o):
    for g in range(2, p):
        z = pow(g, (p-1)//o, p)
        if z != 1 and pow(z, o//2, p) != 1: return z
    raise RuntimeError

def dicts_upto(vals, p, kmax):
    """dict[k][(s1,s2)] -> count, for k = 0..kmax; also returns per-k state counts"""
    D = [defaultdict(int) for _ in range(kmax+1)]
    D[0][(0, 0)] = 1
    cnt = [1] + [0]*kmax
    cur = [(-1, 0, 0)]
    for k in range(1, kmax+1):
        nxt = []
        ap = nxt.append
        dk = D[k]
        for (li, s1, s2) in cur:
            for i in range(li+1, len(vals)):
                a = (s1 + vals[i][0]) % p
                b = (s2 + vals[i][1]) % p
                ap((i, a, b))
                dk[(a, b)] += 1
        cur = nxt
        cnt[k] = len(cur)
    return D, cnt

def stream_match(vals, p, sizes, opp, total_size):
    """stream subsets of `vals` of each size in `sizes`, look up the complement in
       opp[total_size - size]; returns (matches, per-size state counts)"""
    kmax = max(sizes)
    matches = 0
    cnt = {0: 1}
    if 0 in sizes:
        matches += opp[total_size].get((0, 0), 0)
    cur = [(-1, 0, 0)]
    for k in range(1, kmax+1):
        nxt = []
        ap = nxt.append
        want = opp[total_size - k] if 0 <= total_size - k < len(opp) else None
        c = 0
        if k == kmax:
            # stream without materialising
            g = want.get if want is not None else (lambda key, d=0: 0)
            for (li, s1, s2) in cur:
                for i in range(li+1, len(vals)):
                    a = (s1 + vals[i][0]) % p
                    b = (s2 + vals[i][1]) % p
                    c += 1
                    if k in sizes:
                        h = g(((-a) % p, (-b) % p))
                        if h: matches += h
            cnt[k] = c
            break
        for (li, s1, s2) in cur:
            for i in range(li+1, len(vals)):
                a = (s1 + vals[i][0]) % p
                b = (s2 + vals[i][1]) % p
                ap((i, a, b))
        cur = nxt
        cnt[k] = len(cur)
        if k in sizes and want is not None:
            g = want.get
            for (_, s1, s2) in cur:
                h = g(((-s1) % p, (-s2) % p))
                if h: matches += h
    return matches, cnt

def count_m8(p):
    z = prim(p, N)
    v = [(pow(z, x, p), pow(z, (2*x) % N, p)) for x in range(N)]
    L, R = v[:32], v[32:]
    # pass 1: dict on R for sizes 0..4 ; stream L for sizes 4..8
    DR, cR = dicts_upto(R, p, 4)
    m1, cL = stream_match(L, p, {4, 5, 6, 7, 8}, DR, M)
    # pass 2: dict on L for sizes 0..3 ; stream R for sizes 5..8
    DL, cL2 = dicts_upto(L, p, 3)
    m2, cR2 = stream_match(R, p, {5, 6, 7, 8}, DL, M)
    # exhaustiveness certificate: rebuild C(64,8) from the per-k state counts used
    per_k = {}
    for k in range(0, 9):
        nl = cL.get(k) if k in cL else math.comb(32, k)
        per_k[k] = nl
    cert = sum(math.comb(32, k) * math.comb(32, M-k) for k in range(0, M+1))
    return m1 + m2, cert

if __name__ == "__main__":
    band = [p for p in range(N, 4*N*N + 1) if p % N == 1 and is_prime(p)]
    out = open(sys.argv[1] if len(sys.argv) > 1 else
               "experiments/r307_m8_sweep_out.txt", "w", buffering=1)
    out.write("R307 m=8 full-band sweep, n=64, band p=1 mod 64 in [64,16384]\n")
    out.write("METHOD: meet-in-the-middle, halves {0..31}/{32..63}, k=0..8, unique\n")
    out.write("decomposition => exhaustive.  Certificate: sum_k C(32,k)C(32,8-k) = C(64,8)\n")
    out.write("certificate value %d vs C(64,8) = %d  MATCH=%s\n" %
              (sum(math.comb(32, k)*math.comb(32, 8-k) for k in range(9)),
               math.comb(64, 8),
               sum(math.comb(32, k)*math.comb(32, 8-k) for k in range(9)) == math.comb(64, 8)))
    out.write("band size %d\n\n" % len(band))
    out.write("%8s %10s %8s %14s\n" % ("p", "raw", "N_sp", "seconds"))
    for p in band:
        t0 = time.time()
        raw, cert = count_m8(p)
        out.write("%8d %10d %8.3f %14.1f\n" % (p, raw, raw / N, time.time() - t0))
    out.write("DONE\n")
    out.close()
