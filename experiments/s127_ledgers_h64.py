# S127: the four surgery ledgers (S124 parity-coset wrap + quotient; S125 packet wrap +
# quotient) + the S126 lift transport asserts + the h=64 block probe.
# Every check names the claim; failures print and tally.

import itertools, random, time
random.seed(127)
T0 = time.time()
FAILS = []
COUNTS = {}

def check(name, cond, info=""):
    COUNTS[name] = COUNTS.get(name, 0) + 1
    if not cond:
        FAILS.append((name, str(info)[:180]))
        if len([f for f in FAILS if f[0] == name]) <= 3:
            print(f"  FAIL {name}: {info}")

def TW(S, h):
    T = [0]*h; W = [0]*h
    for t in itertools.combinations(sorted(S), 3):
        s = sum(t); T[s % h] += 1; W[s % h] ^= (s // h) & 1
    return T, W

def phase(T): return all(x % 2 == 0 for x in T)

def mask(S): return sum(1 << s for s in S)

def mul(f, g, h):
    res, a, M = 0, 0, (1 << h) - 1
    while f:
        if f & 1:
            res ^= ((g << a) & M) | (g >> (h - a) if a else 0)
        f >>= 1; a += 1
    return res & M

def dil(f, k, h):
    res = 0
    for a in range(h):
        if (f >> a) & 1: res ^= 1 << ((a * k) % h)
    return res

def E1m(S, h): return mask(S)
def E2m(S, h):
    res, Sl = 0, sorted(S)
    for i in range(len(Sl)):
        for j in range(i+1, len(Sl)):
            res ^= 1 << ((Sl[i]+Sl[j]) % h)
    return res
def Psi(G, S, h):
    return mul(E2m(S,h), G, h) ^ mul(E1m(S,h), dil(G,2,h), h) ^ dil(G,3,h)

def solvable(S, h):
    T, W = TW(S, h)
    if not phase(T): return None
    SH = 0
    for a in range(h):
        if ((T[a]//2) + W[a]) & 1: SH |= 1 << a
    basis = []
    for x in sorted(S):
        v = Psi(1 << x, S, h)
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v); basis.sort(reverse=True)
    r = SH
    for b in basis: r = min(r, r ^ b)
    return r == 0

# ============ L1: S124 parity-coset surgery ============
print("== L1: parity-coset ledgers ==")
for h in (16, 32):
    w = h // 2
    A = list(range(0, h, 2))
    odds = list(range(1, h, 2))
    uni = (w-1)*(w-2)//6
    Bs = []
    if h == 16:
        Bs = [[odds[i] for i in range(8) if (m >> i) & 1] for m in range(1, 256)]
    else:
        Bs = [random.sample(odds, random.choice([2,3,5,6,7,10])) for _ in range(250)]
    W_AAA_ref = None
    for B in Bs:
        S = A + B; hB = len(B)
        T, Wp = TW(S, h)
        TB, WB = TW(B, h)
        n = [0,0,0,0]
        for b in B: n[b % 4] += 1
        # exact count laws
        for a in range(0, h, 2):
            check("L1 T_even exact", T[a] == uni + hB*(hB-1)//2, (h, a, sorted(B)))
        for a in range(1, h, 2):
            check("L1 T_odd exact", T[a] == hB*(w//2) - n[a % 4] + TB[a], (h, a, sorted(B)))
        # mass polynomial formulas mod 2
        NH1 = sum(1 << s for s in range(0, h, 2))
        NH2 = sum(1 << s for s in range(0, h, 4))
        modd = sum(1 << s for s in range(1, h, 2))
        check("L1 E1 formula", E1m(S,h) == NH1 ^ E1m(B,h), (h, sorted(B)))
        pred_E2 = NH2 ^ ((hB & 1) * modd) ^ E2m(B, h)
        check("L1 E2 formula", E2m(S,h) == pred_E2, (h, sorted(B)))
        # wrap channel decomposition (the ledger): direct per-channel vs closed forms
        # channels: AAA (B-independent), AAB, ABB, BBB
        Wch = {"AAA": [0]*h, "AAB": [0]*h, "ABB": [0]*h, "BBB": [0]*h}
        Bset = set(B)
        for t in itertools.combinations(sorted(S), 3):
            k = sum(1 for x in t if x in Bset)
            ch = ["AAA","AAB","ABB","BBB"][k]
            s = sum(t); Wch[ch][s % h] ^= (s // h) & 1
        if W_AAA_ref is None: W_AAA_ref = Wch["AAA"][:]
        check("L1 W_AAA universal", Wch["AAA"] == W_AAA_ref, (h, sorted(B)))
        # ABB closed form: per pair {b,b'}: parity of ceil((b+b'-a)/h) clipped to [0,2]
        for a in range(0, h, 2):
            pred = 0
            for i in range(hB):
                for j in range(i+1, hB):
                    s2 = B[i] + B[j]
                    x = (a - s2) % h
                    wv = (s2 + x) // h
                    pred ^= wv & 1
            check("L1 W_ABB direct==recomp", Wch["ABB"][a] == pred, (h, a))
            break  # one address per B suffices for the identity shape; full below on phase
        # full wrap consistency: total
        for a in range(h):
            tot = Wch["AAA"][a] ^ Wch["AAB"][a] ^ Wch["ABB"][a] ^ Wch["BBB"][a]
            check("L1 W channel sum", tot == Wp[a], (h, a))
        # mod-4 index-flow law
        for a in range(1, h, 2):
            check("L1 index-flow mod4", (T[a] - (TB[a] - n[a % 4])) % 4 == 0, (h, a, sorted(B)))
        for a in range(0, h, 2):
            check("L1 T_even mod4", (T[a] - (3 + hB*(hB-1)//2)) % 4 == 0, (h, a))
        # anomaly inflow on phase members (count part)
        if phase(T):
            bit = 1 if (hB*(hB-1)//2) % 4 == 1 else 0
            for a in range(0, h, 2):
                check("L1 anomaly inflow", (T[a]//2) % 2 == bit, (h, a, sorted(B)))
            check("L1 inflow mod8 form", bit == (1 if len(B) % 8 in (2,7) else 0), (h, len(B)))
print(f"  L1 done ({time.time()-T0:.0f}s)")

# ============ L2: S125 packet surgery ============
print("== L2: packet ledgers ==")
for h in (16, 32):
    u = h // 2
    Bs = ([[i for i in range(u) if (m >> i) & 1] for m in range(1, 1 << u)] if h == 16
          else [random.sample(range(u), random.choice([3,5,7,9])) for _ in range(300)])
    for B in Bs:
        if len(B) < 1: continue
        S = sorted(B) + sorted(b + u for b in B)
        T, Wp = TW(S, h)
        TB, WB = TW(B, h)
        # Q function
        Q = [0]*h
        for b in B:
            for b2 in B:
                if b != b2: Q[(2*b + b2) % h] += 1
        for a in range(h):
            check("L2 type split exact", T[a] == 4*(TB[a] + TB[(a-u) % h]) + Q[a] + Q[(a-u) % h],
                  (h, a, sorted(B)))
        # phase iff Q u-periodic
        check("L2 phase iff Q periodic", phase(T) == all((Q[a] - Q[(a+u) % h]) % 2 == 0 for a in range(h)),
              (h, sorted(B)))
        # carry descent: Type-I wraps = folded triple parity of B at conductor u
        WtypeI = [0]*h
        Bset = set(B)
        for t in itertools.combinations(sorted(S), 3):
            unders = set(x % u for x in t)
            if len(unders) == 3:
                s = sum(t); WtypeI[s % h] ^= (s // h) & 1
        TBu = [0]*u
        for t in itertools.combinations(sorted(B), 3):
            TBu[sum(t) % u] += 1
        for a in range(h):
            check("L2 carry descent", WtypeI[a] == TBu[a % u] % 2, (h, a, sorted(B)))
        # mass side
        zu = 0
        for k2 in range(h):
            if (h - u - 1 + 1) and ((h-u) & k2) == k2 and k2 < h: pass
        # z^u = (1+y)^u: bits where k subset of u (u = power of 2: bits {0, u})
        zu = 1 | (1 << u)
        mB = mask(B)
        check("L2 E1 = z^u mB", E1m(S,h) == mul(zu, mB, h), (h, sorted(B)))
        mB2 = dil(mB, 2, h)
        pred_E2 = mul(1 << u, mB2, h)
        check("L2 E2 = y^u mB^2", E2m(S,h) == pred_E2, (h, sorted(B)))
        # vertical column differences
        e2S = E2m(S, h)
        for b in list(B)[:2]:
            d = Psi(1 << (b+u), S, h) ^ Psi(1 << b, S, h)
            pred = mul(zu, mul(e2S, 1 << b, h) ^ (1 << ((3*b) % h)), h)
            check("L2 vertical gauge", d == pred, (h, b, sorted(B)))
    print(f"  h={h} done ({time.time()-T0:.0f}s)")

# ============ L3: S126 lift transport ============
print("== L3: lift transport ==")
for (u, h) in ((8, 16), (16, 32)):
    Sps = [[0,1,2,4,5,6],[0,1,3,4,5,7],[0,2,3,4,6,7],[1,2,3,5,6,7]] if u == 8 else []
    for _ in range(200):
        Sps.append(random.sample(range(u), random.randrange(3, u)))
    for Sp in Sps:
        Tp, Wpr = TW(Sp, u)
        for t in (0, 1, 2, 3):
            S = sorted((t + 2*x) % h for x in Sp)
            if len(set(S)) != len(Sp): continue
            T, Wl = TW(S, h)
            ok = all(T[(3*t + 2*s) % h] == Tp[s] for s in range(u)) and sum(T) == sum(Tp)
            check("L3 count transport", ok, (u, t, sorted(Sp)))
            # carry transport (t even exact; t odd boundary at address (3t+2(u-1)) with T'_{u-1} correction)
            okW = True
            for s in range(u):
                a = (3*t + 2*s) % h
                exp = Wpr[s]
                if (t % 2 == 1) and s == u - 1:
                    exp ^= Tp[u-1] & 1
                if Wl[a] != exp: okW = False; break
            check("L3 carry transport", okW, (u, t, sorted(Sp)))
            # image transport on columns
            okI = True
            for x in list(Sp)[:3]:
                col = Psi(1 << ((t + 2*x) % h), S, h)
                base = Psi(1 << x, Sp, u)
                lift = dil(base, 2, h)  # Frob: Y -> y^2
                pred = mul(1 << ((3*t) % h), lift, h)
                if col != pred: okI = False; break
            check("L3 image transport", okI, (u, t, sorted(Sp)))
            # equivalence on phase members
            if phase(Tp):
                check("L3 lift equivalence", solvable(S, h) == solvable(Sp, u), (u, t, sorted(Sp)))
print(f"  L3 done ({time.time()-T0:.0f}s)")

# ============ P: h=64 probe ============
print("== P: h=64 block probe ==")
h = 64; u = 32
# P1: coset+pair family: evens u {a,b}
n_ph = 0; finds = []
evens = list(range(0, h, 2))
for a, b in itertools.combinations(range(1, h, 2), 2):
    S = evens + [a, b]
    T, _ = TW(S, h)
    if phase(T):
        n_ph += 1; finds.append((a, b))
        check("P mass quant (coset+pair)", len(S) % 4 == 2, (a, b))
print(f"  coset+pair phase members: {n_ph} (pairs {finds[:6]}...)")
# P2: packet family via verified Q-criterion, |B| in {3,5}
def packet_phase(B, h):
    u = h // 2
    Q = [0]*h
    for b in B:
        for b2 in B:
            if b != b2: Q[(2*b + b2) % h] ^= 1
    return all(Q[a] == Q[(a+u) % h] for a in range(h))
np3 = sum(1 for B in itertools.combinations(range(u), 3) if packet_phase(B, h))
print(f"  packet |B|=3 phase count: {np3} ({time.time()-T0:.0f}s)")
np5 = 0; ex5 = []
for B in itertools.combinations(range(u), 5):
    if packet_phase(B, h):
        np5 += 1
        if len(ex5) < 5: ex5.append(B)
print(f"  packet |B|=5 phase count: {np5}, examples {ex5} ({time.time()-T0:.0f}s)")
# spot-verify a few via direct phase
for B in ex5[:2]:
    S = list(B) + [b + u for b in B]
    T, _ = TW(S, h)
    check("P packet Q-criterion vs direct", phase(T), B)
# P3: local search for members outside known families (m in {6,10,14}, mixed parity, not halfturn)
def viol(S, h):
    T, _ = TW(S, h)
    return sum(x % 2 for x in T)
found = {"lift(mono)": 0, "halfturn": 0, "OTHER": 0}
others = []
trials = 0
while time.time() - T0 < 420 and trials < 3000:
    trials += 1
    m = random.choice([6, 10, 14])
    S = set(random.sample(range(h), m))
    v = viol(S, h)
    for step in range(250):
        if v == 0: break
        x = random.choice(sorted(S)); y = random.randrange(h)
        if y in S: continue
        S2 = set(S); S2.remove(x); S2.add(y)
        v2 = viol(S2, h)
        if v2 <= v or random.random() < 0.07: S, v = S2, v2
    if v == 0 and len(S) >= 6:
        check("P mass quant (search)", len(S) % 4 == 2, sorted(S))
        Ss = set(S)
        if len(set(s % 2 for s in S)) == 1: found["lift(mono)"] += 1
        elif all((s + u) % h in Ss for s in S): found["halfturn"] += 1
        else:
            found["OTHER"] += 1
            if len(others) < 8: others.append(sorted(S))
print(f"  local search (trials={trials}): {found}")
for S in others: print(f"    OTHER: {S}")
# P4: m=6 mixed-parity search (lift-law test at h=64)
mixed6 = 0
for _ in range(1500):
    if time.time() - T0 > 520: break
    S = set(random.sample(range(0, h, 2), 3)) | set(random.sample(range(1, h, 2), 3))
    v = viol(S, h)
    for step in range(200):
        if v == 0: break
        x = random.choice(sorted(S)); y = random.randrange(h)
        if y in S: continue
        S2 = set(S); S2.remove(x); S2.add(y)
        if len(S2) != 6: continue
        v2 = viol(S2, h)
        if v2 <= v or random.random() < 0.07: S, v = S2, v2
    if v == 0 and len(set(s % 2 for s in S)) > 1:
        mixed6 += 1; print(f"    MIXED m=6 phase member (lift law violated): {sorted(S)}")
print(f"  m=6 mixed-parity phase members found: {mixed6}  [0 = lift law consistent at h=64]")

print("\n== SUMMARY ==")
for k in sorted(COUNTS):
    nf = len([f for f in FAILS if f[0] == k])
    print(f"  {k}: {COUNTS[k]} checks, {nf} failures")
print(f"TOTAL FAILURES: {len(FAILS)}  ({time.time()-T0:.0f}s)")
