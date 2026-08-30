#!/usr/bin/env python3
"""S039 (Wave 0): the cheap Psi backlog — SAFETY 8.2, 8.3, 8.4.

Ring: F2[y]/(y^h - 1), w = 1 + y nilpotent (w^h = 0); v = w-adic valuation via
the binomial (Pascal/Lucas) transform: d = sum c_k w^k, v(d) = min{k : c_k = 1}.

8.2  Psi_j canonical form == leave-one-out form, j = 3,5,7,9:
       sum_{l=1}^{j} e_{j-l}(S) * sigma_l(d)  ==  sum_p d_p y^p e_{j-1}(S minus p)
     with sigma_l(d) = d(y^l), on census members and random sets, random d.
8.4  Splitting form: Psi(e1(T)) = e3(T) + e1(T)e2(S\T) = e3(S\T) + e2(T)e1(S\T)
     for random splits S = T ⊔ (S\T); and Psi(e1(S)) = e3(S).
8.3  Contraction: on members (eps(e2) = 1, i.e. C(m,2) odd), v(Psi d) > v(d);
     gain measured against the four-term formula
       min{ v(c(u)), 2^{v2(v(d))}, v(e2 + 1), v(e1) + v(d) },  c(u) = sigma3(u)+u
     (fourth term corrected in-round: the e1 d^2 term gains v(e1)+v(d), not
     v(e1); the banked transcription is the v(d)=0 normalization),
     d = w^{v(d)} u (equality asserted; any mismatch reported, not hidden).
"""
import itertools, random
from collections import defaultdict

rng = random.Random(39)

def f2mul(u, v, h):
    out = 0
    a = 0
    while u >> a:
        if (u >> a) & 1:
            r = ((v << a) | (v >> (h - a))) & ((1 << h) - 1) if a else v
            out ^= r
        a += 1
    return out

def sigma(d, l, h):
    out = 0
    for s in range(h):
        if (d >> s) & 1:
            out ^= 1 << ((s * l) % h)
    return out

def esym(S, j, h):
    """e_j of {y^s : s in S} in F2[y]/(y^h-1)."""
    e = [1] + [0] * j
    for a in S:
        for k in range(min(j, len(e) - 1), 0, -1):
            e[k] ^= f2mul(e[k - 1], 1 << (a % h), h)
    return e  # e[i] = e_i

def wval(d, h):
    """w-adic valuation via c_k = sum_s C(s,k) d_s mod 2 (Lucas: subset test)."""
    if d == 0:
        return None
    for k in range(h):
        c = 0
        for s in range(h):
            if (d >> s) & 1 and (s & k) == k:
                c ^= 1
        if c:
            return k
    return None

def wdiv(d, k, h):
    """divide d by w^k exactly: transform to w-basis, shift, transform back."""
    c = [0] * h
    for kk in range(h):
        b = 0
        for s in range(h):
            if (d >> s) & 1 and (s & kk) == kk:
                b ^= 1
        c[kk] = b
    assert all(c[i] == 0 for i in range(k))
    out = 0
    wp = 1
    for i in range(h - k):
        if c[i + k]:
            out ^= wp
        wp = f2mul(wp, (1 << 0) ^ (1 << 1), h) if False else wp
    # rebuild sum c_{i+k} w^i properly:
    out = 0
    wpow = 1
    w = (1 << 0) ^ (1 << 1)
    for i in range(h - k):
        if c[i + k]:
            out ^= wpow
        wpow = f2mul(wpow, w, h)
    return out

def v2(x):
    if x == 0:
        return float("inf")
    r = 0
    while x % 2 == 0:
        x //= 2; r += 1
    return r

def load32():
    out = []
    with open("experiments/s002_census32_members.txt") as f:
        for line in f:
            out.append(tuple(int(x) for x in line.split(",")))
    return out

def censusN(h):
    out = []
    for bits in range(1 << h):
        S = [s for s in range(h) if (bits >> s) & 1]
        if len(S) < 3:
            continue
        c = [0] * h
        for i, j, k in itertools.combinations(S, 3):
            c[(i + j + k) % h] += 1
        if all(x % 2 == 0 for x in c):
            out.append(tuple(S))
    return out

fails = defaultdict(int)
mem = {8: censusN(8), 16: censusN(16), 32: load32()}

