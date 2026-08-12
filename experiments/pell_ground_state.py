"""The ground state of the accident crystal is a Pell unit.

Observed in prime_energy.py: the three lowest-energy accidental primes are
17, 577, 665857.  Hypothesis: these are H_4, H_8, H_16 -- the half-companion
Pell numbers at DYADIC index -- i.e. the 2-power iterates of the fundamental
unit 1+sqrt2 of Q(sqrt2), the first real quadratic layer of the cyclotomic
tower.  Tests: the index pattern, the doubling recursion H_{2n} = 2H_n^2 - 1,
the level law v2(H_{2^k} - 1) = 2k, the lift law E_{2m}(pad v) = E_m(v),
and the forward prediction for rung u=64.
"""
import math

def isprime(n):
    n = abs(int(n))
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d, r = n-1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def factorint(n):
    n = abs(int(n)); f = {}
    d = 2
    while d*d <= n and d < 5_000_000:
        while n % d == 0: f[d] = f.get(d,0)+1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n,0)+1
    return f


def negmul(a, b, n):
    out = [0]*n
    for i, ai in enumerate(a):
        if not ai: continue
        for j, bj in enumerate(b):
            if not bj: continue
            k = i + j
            if k < n: out[k] += ai*bj
            else:     out[k-n] -= ai*bj
    return out

