"""O026 §61 -- THE PRIME-CHOICE PRINCIPLE AND THE 3-ADIC UNIT LAW: an exact zero is a zero at every
prime, so safety(3) follows from non-vanishing at one prime ideal; phase words never vanish at
the ideal above 3.

Objects.  U pair-free ternary on mu_{2h}, T subset Z/2h its elementary form, e3(U) in Z[zeta].
A prime p != 2 with f = ord_{2h}(p) has (p) = product of h/f prime ideals of residue degree f.
p = 3: f = h/2, residue field F_{3^{h/2}} in which mu_{2h} is the whole 2-Sylow subgroup and
zeta -> zeta^3 is the Frobenius.  Phase word: e3(U) = 0 mod 2 (the support is a phase shadow).

WHAT THIS HARNESS ASSERTS
 (1) [T] e3(U) = 0 in Z[zeta] implies e3(U) = 0 mod every prime ideal; hence safety(3) <= "for one
     fixed prime ideal P, no PHASE word has e3(U) in P" (an exact zero is a phase word).
 (2) h = 8, all 6432 pair-free T with |T| >= 3: 64 vanish at an ideal P3 above 3 (random rate
     1/81), none of them a phase word; the 256 phase words all have e3 not in P3.
 (3) h = 16, all 156,160 phase words (40 shadows x all sign words): e3(U) not in P3 for every one
     (random expectation ~ 24 zeros at rate 1/6561); the same for e1(U) and e2(U).
 (4) h = 16, comparison: at p = 7 (f = 4), 17 (f = 2), 31 (f = 2) and the split prime 97 (f = 1)
     phase words vanish at some prime ideal at roughly the random rate; random non-phase T vanish
     at P3 at the random rate (64/6432 at h = 8).  The law is specific to p = 3.
 (5) With argument e45: e4(U) and e5(U) of the same 156,160 phase words are also never in P3
     (random expectation ~24 each) -- the locator of a phase word is gapless mod P3 to k = 5.
Run: python3 experiments/o026ba_prime_choice.py [e45]      (~4 minutes; e45 adds ~3)
"""
import os, sys, itertools, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, e3_words, negacyc

# ---------------------------------------------------------------- F_p[x] helpers (lists low->high)
def pdivmod(num, den, p):
    num = [v % p for v in num]
    while num and num[-1] == 0: num.pop()
    den = den[:]
    while den and den[-1] == 0: den.pop()
    inv = pow(den[-1], p - 2, p); d = len(den) - 1; q = [0] * max(0, len(num) - d)
    for i in range(len(num) - 1, d - 1, -1):
        k = num[i] * inv % p
        if k:
            q[i - d] = k
            for j in range(d + 1): num[i - d + j] = (num[i - d + j] - k * den[j]) % p
    while num and num[-1] == 0: num.pop()
    return q, num
def pgcd(a, b, p):
    while b and any(b):
        _, r = pdivmod(a, b, p); a, b = b, r
    return a
def ord_mod(p, m):
    k, x = 1, p % m
    while x != 1: x = x * p % m; k += 1
    return k
rng = random.Random(61)
def edf(fpoly, f, p):
    """equal-degree factorisation (Cantor-Zassenhaus) of a squarefree product of degree-f irreducibles"""
    fpoly = fpoly[:]
    while fpoly and fpoly[-1] == 0: fpoly.pop()
    deg = len(fpoly) - 1
    if deg == f:
        inv = pow(fpoly[-1], p - 2, p); return [[v * inv % p for v in fpoly]]
    def mm(u, v):
        prod = [0] * (len(u) + len(v) - 1)
        for i, c in enumerate(u):
            if c:
                for j, d_ in enumerate(v): prod[i + j] = (prod[i + j] + c * d_) % p
        _, rem = pdivmod(prod, fpoly, p); return rem if rem else [0]
    while True:
        a = [rng.randrange(p) for _ in range(deg)]
        e = (p ** f - 1) // 2; r = [1]; b = a[:]
        while e:
            if e & 1: r = mm(r, b)
            b = mm(b, b); e >>= 1
        r = r + [0] * (1 - len(r)); r[0] = (r[0] - 1) % p
        g = pgcd(fpoly, r, p)
        while g and g[-1] == 0: g.pop()
        if 0 < len(g) - 1 < deg:
            q, _ = pdivmod(fpoly, g, p)
            return edf(g, f, p) + edf(q, f, p)
def ideals(h, p):
    f = ord_mod(p, 2 * h); facs = edf([1] + [0] * (h - 1) + [1], f, p); assert len(facs) == h // f
    mats = []
    for g in facs:
        d = len(g) - 1; M = np.zeros((h, d), dtype=np.int64)
        for i in range(h):
            _, r = pdivmod([0] * i + [1], g, p); M[i] = r + [0] * (d - len(r))
        mats.append(M)
    return f, mats
