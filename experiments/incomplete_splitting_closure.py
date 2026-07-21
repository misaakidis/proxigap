#!/usr/bin/env python3
"""
Incomplete-splitting interpolation: the p-orbit (Frobenius) closure of the window,
and its effect on E_w collision counts, for mu_n <= F_{p^f}, f = ord_n(p).

Charge: quantify THE_ROOT. f=1 (prize) => trivial Frobenius => no closure => rank collapse.
f>=3  => forced closure of {1..w} under j -> p*j mod n grows; effective window w -> ~ (2/3) w f.

This script:
  (A) Constructs F_{3^4}=F_81 with an explicit mu_16 generator; verifies the Frobenius
      forcing S_j(delta)=0 => S_{pj}(delta)=0 on integral delta = 1_M - 1_M'.
  (B) Computes the exact closure size |Ubar| for n=2^v, window {1..w}, multiplier p,
      and the per-level orbit lengths l_s = ord_{2^{v-s}}(p); compares to (2/3)wf.
  (C) Matched collision census n=16: f=4 (p=3, q=81) vs f=1 (p=97, q=97, similar field
      size) vs f=1 (p=17). Counts same-fibre block-free pairs. Isolates the arithmetic.

All finite-field arithmetic is exact (log/antilog tables for F_81; direct ints for F_p).
"""

import itertools
from math import comb

# ---------------------------------------------------------------------------
# F_81 = F_3[t]/(g(t)), g primitive of degree 4 over F_3.
# Encode element sum a_i t^i as integer sum a_i*3^i, a_i in {0,1,2}.
# ---------------------------------------------------------------------------
P = 3
DEG = 4
Q = P**DEG  # 81

def poly_to_int(c):
    v = 0
    for i, a in enumerate(c):
        v += (a % P) * (P**i)
    return v

def int_to_poly(v):
    c = []
    for _ in range(DEG):
        c.append(v % P)
        v //= P
    return c

def poly_mul_modg(a, b, g):
    # a,b lists len DEG, g list len DEG+1 (monic). Return product mod g as len DEG.
    res = [0]*(2*DEG)
    for i in range(DEG):
        if a[i]:
            for j in range(DEG):
                res[i+j] = (res[i+j] + a[i]*b[j]) % P
    # reduce mod g (monic deg DEG): subtract g*res[k] for k from high to DEG
    for k in range(2*DEG-1, DEG-1, -1):
        if res[k]:
            f = res[k]
            for j in range(DEG+1):
                res[k-DEG+j] = (res[k-DEG+j] - f*g[j]) % P
    return res[:DEG]

def find_primitive_field():
    # search monic irreducible deg-4 g over F_3 with a primitive root t (order 80).
    from itertools import product
    for coeffs in product(range(P), repeat=DEG):  # g = t^4 + c3 t^3 + c2 t^2 + c1 t + c0
        g = list(coeffs) + [1]  # low..high, monic
        if g[0] == 0:
            continue
        # test t has order 80 (primitive) -> also guarantees irreducible
        x = [0,1,0,0]  # element t
        cur = [1,0,0,0]
        order = None
        seen = cur[:]
        for e in range(1, Q):
            cur = poly_mul_modg(cur, x, g)
            if cur == [1,0,0,0]:
                order = e
                break
        if order == 80:
            return g
    raise RuntimeError("no primitive poly found")

G = find_primitive_field()

# build log/antilog for F_81^* using t as generator
antilog = [None]*(Q-1)  # antilog[e] = t^e as int
logtab = {}
cur = [1,0,0,0]
tpoly = [0,1,0,0]
for e in range(Q-1):
    antilog[e] = poly_to_int(cur)
    logtab[poly_to_int(cur)] = e
    cur = poly_mul_modg(cur, tpoly, G)

def fmul(a, b):  # a,b ints in F_81 (0..80)
    if a == 0 or b == 0:
        return 0
    return antilog[(logtab[a] + logtab[b]) % (Q-1)]

def fadd(a, b):
    ca, cb = int_to_poly(a), int_to_poly(b)
    return poly_to_int([(ca[i]+cb[i]) % P for i in range(DEG)])

def fpow(a, k):
    if k == 0: return 1
    if a == 0: return 0
    return antilog[(logtab[a]*k) % (Q-1)]

# mu_16 = elements of order dividing 16 = t^(5k), k=0..15 (since 80/16 = 5)
gen16 = antilog[5]  # t^5 has order 16
mu16 = [fpow(gen16, k) for k in range(16)]  # mu16[k] = zeta^k, zeta = gen16
# sanity: order 16
assert fpow(gen16, 16) == 1 and fpow(gen16, 8) != 1