def tnorm(v):
    cur = list(v); mm = len(cur)
    while mm > 1:
        neg = [(-1)**i*c for i, c in enumerate(cur)]
        pr = negmul(cur, neg, mm)
        cur = [pr[2*i] for i in range(mm//2)]; mm //= 2
    return cur[0]

def v2(n):
    if n == 0: return -1          # H_1 - 1 = 0; guard, do not loop forever
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def energy(v):
    m = len(v); w = sum(1 for x in v if x); N = tnorm(v)
    return (m*math.log(w) - 2*math.log(abs(N)))/m, w, N

print("="*74)
print("1. THE HALF-COMPANION PELL LADDER  H_n + P_n sqrt2 = (1+sqrt2)^n")
print("="*74)
H, P = 1, 1
Hs = {1: 1}
for n in range(2, 33):
    H, P = H + 2*P, H + P
    Hs[n] = H
print(f"  {'n':>3} {'H_n':>16} {'prime?':>7} {'v2(H-1)':>8}  {'H_n^2-2P_n^2'}")
for n in [1, 2, 3, 4, 5, 6, 7, 8, 16, 32]:
    h = Hs[n]
    print(f"  {n:>3} {h:>16} {str(isprime(h)):>7} {v2(h-1):>8}")

print("\n  dyadic indices only (the fold orbit of the fundamental unit):")
print(f"  {'k':>2} {'2^k':>4} {'H_{2^k}':>16} {'prime?':>7} {'v2(H-1)':>8} {'= 2k?':>6}")
for k in range(1, 6):
    n = 2**k
    h = Hs[n]
    print(f"  {k:>2} {n:>4} {h:>16} {str(isprime(h)):>7} {v2(h-1):>8} {str(v2(h-1)==2*k):>6}")

print("\n  doubling recursion  H_{2n} = 2 H_n^2 - 1:")
for k in range(1, 5):
    n = 2**k
    print(f"    2*H_{n}^2 - 1 = {2*Hs[n]**2 - 1:>16}   H_{2*n} = {Hs[2*n]:>16}   "
          f"{'OK' if 2*Hs[n]**2-1 == Hs[2*n] else 'MISMATCH'}")

print("\n" + "="*74)
print("2. THE GROUND-STATE VECTORS  (lowest energy, per rung)")
print("="*74)

def ground(m, wmax, keep=8):
    """exhaustive over canonical v_0=1, weight<=wmax; return lowest-E vectors.
    Keeps only the running best `keep` so the sweep stays O(1) in memory."""
    best = []
    v = [0]*m; v[0] = 1
    def push(E, ww, N):
        if E <= 1e-12: return                     # drop the trivial flat ones
        if len(best) < keep or E < best[-1][0]:
            best.append((E, tuple(v), ww, N))
            best.sort()
            del best[keep:]
    def rec(pos, w):
        push(*energy(v))
        if pos == m or w == wmax: return
        for nxt in range(pos, m):
            for s in (1, -1):
                v[nxt] = s
                rec(nxt+1, w+1)
            v[nxt] = 0
    rec(1, 1)
    return best

for m, wmax in ((8, 8), (16, 6)):
    print(f"\n  m={m} (u={2*m}):")
    for E, v, w, N in ground(m, wmax)[:4]:
        f = factorint(abs(N))
        supp = [i for i, x in enumerate(v) if x]
        sgn = [v[i] for i in supp]
        print(f"    E={E:.6f}  w={w}  N={N}  = {dict(f)}")
        print(f"       support={supp} signs={sgn}")

print("\n" + "="*74)
print("3. THE LIFT LAW.  The correct lift is DILATION v(x) -> v(x^2), not")
print("   zero-padding.  Dilation squares the norm, fixes the weight, and")
print("   therefore preserves the energy exactly.  Both maps are tested.")
print("="*74)

def dilate(v):
    out = [0]*(2*len(v))
    for i, x in enumerate(v): out[2*i] = x
    return out

def pad(v):
    return list(v) + [0]*len(v)

tests = [(1,0,1,1,0,1,1,0), (1,1,0,1,0,0,1,1), (1,0,0,1,1,1,0,1),
         (1,1,-1,1,1,0,0,-1)]
for name, lift in (("DILATION v(x^2)", dilate), ("zero-pad", pad)):
    print(f"\n  lift = {name}")
    print(f"  {'v (m=8)':>26} {'N_8':>10} {'N_16':>16} {'N_8^2':>16} "
          f"{'E_8':>9} {'E_16':>9}")
    for t in tests:
        E8, w8, N8 = energy(list(t))
        E16, w16, N16 = energy(lift(list(t)))
        ok = "OK" if N16 == N8*N8 and abs(E8-E16) < 1e-12 else "MISMATCH"
        print(f"  {str(t):>26} {N8:>10} {N16:>16} {N8*N8:>16} "
              f"{E8:>9.6f} {E16:>9.6f}  {ok}")

print("\n" + "="*74)
print("3b. THE NEW-PRIME PARTNER at rung u=32: the census found a weight-6")
print("    state with N = 2*H_16 = 2*665857, degenerate with the dilated")
print("    577-state at N = (2*H_8)^2.  They differ by exactly 2, which is")
print("    the doubling recursion 2H_16 = (2H_8)^2 - 2.  Locate it.")
print("="*74)
target = 2*Hs[16]
print(f"  target N = 2*H_16 = {target}")
print(f"  dilated  N = (2*H_8)^2 = {(2*Hs[8])**2}   difference = "
      f"{(2*Hs[8])**2 - target}")
found = []
v = [0]*16; v[0] = 1
def scan(pos, w):
    if abs(tnorm(v)) == target: found.append(tuple(v))
    if pos == 16 or w == 6: return
    for nxt in range(pos, 16):
        for s in (1, -1):
            v[nxt] = s
            scan(nxt+1, w+1)
        v[nxt] = 0
scan(1, 1)
print(f"  weight<=6 canonical vectors at m=16 with |N| = 2*H_16: {len(found)}")
for f in found[:6]:
    supp = [i for i, x in enumerate(f) if x]
    E, w, N = energy(list(f))
    print(f"    support={supp} signs={[f[i] for i in supp]}  E={E:.8f}")
if found:
    print("\n  is any of them a dilation (all-even support)?  ",
          any(all(i % 2 == 0 for i, x in enumerate(f) if x) for f in found))

print("\n" + "="*74)
print("4. FORWARD PREDICTION for rung u=64 (m=32)")
print("="*74)
h32 = Hs[32]
print(f"  H_32 = 2*H_16^2 - 1 = {h32}")
print(f"  prime? {isprime(h32)}")
if not isprime(h32):
    print(f"  factorization: {factorint(h32)}")
print(f"  v2(H_32 - 1) = {v2(h32-1)}   (level law predicts 2k = 10)")
print(f"  H_32 = 1 mod 64 ? {h32 % 64 == 1}   -> split at rung u=64: "
      f"{'YES' if h32 % 64 == 1 else 'NO'}")

# does the m=8 ground state, lifted twice, still sit at the same energy,
# and what does the m=32 ground-state norm look like?
print("\n  the m=8 ground state lifted to m=32:")
g8 = ground(8, 8)[0]
v32 = list(g8[1]) + [0]*24
E32, w32, N32 = energy(v32)
print(f"    v={g8[1]}  ->  E_32={E32:.6f}  (E_8={g8[0]:.6f})  N_32={N32}")
print(f"    N_32 == N_8^4 ? {N32 == g8[3]**4}")
print(f"    factorization of N_32: {factorint(abs(N32))}")
