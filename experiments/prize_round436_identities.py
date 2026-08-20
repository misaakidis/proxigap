#!/usr/bin/env python3
# ROUND 436 experiment 2: spot-check the digit-calculus identities mod 2.
# B34 generator formula: Phi_C(alpha) = alpha * e_{j-1}(That \ alpha)   in A = F2[x]/(x^h+1)
# B38 kernel functional law: sum_{c in B} Phi_C(alpha_c) = sum_{i odd} e_i(B) e_{j-i}(That \ B)
# B39 pair row at t=2: Phi(a1)+Phi(a2) = (a1+a2)(q_J + a3 a4 q_{J-1}),  q_r = e_r(folded doubles)
import random
random.seed(436)

def make_ring(h):
    def mul(u, v):
        out = [0]*h
        for i, a in enumerate(u):
            if a:
                for k, b in enumerate(v):
                    if b:
                        out[(i+k) % h] ^= (1 if (i+k) < h else 1) & a & b  # x^h = 1 in F2 ring
        return out
    def mulm(u, v):  # F2[x]/(x^h+1): x^h = 1 mod 2
        out = [0]*h
        for i, a in enumerate(u):
            if a:
                for k, b in enumerate(v):
                    if b: out[(i+k) % h] ^= 1
        return out
    return mulm

def xc(h, c): v = [0]*h; v[c % h] = 1; return v

def evec_mult(h, mulm, pts, top):
    # elementary symmetric of a multiset of ring elements (here monomials), over F2
    e = [[0]*h for _ in range(top+1)]; e[0][0] = 1
    cnt = 0
    for p in pts:
        cnt += 1
        for i in range(min(cnt, top), 0, -1):
            pr = mulm(e[i-1], p)
            e[i] = [a ^ b for a, b in zip(e[i], pr)]
    return e

def run_trials(n, trials=200):
    h = n // 2
    mulm = make_ring(h)
    okB34 = okB38 = okB39 = 0; nB39 = 0
    for _ in range(trials):
        # random cell data: doubles D, singles S (disjoint addresses mod h)
        t = random.choice([1, 2, 3, 4]) if h >= 16 else random.choice([1, 2])
        nd = random.randint(1, max(1, min(h - 2*t - 1, h//2)))
        addrs = random.sample(range(h), nd + 2*t)
        D, S = addrs[:nd], addrs[nd:]
        m = 2*nd + 2*t
        js = [j for j in range(1, m) if j % 2 == 1]
        j = random.choice(js)
        pts = [xc(h, a) for a in D for _ in range(2)] + [xc(h, a) for a in S]
        top = max(j+1, m)
        E = evec_mult(h, mulm, pts, top)          # Ebar_s
        # B34 at each single
        allok = True
        for a in S:
            Phi = [0]*h
            for s in range(j):
                # Ebar_s * x^{a(j-s)}
                term = mulm(E[s], xc(h, (a*(j-s)) % h))
                Phi = [u ^ v for u, v in zip(Phi, term)]
            rest = [xc(h, b) for b in D for _ in range(2)] + [xc(h, b) for b in S if b != a]
            Erest = evec_mult(h, mulm, rest, j-1)
            rhs = mulm(xc(h, a), Erest[j-1])
            if Phi != rhs: allok = False
        okB34 += allok
        # B38 for a random B
        Bsz = random.randint(1, 2*t)
        B = random.sample(S, Bsz)
        lhs = [0]*h
        for a in B:
            rest = [xc(h, b) for b in D for _ in range(2)] + [xc(h, b) for b in S if b != a]
            Erest = evec_mult(h, mulm, rest, j-1)
            term = mulm(xc(h, a), Erest[j-1])
            lhs = [u ^ v for u, v in zip(lhs, term)]
        eB = evec_mult(h, mulm, [xc(h, a) for a in B], Bsz)
        restB = [xc(h, b) for b in D for _ in range(2)] + [xc(h, b) for b in S if b not in B]
        ER = evec_mult(h, mulm, restB, j)
        rhs = [0]*h
        for i in range(1, Bsz+1, 2):
            if j - i >= 0:
                term = mulm(eB[i], ER[j-i])
                rhs = [u ^ v for u, v in zip(rhs, term)]
        okB38 += (lhs == rhs)
        # B39 pair row when t == 2
        if t == 2:
            nB39 += 1
            a1, a2, a3, a4 = S
            lhs2 = [0]*h
            for a in (a1, a2):
                rest = [xc(h, b) for b in D for _ in range(2)] + [xc(h, b) for b in S if b != a]
                Erest = evec_mult(h, mulm, rest, j-1)
                term = mulm(xc(h, a), Erest[j-1])
                lhs2 = [u ^ v for u, v in zip(lhs2, term)]
            J = (j-1)//2
            q = evec_mult(h, mulm, [xc(h, (2*d) % h) for d in D], max(J, 1))
            qJ  = q[J] if 0 <= J < len(q) else [0]*h
            qJ1 = q[J-1] if J >= 1 else [0]*h
            inner = [u ^ v for u, v in zip(qJ, mulm(mulm(xc(h, a3), xc(h, a4)), qJ1))]
            s12 = [u ^ v for u, v in zip(xc(h, a1), xc(h, a2))]
            rhs2 = mulm(s12, inner)
            okB39 += (lhs2 == rhs2)
    print(f"n={n}: B34 {okB34}/{trials}  B38 {okB38}/{trials}  B39(pair,t=2) {okB39}/{nB39}")

for n in (16, 32, 64):
    run_trials(n)
