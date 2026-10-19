"""Accident rate per split prime p = 1 mod 32 against the resonance of the 32-gon modulo p.
Resonance proxy: w_min(p) = minimal weight of a nonzero ternary vector c in {-1,0,1}^16 with sum c_j w^j = 0 mod p
(w of order 32), i.e. the shortest ternary relation among 32nd roots of unity modulo p (weights 1..4 searched).
Rates: fraction of sampled pair-poor hole sets T whose minor ideal (a = 3, two independent minors, line (x^20,x^18))
has norm divisible by p, against the random-coprimality model 16/p^2; and for the single horizon-type minor (a = 2)
the fraction with p | N(m), against 16/p.
"""
import sys, math, random, itertools
sys.argv = [sys.argv[0]]
exec(open("notes/o026_scripts/fold_clock_20261018/ideal_mass_c32.py").read().split('if __name__ == "__main__":')[0])
rng = random.Random(11)
def is_prime(n):
    if n < 2: return False
    for q in range(2, int(n**0.5)+1):
        if n % q == 0: return False
    return True
primes = [p for p in range(33, 6000, 32) if is_prime(p)]
def root32(p):
    for g in range(2, p):
        w = pow(g, (p-1)//32, p)
        if pow(w, 16, p) == p-1: return w
def wmin(p):
    w = root32(p); pw = [pow(w, j, p) for j in range(16)]
    for wt in range(1, 5):
        for idx in itertools.combinations(range(16), wt):
            for signs in itertools.product((1, -1), repeat=wt-1):
                s = pw[idx[0]] + sum(sg*pw[i] for sg, i in zip(signs, idx[1:]))
                if s % p == 0: return wt
    return 5
W = {p: wmin(p) for p in primes}
def sample_norms(a, alpha, beta, samples):
    h = 16 - a; c = 15 + a; A, B = alpha - c, beta - c
    gs = []
    while len(gs) < samples:
        T = sorted(rng.sample(range(N), h))
        if sum(1 for t in T if (t+16) % N not in T) < a: continue
        E = esym(T)
        def e(k): return E[k] if 0 <= k <= h else [0]*PHI
        mins = [sub(mul(e(A+j), e(B+jp)), mul(e(A+jp), e(B+j))) for j in range(a) for jp in range(j+1, a)]
        if all(not any(m) for m in mins): continue
        g = 0
        for m in mins:
            if any(m): g = math.gcd(g, abs(norm(m)))
        gs.append(g)
    return gs
n2 = 1500; n1 = 1500
G2 = sample_norms(3, 20, 18, n2)
G1 = sample_norms(2, 20, 18, n1)
print(f"{'p':>6} {'wmin':>4} | two minors: seen  random(16n/p^2) | one minor: seen  random(16n/p)")
for p in primes:
    s2 = sum(1 for g in G2 if g % p == 0); s1 = sum(1 for g in G1 if g % p == 0)
    print(f"{p:>6} {W[p]:>4} | {s2:>14} {16*n2/p**2:>14.2f} | {s1:>13} {16*n1/p:>13.2f}")
