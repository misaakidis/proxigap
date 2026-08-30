#!/usr/bin/env python3
"""S006 Part 1: the S004/S005 backlog asserts (SAFETY §8.10, §8.11).

Slot-level (multiset) systems throughout: a state is a list of slot positions
(repetitions allowed); triples are slot-triples; columns are per slot.
"""

import itertools, random
from collections import defaultdict

def rot(v, a, n):
    a %= n
    if a == 0:
        return v
    return ((v << a) | (v >> (n - a))) & ((1 << n) - 1)

def slot_system(pos, h):
    kap = h.bit_length() - 1
    N = len(pos)
    cols = [0] * N
    Q = 0
    c = [0] * h
    K = [0] * (kap + 1)
    for i, j, k in itertools.combinations(range(N), 3):
        sig = pos[i] + pos[j] + pos[k]
        s = sig % h
        c[s] += 1
        if sig // h == 1:
            Q ^= 1 << s
        bit = 1 << s
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
        carry = 0
        for d in range(kap + 1):
            if carry & 1:
                K[d] ^= 1 << s
            tot = ((pos[i] >> d) & 1) + ((pos[j] >> d) & 1) + ((pos[k] >> d) & 1) + carry
            carry = tot >> 1
    gamma = sum(1 << s for s in range(h) if (c[s] // 2) & 1)
    return cols, Q, gamma, c, K

def span_has(cols, t):
    basis = []
    for v in cols:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0

def foldv(v, h):
    out = 0
    for s in range(h // 2):
        if ((v >> s) ^ (v >> (s + h // 2))) & 1:
            out |= 1 << s
    return out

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
        cnt = [0] * h
        for i, j, k in itertools.combinations(S, 3):
            cnt[(i + j + k) % h] += 1
        if all(v % 2 == 0 for v in cnt):
            out.append(tuple(S))
    return out

rng = random.Random(6)
mem16, mem32 = censusN(16), load32()

print("== 8.10.1-3: projection identities, A'b* = Q', Witt decomposition ==")
for h, mems in ((16, mem16), (32, mem32)):
    H = h // 2
    kap = h.bit_length() - 1
    bad_proj = bad_bstar = bad_witt = 0
    for S in mems:
        S = list(S)
        cols, Q, gamma, c, K = slot_system(S, h)
        shadow = [a % H for a in S]
        colsP, QP, gammaP, cP, KP = slot_system(shadow, H)
        # projection identities
        for i in range(len(S)):
            if foldv(cols[i], h) != colsP[i]:
                bad_proj += 1
        for j in range(kap):
            if foldv(K[j], h) != KP[j]:
                bad_proj += 1
        if foldv(gamma, h) != gammaP or KP[kap - 1] != QP:
            bad_proj += 1
        # A'.b* = Q'
        t = 0
        for i, a in enumerate(S):
            if a >= H:
                t ^= colsP[i]
        if t != QP:
            bad_bstar += 1
        # Witt decomposition of fold(Q)
        Q2 = P2 = X = 0
        for i, j, k in itertools.combinations(range(len(S)), 3):
            reps = (S[i] % H) + (S[j] % H) + (S[k] % H)
            t2 = reps % H
            rho = reps // H
            tb = [S[i] >= H, S[j] >= H, S[k] >= H]
            n = sum(tb)
            if rho == 2:
                Q2 ^= 1 << t2
            if n >= 2:                        # e2 of three bits is odd iff n in {2,3}
                P2 ^= 1 << t2
            if (rho & 1) and (n & 1):
                X ^= 1 << t2
        if foldv(Q, h) != (Q2 ^ P2 ^ X):
            bad_witt += 1
    print(f"h={h}: projection failures {bad_proj}; A'b*=Q' failures {bad_bstar}; "
          f"Witt-decomposition failures {bad_witt}  (members: {len(mems)})")

print("\n== 8.10.4-6: shadow families ==")
for h, mems in ((16, mem16), (32, mem32)):
    H = h // 2
    stats = defaultdict(int)
    for S in mems:
        S = list(S)
        mv = [0] * H
        for a in S:
            mv[a % H] += 1
        n1 = sum(1 for v in mv if v == 1)
        fam = "spine" if n1 == 0 else ("A" if n1 == 2 else f"C{n1}")
        shadow = [a % H for a in S]
        colsP, QP, gammaP, cP, KP = slot_system(shadow, H)
        FP = gammaP ^ QP
        if fam == "spine":
            stats[("spine ok", gammaP == 0 and QP == 0)] += 1
        elif fam == "A":
            stats[("A F'=0", FP == 0)] += 1
        else:
            stats[("C F'!=0", FP != 0)] += 1
            stats[("C flattenable", span_has(colsP, FP))] += 1
    print(f"h={h}: {dict(stats)}")

print("\n== 8.11c-e: twins, orbits, (p,r) sieve, E2 projection ==")
for h, mems in ((8, censusN(8)), (16, mem16), (32, mem32)):
    no_twin = 0
    bad_sieve = 0
    ok_pr = {(0,0),(0,1),(0,2),(1,0),(1,1),(2,0),(2,2),(2,3),(3,2),(3,3)}
    for S in mems:
        if not any((a + h // 2) % h in S for a in S):
            no_twin += 1
        p = sum(1 for a in S if a % 2 == 0)
        r = len(S) - p
        if (p % 4, r % 4) not in ok_pr:
            bad_sieve += 1
    print(f"h={h}: members without a top-bit twin: {no_twin}/{len(mems)}; "
          f"(p,r) sieve violations: {bad_sieve}")
for nu in (5, 6, 7, 8):
    n = 1 << nu
    val = pow(3, 1 << (nu - 3), n)
    print(f"nu={nu}: 3^(2^(nu-3)) mod {n} = {val} (predict {1 + n//2}) "
          f"{'OK' if val == 1 + n//2 else 'FAIL'}")
badE2 = 0
for _ in range(400):
    h = rng.choice([16, 32])
    H = h // 2
    base = rng.sample(range(H), rng.choice([4, 5, 6, 7]))
    S = [b + H * rng.getrandbits(1) for b in base]     # injective shadow by construction
    E2 = [0] * h
    for a, b in itertools.combinations(S, 2):
        E2[(a + b) % h] ^= 1
    E2f = 0
    for s in range(h):
        if E2[s]:
            E2f ^= 1 << (s % H)
    E2s = 0
    for a, b in itertools.combinations([x % H for x in S], 2):
        E2s ^= 1 << ((a + b) % H)
    if E2f != E2s:
        badE2 += 1
print(f"pi(E2(S)) = E2(pi S) under injective shadows: failures {badE2}/400")

print("\n== 8.11a: gamma(Z) = fold(gamma-hat) on sampled multiset lifts ==")
bad = 0
for _ in range(300):
    H = rng.choice([8, 16])
    N = rng.choice([5, 6, 8, 10])
    Z = [rng.randrange(H) for _ in range(N)]
    d = [rng.getrandbits(1) for _ in range(N)]
    lift = [Z[i] + H * d[i] for i in range(N)]
    _, _, gZ, cZ, _ = slot_system(Z, H)
    _, _, gL, cL, _ = slot_system(lift, 2 * H)
    if all(v % 2 == 0 for v in cZ) and all(v % 2 == 0 for v in cL):
        if gZ != foldv(gL, 2 * H):
            bad += 1
# the identity gamma(Z) = fold(gamma-hat) needs both defined; also check count relation always
bad2 = 0
for _ in range(300):
    H = rng.choice([8, 16])
    N = rng.choice([5, 6, 8])
    Z = [rng.randrange(H) for _ in range(N)]
    d = [rng.getrandbits(1) for _ in range(N)]
    lift = [Z[i] + H * d[i] for i in range(N)]
    _, _, _, cZ, _ = slot_system(Z, H)
    _, _, _, cL, _ = slot_system(lift, 2 * H)
    for t in range(H):
        if cZ[t] != cL[t] + cL[t + H]:
            bad2 += 1
            break
print(f"gamma fold identity failures: {bad}; count-fold identity failures: {bad2}")
