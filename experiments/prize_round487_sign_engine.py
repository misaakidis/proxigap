"""ROUND 487 -- the sign-linearization + Hasse/Frobenius rank engine, exact at N = 16.

(1) LINEARIZATION: conditioned on the profile, mod q^{2h} = (4):
        F(delta) = [X^d]P + 2 sum_i delta_i R(x_i),
    P = all-plus locator, R = its tail above d.  Verified on 30 profiles x all sign vectors.
(2) #values mod 4 = 2^rank of {R(x_i) mod 2}.
(3) T_1 = sum_{j odd} p_{d+j} is a unit  <=>  beta = sum_{j odd} C(r, d+j) mod 2 = 1
    (profile-independent Lucas bit; 200/200).
(4) At beta = 1 the rank deficit is exactly 1 (53/53), kernel = the global antipodal flip.
"""
import itertools, random, collections
from math import comb
N, h = 16, 8

def zeta(a):
    v = [0]*h; e = a % N; s = 1
    if e >= h: e -= h; s = -1
    v[e] = s
    return v

def neg(v): return [-c for c in v]

def polmulX(A, B):
    out = [[0]*h for _ in range(len(A)+len(B)-1)]
    for i, ai in enumerate(A):
        for j, bj in enumerate(B):
            if any(ai) and any(bj):
                acc = out[i+j]
                for k1, c1 in enumerate(ai):
                    if c1:
                        for k2, c2 in enumerate(bj):
                            if c2:
                                e = k1+k2; s = 1
                                while e >= h: e -= h; s = -s
                                acc[e] += s*c1*c2
    return out

def mulring(a, b): return polmulX([a], [b])[0]

def run(trials=200, seed=4, check_lin=30):
    random.seed(seed)
    rows = []; lin_ok = True; done_lin = 0
    for _ in range(trials):
        cells = list(range(h)); random.shuffle(cells)
        nf = random.choice([1, 2]); nl = random.choice([3, 4])
        if nf+nl > h: continue
        Fc, Lc = cells[:nf], cells[nf:nf+nl]
        reps = [c + h*random.getrandbits(1) for c in Lc]
        r = 2*nf + nl; k = r//2; d = r - k
        P = [[1]+[0]*(h-1)]
        for c in Fc: P = polmulX(P, [neg(zeta(2*c)), [0]*h, [1]+[0]*(h-1)])
        for a in reps: P = polmulX(P, [neg(zeta(a)), [1]+[0]*(h-1)])
        def Rval(a):
            v = [0]*h
            for e in range(d+1, len(P)):
                if any(P[e]):
                    w = mulring(P[e], zeta((a*(e-d)) % N))
                    v = [x+y for x, y in zip(v, w)]
            return v
        if done_lin < check_lin:
            Fd = {}
            for bits in itertools.product([0, 1], repeat=nl):
                V = [[1]+[0]*(h-1)]
                for c in Fc: V = polmulX(V, [neg(zeta(2*c)), [0]*h, [1]+[0]*(h-1)])
                for i, a in enumerate(reps):
                    V = polmulX(V, [neg(zeta(a + h*bits[i])), [1]+[0]*(h-1)])
                Fd[bits] = V[d][:]
            C0 = Fd[(0,)*nl]
            for bits, val in Fd.items():
                pred = C0[:]
                for i, b in enumerate(bits):
                    if b:
                        rv = Rval(reps[i])
                        pred = [x+2*y for x, y in zip(pred, rv)]
                if any((x-y) % 4 for x, y in zip(val, pred)): lin_ok = False
            vals = {tuple(c % 4 for c in v) for v in Fd.values()}
            done_lin += 1
        vecs = [int(''.join(str(c % 2) for c in Rval(a)), 2) for a in reps]
        piv = []
        for rr in vecs:
            cur = rr
            for p in piv: cur = min(cur, cur ^ p)
            if cur: piv.append(cur)
        rk = len(piv)
        T1 = [0]*h
        for e in range(d+1, len(P)):
            if (e-d) % 2 == 1: T1 = [x+y for x, y in zip(T1, P[e])]
        unit = sum(T1) % 2 == 1
        beta = sum(comb(r, d+j) for j in range(1, r-d+1, 2)) % 2
        rows.append((nl, rk, unit, beta))
    print("linearization mod 4:", "HOLDS" if lin_ok else "FAILS")
    print("T1-unit == beta bit:", sum(1 for (l, rk, u, b) in rows if u == (b == 1)), "/", len(rows))
    for tag, sel in (("beta=1", [x for x in rows if x[2]]), ("beta=0", [x for x in rows if not x[2]])):
        print(tag, "deficit distribution:", collections.Counter(l-rk for (l, rk, u, b) in sel))

if __name__ == "__main__":
    run()