def vanishes(E, p, mats):
    """boolean array: rows of E (integer coefficient vectors mod x^h+1) vanishing at some ideal of the list"""
    z = np.zeros(len(E), dtype=bool)
    for M in mats: z |= ~(((E % p) @ M) % p).any(axis=1)
    return z
def e1e2_words(S, h, words):
    sgn = 1 - 2 * words; F = np.zeros((len(words), h), dtype=np.int64)
    for j, s in enumerate(S): F[:, s] += sgn[:, j]
    P2 = np.zeros((1, h), dtype=np.int64)
    for s in S:
        t = (2 * s) % (2 * h); P2[0, t % h] += (-1) ** (t // h)
    return F, (negacyc(F, F, h) - np.repeat(P2, len(words), axis=0)) // 2

def main():
    # ---------------------------------------------------------------- (2) h = 8 exhaustive
    h = 8; f3, P3 = ideals(h, 3); assert f3 == 4 and len(P3) == 2
    allT = [[t for t in T if t is not None] for T in itertools.product(*[(None, s, s + h) for s in range(h)])]
    allT = [T for T in allT if len(T) >= 3]
    E = np.zeros((len(allT), h), dtype=np.int64)
    for i, T in enumerate(allT):
        for a, b, c in itertools.combinations(T, 3):
            s = a + b + c; q, r = divmod(s, h); E[i, r] += (-1) ** q
    phase = ~(E % 2).any(axis=1); z3 = vanishes(E, 3, P3[:1])
    assert z3.sum() == 64 and not (z3 & phase).any() and phase.sum() == 256
    print(f"(2) h = 8: {len(allT)} pair-free T; {int(z3.sum())} vanish at P3 (random rate 1/81), none of the {int(phase.sum())} phase words does")

    # ---------------------------------------------------------------- (3)+(4) h = 16
    h = 16; mem = phase_shadows(h)
    f3, P3 = ideals(h, 3); assert f3 == 8
    comp = {p: ideals(h, p) for p in (7, 17, 31, 97)}
    tot = 0; z = {k: 0 for k in ('e3@P3', 'e1@P3', 'e2@P3')}; zc = {p: 0 for p in comp}
    for S in mem:
        S = list(S); m = len(S)
        words = np.array(list(itertools.product((0, 1), repeat=m)), dtype=np.int64)
        E3 = e3_words(S, h, words); F, E2 = e1e2_words(S, h, words); tot += len(words)
        z['e3@P3'] += int(vanishes(E3, 3, P3[:1]).sum()); z['e1@P3'] += int(vanishes(F, 3, P3[:1]).sum()); z['e2@P3'] += int(vanishes(E2, 3, P3[:1]).sum())
        for p, (f, mats) in comp.items(): zc[p] += int(vanishes(E3, p, mats).sum())
    assert z['e3@P3'] == 0
    print(f"(3) h = 16: {tot} phase words; zeros at P3 (residue field F_3^8, random expectation {tot / 6561:.1f}): {z}")
    exp = {p: round(tot * (1 - (1 - p ** (-comp[p][0])) ** len(comp[p][1]))) for p in comp}
    assert all(zc[p] > 0.2 * exp[p] for p in comp)
    print(f"(4) h = 16 comparison, phase words vanishing at some ideal above p: {zc}; random expectation {exp}: no avoidance away from 3")
    if 'e45' in sys.argv:
        def powsum(S, words, k):
            sgn = 1 - 2 * words; P = np.zeros((len(words), h), dtype=np.int64)
            for j, s in enumerate(S):
                t = (k * s) % (2 * h); P[:, t % h] += (sgn[:, j] ** k) * ((-1) ** (t // h))
            return P
        z45 = {4: 0, 5: 0}; tot45 = 0
        for S in mem:
            S = list(S); m = len(S)
            if m < 5: continue
            words = np.array(list(itertools.product((0, 1), repeat=m)), dtype=np.int64); tot45 += len(words)
            p1, p2, p3, p4, p5 = (powsum(S, words, k) for k in (1, 2, 3, 4, 5))
            mul = lambda a, b: negacyc(a, b, h)
            p1_2 = mul(p1, p1); p1_3 = mul(p1_2, p1); p1_4 = mul(p1_3, p1)
            e4 = (p1_4 - 6 * mul(p1_2, p2) + 3 * mul(p2, p2) + 8 * mul(p1, p3) - 6 * p4) // 24
            e5 = (mul(p1_4, p1) - 10 * mul(p1_3, p2) + 15 * mul(p1, mul(p2, p2)) + 20 * mul(p1_2, p3) - 20 * mul(p2, p3) - 30 * mul(p1, p4) + 24 * p5) // 120
            z45[4] += int(vanishes(e4, 3, P3[:1]).sum()); z45[5] += int(vanishes(e5, 3, P3[:1]).sum())
        assert z45 == {4: 0, 5: 0}
        print(f"(5) h = 16: e4, e5 of {tot45} phase words never in P3: {z45} (random expectation {tot45 / 6561:.1f} each)")
    print("Safety(3) is not proved; the prize is not proved.")

if __name__ == '__main__':
    main()