def ord_mod(p, mod):
    if mod == 1: return 1
    x = p % mod
    o = 1
    cur = x
    while cur != 1:
        cur = (cur * x) % mod
        o += 1
        if o > mod: return None
    return o

f81 = ord_mod(3, 16)
print(f"[setup] F_81 built, g(low..high)={G}, ord_16(3)={f81}  (expect 4)")

# ---------------------------------------------------------------------------
# (A) Frobenius forcing on F_81:  S_j(delta)=0  =>  S_{pj}(delta)=0
#     delta in {-1,0,1}^16 integral (as difference of two subsets).
# ---------------------------------------------------------------------------
def Sj_F81(delta, j):
    # sum_i delta_i * zeta^{i*j} in F_81, delta_i in {-1,0,1} -> field elt (2 == -1 mod3)
    acc = 0
    for i in range(16):
        d = delta[i]
        if d == 0: continue
        term = fpow(gen16, (i*j) % 16)
        if d == 1:
            acc = fadd(acc, term)
        else:  # d == -1
            acc = fadd(acc, fmul(2, term))  # -1 = 2 in F_3 scalars; but term in F_81; -term = 2*term
    return acc

def closure(n, p, U):
    """p-orbit closure of set U in Z/n."""
    Ub = set()
    stack = list(U)
    while stack:
        j = stack.pop()
        j %= n
        if j in Ub: continue
        Ub.add(j)
        stack.append((p*j) % n)
    return Ub

import random
random.seed(680)
n = 16
w_test = 4
Ubar_win = closure(n, 3, range(1, w_test+1))
# find delta with S_j=0 for j=1..w over F_81 by scanning subset differences; verify closure
found = 0
checks = 0
viol = 0
# enumerate pairs of subsets of size m to get delta; use m=6
m = 6
subs = list(itertools.combinations(range(16), m))
# to keep it cheap: index subsets by their E_w signature, find collisions
def Ew_sig_F81(S, w):
    return tuple(
        # p_j = sum_{i in S} zeta^{i j}
        (lambda j: (lambda acc: acc)(  # inline
            __import__('functools').reduce(lambda a,i: fadd(a, fpow(gen16,(i*j)%16)), S, 0)
        ))(j) for j in range(1, w+1)
    )

for w in [3, 4]:
    sig = {}
    for S in subs:
        k = Ew_sig_F81(S, w)
        sig.setdefault(k, []).append(S)
    # among colliding fibres, form deltas and check closure forcing
    npairs = 0
    for k, group in sig.items():
        if len(group) < 2: continue
        for a in range(len(group)):
            for b in range(a+1, len(group)):
                A = set(group[a]); B = set(group[b])
                delta = [0]*16
                for i in A - B: delta[i] = 1
                for i in B - A: delta[i] = -1
                npairs += 1
                # verify S_j = 0 for j=1..w (should be, by construction)
                # and closure: S_{pj}=0 for all j in closure(win)
                Ub = closure(16, 3, range(1, w+1))
                for j in Ub:
                    checks += 1
                    if Sj_F81(delta, j) != 0:
                        viol += 1
    print(f"[A] F_81 f=4 w={w} m={m}: colliding delta pairs={npairs}, "
          f"closure {sorted(closure(16,3,range(1,w+1)))} size={len(closure(16,3,range(1,w+1)))}")
print(f"[A] Frobenius-forcing checks: {checks} evaluations on closure, violations={viol}  (expect 0)")

# ---------------------------------------------------------------------------
# (B) Exact closure sizes and per-level orbit lengths for n=2^v.
# ---------------------------------------------------------------------------
print("\n[B] closure sizes |Ubar| for window {1..w}, multiplier p (f=ord_n(p)):")
print(f"{'n':>5} {'p':>6} {'f':>3} {'w':>4} {'|Ubar|':>7} {'w':>4} {'(2/3)wf':>8} {'ratio|Ubar|/w':>13}")
def per_level_orbits(n, p):
    v = n.bit_length()-1
    res = {}
    for s in range(v):
        res[s] = ord_mod(p % (n>>s) if (n>>s)>1 else 1, n>>s) if (n>>s)>1 else 1
    return res

