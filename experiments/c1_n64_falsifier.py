"""n=64 discriminator, memory-free.

iter_orbit_reps memoizes every orbit rep (~1e9 at n=64) and OOMs, so this samples
(ms,ms2) triple pairs at random instead. Caveat: sampling pairs weights orbits by
size, whereas the corpus's rates are per orbit-rep; most orbits have full size
phi(n)=64/2=32 so the bias is mild, but it is a bias -- recorded, not hidden.

Uses Observation B (this note's [THM]): Nbeta = Res(Phi_{n/2}, f)^2, so fold OK on
`both` is  q | Res(Phi_{n/2}, f)  and the n-level norm of g is never needed. That
halves the determinant work per rep.
"""
import sys, random, statistics, time
from collections import Counter
from pathlib import Path
sys.path.insert(0,'experiments')
from c1_pi_newton import norm as pnorm
from c1_chebotarev_char0_lib import fD_of, double_exponents

n = 64; lo, hi = n*n, 4*n*n
TARGET = int(sys.argv[1]) if len(sys.argv) > 1 else 800
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 17

def odd(m):
    m = abs(m)
    while m and m % 2 == 0: m //= 2
    return m
def isprime(m):
    if m < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if m % p == 0: return m == p
    d = m-1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,m)
        if x in (1,m-1): continue
        for _ in range(r-1):
            x = x*x % m
            if x == m-1: break
        else: return False
    return True
def phi_div(g, n):
    return all(g.get(e,0) == g.get((e+n//2) % n, 0) for e in range(n))

rng = random.Random(SEED); t0 = time.time()
sampled = tot = ge = ok = zero = 0
rats = []; qs = Counter()
while tot < TARGET and time.time()-t0 < 2100:
    sampled += 1
    ms  = tuple(sorted(rng.randrange(n) for _ in range(3)))
    ms2 = tuple(sorted(rng.randrange(n) for _ in range(3)))
    if ms == ms2: continue
    f = fD_of(ms, ms2)
    if not f: continue
    Na = pnorm(f, n)
    if Na == 0: continue
    q = odd(Na)
    if not (q > 1 and isprime(q) and lo <= q <= hi): continue
    g = double_exponents(f, n)
    if not g or phi_div(g, n): continue          # auto2 / fold_char0, not `both`
    Rh = abs(pnorm(f, n//2))                      # Res(Phi_{n/2}, f);  Nbeta = Rh^2
    if Rh == 0: continue                          # fold_char0 in disguise
    tot += 1; qs[q] += 1
    rats.append(Rh/q)
    if Rh >= q: ge += 1
    if Rh % q == 0: ok += 1

mean_inv = sum(c/q for q,c in qs.items())/sum(qs.values())
phi = ge/tot; rate = ok/tot
print(f"n=64  sampled {sampled} pairs -> window-both {tot}   ({time.time()-t0:.0f}s)")
print(f"  distinct window primes seen: {len(qs)}   mean 1/q = {mean_inv:.7f}")
print(f"  |Res(Phi_32,f)|/q : median {statistics.median(rats):.2f}  mean {statistics.mean(rats):.1f}")
print(f"  phi = frac |Res| >= q      : {ge}/{tot} = {phi:.4f}    [pre-registered 0.6-0.8]")
print(f"  RAW fold-OK rate q|Res     : {ok}/{tot} = {rate:.6f}")
print(f"  excess over naive 1/q      : {rate/mean_inv:.1f}x")
print(f"  excess over size-aware     : {rate/(phi*mean_inv):.1f}x")
print()
print(f"  PRE-REGISTERED: clustering -> raw ~0.0035 (~31x);  1/q correct -> raw ~0.000111 (~1x)")
print(f"  n=32 raw rate was 0.003268 -- flat means clustering, 4x drop means 1/q")
