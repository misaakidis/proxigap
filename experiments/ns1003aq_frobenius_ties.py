#!/usr/bin/env python3
"""NS1003 section 74 [T] -- the Frobenius identity, exact, and the tie structure of the convolution on divisible layers (scratch ties2.py)."""
"""Frobenius identity, exactly:  (-1)^j e_j(T)^2 + 2 Phi_j = (-1)^j e_j^{(h)}(V),  Phi_j = sum_{i<j} (-1)^i e_i(T) e_{2j-i}(T),
e_j^{(h)}(V) the fold's record at conductor h embedded by xi = zeta^2.  For random fold-injective T at n = 2h and every
layer j with 2 | e_j(T): the valuation triple (v(e_j(V)), h + v(Phi), 2 v(e_j(T))) [conductor-2h units, v(2) = h], the tie
structure of Phi's terms, and where the depth comes from."""
import sys, random, time
sys.path.insert(0, 'experiments')
from ns1003y_ground_state import erec, val, mul
rng = random.Random(17)
def scal(c, a): return [c * x for x in a]
def add(a, b): return [x + y for x, y in zip(a, b)]
def embed(c, h):   # element of Z[xi] (h/2 coefficients, xi^{h/2} = -1) -> Z[zeta_{2h}] (h coefficients), xi = zeta^2
    out = [0] * h
    for r, x in enumerate(c): out[2 * r] += x
    return out
for h, trials in ((16, 200), (32, 60)):
    t0 = time.time(); rows = []
    for _ in range(trials):
        V = sorted(rng.sample(range(h), rng.randrange(h // 2, h - 1)))
        s = set(rng.sample(V, rng.randrange(0, len(V) + 1)))
        T = [x + h if x in s else x for x in V]; k = len(T)
        E = erec(T, h); EV = erec(V, h // 2)          # V at conductor h: ring with h/2 coefficients
        for j in range(1, k):
            if not all(c % 2 == 0 for c in E[j]): continue
            Phi = [0] * h; terms = []
            for i in range(0, j):
                m = 2 * j - i
                if m > k: continue
                prod = mul(E[i], E[m], h); Phi = add(Phi, scal((-1) ** i, prod)); terms.append(val(prod, h))
            ejV = embed(EV[j], h) if j <= len(V) else [0] * h
            lhs = add(scal((-1) ** j, mul(E[j], E[j], h)), scal(2, Phi)); rhs = scal((-1) ** j, ejV)
            assert lhs == rhs, "Frobenius identity"
            vT = val(E[j], h); vV = val(ejV, h); vP = val(Phi, h)
            mn = min(terms) if terms else None; nmin = terms.count(mn) if terms else 0
            rows.append((j == k / 2, 2 * vT, vV, (h + vP) if vP is not None else None, mn, nmin, vP == mn if vP is not None and mn is not None else None))
    # summaries
    mid = [r for r in rows if r[0]]; off = [r for r in rows if not r[0]]
    def summ(rs, name):
        n = len(rs)
        eqV = sum(1 for r in rs if r[2] is not None and r[3] is not None and r[2] < r[3])   # e_j(V) term leads
        eqP = sum(1 for r in rs if r[2] is not None and r[3] is not None and r[3] < r[2])   # 2Phi leads
        tie = sum(1 for r in rs if r[2] == r[3])
        Vzero = sum(1 for r in rs if r[2] is None)
        uniq = sum(1 for r in rs if r[5] == 1); vmin = sum(1 for r in rs if r[6])
        oddmin = sum(1 for r in rs if r[5] % 2 == 1); agree = sum(1 for r in rs if (r[5] % 2 == 1) == bool(r[6]))
        depth2 = sum(1 for r in rs if r[1] >= 4 * h)
        print(f"  {name}: {n} divisible records; e_j(V)=0 exactly in {Vzero}; e_j(V) leads {eqV}, 2Phi leads {eqP}, tie {tie}; "
              f"Phi: unique-min {uniq}, v(Phi)=min {vmin}, odd-#min {oddmin}, parity rule agrees {agree}; depth>=2: {depth2}")
    print(f"h={h} [{time.time()-t0:.0f}s]:"); summ(off, "OFF-middle"); summ(mid, "MIDDLE")
    sys.stdout.flush()
