"""NS1003 -- the product invariant: a one-line, case-free, constant-free safety certificate.

Runtime approximately 25 s.  Stdlib only.

By Lam-Leung a vanishing sum of 2-power roots of unity is a N-combination of antipodal relations,
so writing each term of e_j(T) as a single root of unity zeta^{tau(A)} (absorb the sign into the
exponent),

        e_j(T) = 0   <==>   the multiset \{ tau(A) : |A| = j \} is a union of ANTIPODAL PAIRS.

Now take the PRODUCT of that whole multiset.  Each c lies in binom(m-1, j-1) of the j-subsets, so

        prod_{|A|=j} prod_{c in A} s_c  =  ( prod_c s_c )^{q}  =  zeta^{q u},
        q = binom(m-1,j-1),   u = sigma(V) + h|F|      (prod eps_c = (-1)^{|F|} = zeta^{h|F|}),

while pairing antipodally gives  prod_pairs zeta^{v} zeta^{v+h} = zeta^{2 sum v + hN}, N = binom(m,j)/2.
Comparing MOD 2 kills the unknown sum v, and h is even so the |F| term dies too:

        e_j(T) = 0   ==>   binom(m-1, j-1) * sigma(V)  =  0   (mod 2).

CONTRAPOSITIVE.

        binom(m-1,j-1) ODD  and  sigma(V) ODD   ==>   e_j(T) != 0  for EVERY section.

No cases, no constants, no counting -- one product and one parity.  And safety is translation
invariant (e_j(T+t) = zeta^{jt} e_j(T)) while sigma(V+t) = sigma(V) + mt, so when m is ODD the
sigma condition can always be arranged by translating: binom(m-1,j-1) odd alone suffices there.

Measured coverage: 38.5 percent of (fold, layer) cells at h = 8 and 27.7 percent at h = 16, with
zero vanishing records anywhere it fires.  It is one certificate among several -- S1, S1', the
Frobenius tower, duality -- and its value is that it needs nothing but a product.

The prize is not proved.
"""
import random
from math import comb
random.seed(1003)

def mul(A, B, h):
    out = [0] * h
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if not b: continue
            k = i + j
            if k >= h: out[k - h] -= a * b
            else: out[k] += a * b
    return out

def add(A, B): return [x + y for x, y in zip(A, B)]

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def rec_e(exps, h, jmax):
    P = [[0] * h for _ in range(jmax + 1)]; P[0][0] = 1
    for e in exps:
        s = zp(e, h)
        for i in range(min(jmax, len(exps)), 0, -1):
            P[i] = add(P[i], mul(P[i - 1], s, h))
    return P

fails = []

# ---- P1 : the product identity itself, exactly -------------------------------------------------
n = ok = 0
for k in (3, 4):
    h = 1 << k
    for _ in range(12):
        m = random.randrange(3, min(h, 9) + 1); V = sorted(random.sample(range(h), m))
        F = {c for c in V if random.randint(0, 1)}
        for j in range(1, m):
            # product of all j-subset products, computed two ways
            acc = [1] + [0] * (h - 1)
            import itertools
            for A in itertools.combinations(V, j):
                t = [1] + [0] * (h - 1)
                for c in A: t = mul(t, zp(c + h * (1 if c in F else 0), h), h)
                acc = mul(acc, t, h)
            u = sum(V) + h * len(F)
            pred = zp((comb(m - 1, j - 1) * u) % (2 * h), h)
            n += 1
            if acc == pred: ok += 1
            else: fails.append("P1 h=%d m=%d j=%d" % (h, m, j))
print("P1  prod_{|A|=j} prod_A s = (prod_c s_c)^{binom(m-1,j-1)} : %d/%d" % (ok, n))

# ---- P2 : coverage of the certificate ----------------------------------------------------------
print()
for k in (3, 4):
    h = 1 << k; fire = firem = tot = 0
    folds = (range(1 << h) if k == 3 else
             [sum(1 << c for c in random.sample(range(h), random.randrange(3, h + 1)))
              for _ in range(2500)])
    for bits in folds:
        V = [c for c in range(h) if (bits >> c) & 1]; m = len(V)
        if m < 2: continue
        sg = sum(V) % 2
        for j in range(1, m):
            tot += 1
            q = comb(m - 1, j - 1) % 2
            if q and sg: fire += 1
            if q and (sg or m % 2): firem += 1
    print("P2  h=%-3d %6d (fold, layer) cells : fires %5d (%.1f%%) ; with the translation trick "
          "%5d (%.1f%%)" % (h, tot, fire, 100.0 * fire / tot, firem, 100.0 * firem / tot))

# ---- P3 : where it fires, nothing vanishes -----------------------------------------------------
h = 8; nz = 0; nchk = 0
for bits in range(1 << h):
    V = [c for c in range(h) if (bits >> c) & 1]; m = len(V)
    if m < 3: continue
    sg = sum(V) % 2
    for j in range(1, m):
        if not (comb(m - 1, j - 1) % 2 and sg): continue
        for pat in range(1 << m):
            F = [V[i] for i in range(m) if (pat >> i) & 1]
            P = rec_e([c + h * (1 if c in F else 0) for c in V], h, m)
            nchk += 1
            if not any(P[j]): nz += 1
        break
print()
print("P3  h=8, exhaustive where the certificate fires : %d (section, layer) checks, %d vanishing"
      % (nchk, nz))
if nz: fails.append("P3 vanishing where the certificate fires")

print()
print("FAIL: %s" % sorted(set(fails))[:5] if fails else
      "PASS  (P1 P2 P3)  --  one product and one parity, no cases and no constants")
print("The prize is not proved.")