for (n, p) in [(16,17),(16,97),(16,3),(32,17),(32,97),(32,7),(32,3),(64,3),(64,5),(64,17)]:
    f = ord_mod(p, n)
    for w in sorted(set([max(1,n//8), n//4])):
        Ub = closure(n, p, range(1, w+1))
        print(f"{n:>5} {p:>6} {f:>3} {w:>4} {len(Ub):>7} {w:>4} {2/3*w*f:>8.1f} {len(Ub)/w:>13.2f}")

print("\n[B2] per-level orbit lengths l_s = ord_{2^{v-s}}(p):")
for (n,p) in [(16,3),(32,7),(32,3),(64,3),(64,5)]:
    v=n.bit_length()-1
    ls=[ord_mod(p,(n>>s)) if (n>>s)>1 else 1 for s in range(v)]
    print(f"  n={n} p={p} f={ord_mod(p,n)}: l_s (s=0..{v-1}) = {ls}")

# ---------------------------------------------------------------------------
# (C) Matched collision census n=16: block-free same-fibre pair counts.
#     f=4 (p=3, q=81) vs f=1 (p=97) vs f=1 (p=17).  block-free = no full mu_{d0} coset.
# ---------------------------------------------------------------------------
def d0_of(w):
    d=1
    while d<=w: d*=2
    return d

def is_block_free(S, n, d0):
    # cosets of mu_{d0} in mu_n are residue classes mod B=n/d0 in EXPONENT coords (index i).
    # exponent i in Z/n; coset of mu_{d0} = {i : i ≡ r mod B}? mu_{d0} = <zeta^{B}>, B=n/d0.
    # a full mu_{d0}-coset (multiplicative) = {i0 + B*t mod n : t=0..d0-1}. Block-free = S
    # contains no such full arithmetic progression of step B length d0.
    B = n//d0
    Sset=set(S)
    for r in range(B):
        coset = set((r + B*t) % n for t in range(d0))
        if coset <= Sset:
            return False
    return True

def census_Fp(p, n, m, w):
    # f=1 field F_p, mu_n = powers of a primitive n-th root g0 in F_p.
    # find generator of mu_n
    # p ≡ 1 mod n assumed
    assert (p-1) % n == 0
    # find element of order n
    g0=None
    for a in range(2,p):
        if pow(a,n,p)==1 and pow(a,n//2,p)!=1:
            g0=a; break
    zt=[pow(g0,k,p) for k in range(n)]
    d0=d0_of(w)
    sig={}
    for S in itertools.combinations(range(n), m):
        key=tuple(sum(zt[(i*j)%n] for i in S)%p for j in range(1,w+1))
        sig.setdefault(key,[]).append(S)
    bf_pairs=0; all_pairs=0; multifib=0; spectrum={}
    for key,group in sig.items():
        L=len(group); spectrum[L]=spectrum.get(L,0)+1
        if L<2: continue
        multifib+=1
        for a in range(L):
            for b in range(a+1,L):
                all_pairs+=1
                if is_block_free(group[a],n,d0) and is_block_free(group[b],n,d0):
                    bf_pairs+=1
    return dict(q=p,f=1,multifib=multifib,all_pairs=all_pairs,bf_pairs=bf_pairs,
                spectrum=dict(sorted(spectrum.items())))

def census_F81(n, m, w):
    d0=d0_of(w)
    sig={}
    for S in itertools.combinations(range(n), m):
        key=tuple(
            __import__('functools').reduce(lambda a,i: fadd(a, fpow(gen16,(i*j)%16)), S, 0)
            for j in range(1,w+1))
        sig.setdefault(key,[]).append(S)
    bf_pairs=0; all_pairs=0; multifib=0; spectrum={}
    for key,group in sig.items():
        L=len(group); spectrum[L]=spectrum.get(L,0)+1
        if L<2: continue
        multifib+=1
        for a in range(L):
            for b in range(a+1,L):
                all_pairs+=1
                if is_block_free(group[a],n,d0) and is_block_free(group[b],n,d0):
                    bf_pairs+=1
    return dict(q=81,f=4,multifib=multifib,all_pairs=all_pairs,bf_pairs=bf_pairs,
                spectrum=dict(sorted(spectrum.items())))

print("\n[C] matched census n=16 (block-free same-fibre pairs). null ~ C(#sub,2)/q^w.")
for (m,w) in [(6,3),(8,3),(6,4),(8,4)]:
    nsub=comb(16,m)
    print(f"  --- m={m} w={w}  (#subsets={nsub}, d0={d0_of(w)}) ---")
    r81=census_F81(16,m,w)
    for p in [97,17]:
        rp=census_Fp(p,16,m,w)
        null=comb(nsub,2)/(p**w)
        print(f"    f=1 p={p:>3} q={p:>3}: multifib={rp['multifib']:>4} allpairs={rp['all_pairs']:>5} "
              f"bf_pairs={rp['bf_pairs']:>5}  null~{null:>8.1f}  spectrum={rp['spectrum']}")
    null81=comb(nsub,2)/(81**w)
    print(f"    f=4 p=  3 q= 81: multifib={r81['multifib']:>4} allpairs={r81['all_pairs']:>5} "
          f"bf_pairs={r81['bf_pairs']:>5}  null~{null81:>8.1f}  spectrum={r81['spectrum']}")