print("== 8.2: Psi_j canonical == leave-one-out, j = 3,5,7,9 ==")
for h in (8, 16, 32):
    tests = [list(S) for S in mem[h][:80]] + \
            [sorted(rng.sample(range(h), rng.randrange(4, min(h, 12)))) for _ in range(40)]
    for S in tests:
        e = esym(S, 9, h)
        for _ in range(3):
            # the operator acts on words supported on S (sign/lift words)
            d = 0
            for a in S:
                if rng.getrandbits(1):
                    d |= 1 << (a % h)
            for j in (3, 5, 7, 9):
                if j > len(S):
                    continue
                can = 0
                for l in range(1, j + 1):
                    can ^= f2mul(e[j - l], sigma(d, l, h), h)
                loo = 0
                for pp in S:
                    if (d >> (pp % h)) & 1:
                        Sp = [a for a in S if a != pp]
                        loo ^= f2mul(1 << (pp % h), esym(Sp, j - 1, h)[j - 1], h)
                if can != loo:
                    fails[f"8.2 j={j}"] += 1
print("   failures:", {k: v for k, v in fails.items()} or "none")

print("== 8.4: splitting form and Psi(e1) = e3 ==")
for h in (8, 16, 32):
    for _ in range(120):
        S = sorted(rng.sample(range(h), rng.randrange(4, min(h, 12))))
        e = esym(S, 3, h)
        eS1, eS3 = e[1], e[3]
        # Psi(e1(S)) = e3(S)
        psi = sigma(eS1, 3, h) ^ f2mul(eS1, f2mul(eS1, eS1, h), h) ^ f2mul(e[2], eS1, h)
        if psi != eS3:
            fails["8.4 Psi(e1)=e3"] += 1
        # random split
        t = rng.randrange(1, len(S))
        T = sorted(rng.sample(S, t))
        C = [a for a in S if a not in T]
        eT = esym(T, 3, h); eC = esym(C, 3, h)
        psiT = sigma(eT[1], 3, h) ^ f2mul(eS1, f2mul(eT[1], eT[1], h), h) ^ f2mul(e[2], eT[1], h)
        rhs1 = eT[3] ^ f2mul(eT[1], eC[2], h)
        rhs2 = eC[3] ^ f2mul(eT[2], eC[1], h)
        if psiT != rhs1:
            fails["8.4 split rhs1"] += 1
        if psiT ^ rhs2 != eS3:
            fails["8.4 rhs1+rhs2=e3(S)"] += 1
for h in (8, 16, 32):
    for S in mem[h]:
        S = list(S)
        e = esym(S, 3, h)
        t = len(S) // 2
        T = S[:t]; C = S[t:]
        eT = esym(T, 3, h); eC = esym(C, 3, h)
        psiT = sigma(eT[1], 3, h) ^ f2mul(e[1], f2mul(eT[1], eT[1], h), h) ^ f2mul(e[2], eT[1], h)
        if psiT != eC[3] ^ f2mul(eT[2], eC[1], h):
            fails["8.4 rhs2 on members"] += 1
print("   failures:", {k: v for k, v in fails.items() if k.startswith('8.4')} or "none")

print("== 8.3: contraction and the gain formula on members ==")
gain_eq = gain_ge = gain_lt = 0
mismatch_samples = []
for h in (8, 16, 32):
    for S in mem[h]:
        S = list(S)
        m = len(S)
        assert (m * (m - 1) // 2) % 2 == 1, "eps(e2) != 1 on a member?"
        e = esym(S, 3, h)
        for _ in range(4):
            d = rng.getrandbits(h)
            if d == 0:
                continue
            psi = sigma(d, 3, h) ^ f2mul(e[1], f2mul(d, d, h), h) ^ f2mul(e[2], d, h)
            vd, vp = wval(d, h), wval(psi, h)
            if vp is not None and vp <= vd:
                fails["8.3 contraction"] += 1
                continue
            gain = (vp - vd) if vp is not None else float("inf")
            u = wdiv(d, vd, h)
            cu = sigma(u, 3, h) ^ u
            terms = [wval(cu, h) if cu else float("inf"),
                     2 ** v2(vd) if vd else float("inf"),
                     wval(e[2] ^ 1, h) if (e[2] ^ 1) else float("inf"),
                     (wval(e[1], h) + vd) if e[1] else float("inf")]
            pred = min(terms)
            unique = terms.count(pred) == 1
            if gain < pred:
                gain_lt += 1
                if len(mismatch_samples) < 5:
                    mismatch_samples.append((h, m, vd, gain, pred, terms))
            elif gain == pred:
                gain_eq += 1
                # equality can also happen on ties; only the converse is law
            else:
                gain_ge += 1
                if unique:
                    fails["8.3 excess at unique min"] += 1
                    if len(mismatch_samples) < 5:
                        mismatch_samples.append((h, m, vd, gain, pred, terms))
print(f"   contraction failures: {fails.get('8.3 contraction', 0)}")
print(f"   gain == formula: {gain_eq}; gain > formula: {gain_ge}; gain < formula: {gain_lt}")
if mismatch_samples:
    print("   samples (h, m, v(d), gain, predicted, terms):")
    for s in mismatch_samples:
        print("    ", s)

print()
bad = {k: v for k, v in fails.items()}
print("FAILURES:", bad or "none")
