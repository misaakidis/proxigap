# S134: rungs 4-7 and the generalized rung, machine-assisted (optimized).
# Reformulation: rungs 0..2^j-1  <=>  multiset-phase of the fold at conductor c = 2^j.
# With mu_r = eps_r + 2 nu_r (+4...), the fold's phase conditions mod 2 are AFFINE in nu:
#   N_a(eps,nu) = sum_{r<r'<r'', r+r'+r''=a} e_r e_r' e_r''
#               + sum_r nu_r * [ sum_{r'!=r, 2r+r'=a} eps_{r'} + eps_r [3r=a] ]   (mod 2)
# Branch (Sum mu = M mod 4): Sum_int(eps) = M mod 2, and Sum(nu) = (M - Sum eps)/2 mod 2.
# Ladder claim (M=0 branch): only eps = 0 is solvable. Octave step: eps c-periodic.

import itertools, time
T0 = time.time()

def precompute(c):
    trip = [[] for _ in range(c)]           # triples (r<r'<r'') by sum class
    for t in itertools.combinations(range(c), 3):
        trip[sum(t) % c].append(t)
    paircoef = [[[] for _ in range(c)] for _ in range(c)]  # paircoef[a][r] = list of r' (r'!=r, 2r+r'=a)
    for r in range(c):
        for rp in range(c):
            if rp != r:
                paircoef[(2*r + rp) % c][r].append(rp)
    tri3 = [[r for r in range(c) if (3*r) % c == a] for a in range(c)]
    return trip, paircoef, tri3

def analyze(c, eps, M, pre):
    trip, paircoef, tri3 = pre
    se = sum(eps)
    if (M - se) % 2:
        return None
    rows, consts = [], []
    for a in range(c):
        const = 0
        for t in trip[a]:
            const ^= eps[t[0]] & eps[t[1]] & eps[t[2]]
        row = 0
        for r in range(c):
            bit = 0
            for rp in paircoef[a][r]:
                bit ^= eps[rp]
            if r in tri3[a]:
                bit ^= eps[r]
            if bit:
                row |= 1 << r
        rows.append(row); consts.append(const)
    rows.append((1 << c) - 1); consts.append(((M - se) // 2) % 2)
    basis = []
    for i, (v, cst) in enumerate(zip(rows, consts)):
        combo = 1 << i
        for bv, bc, bcombo in basis:
            hb = bv.bit_length() - 1
            if (v >> hb) & 1:
                v ^= bv; cst ^= bc; combo ^= bcombo
        if v:
            basis.append((v, cst, combo)); basis.sort(reverse=True)
        elif cst:
            return ("UNSAT", combo)
    return ("SAT", None)

def run(c, eps_list, M, label, show=3):
    pre = precompute(c)
    sat, unsat, certs = [], 0, {}
    for eps in eps_list:
        res = analyze(c, eps, M, pre)
        if res is None: continue
        if res[0] == "SAT": sat.append(eps)
        else:
            unsat += 1
            supp = tuple(i for i in range(c + 1) if (res[1] >> i) & 1)
            certs[supp] = certs.get(supp, 0) + 1
    print(f"c={c} M={M} ({label}): SAT={len(sat)}, UNSAT={unsat} [{time.time()-T0:.0f}s]")
    for e in sat[:6]: print(f"    SAT eps={e}")
    for supp, cnt in sorted(certs.items(), key=lambda kv: -kv[1])[:show]:
        print(f"    cert address-set {supp} x{cnt}")

print("== BASE c=4, all eps ==")
for M in (0, 1, 2, 3):
    run(4, list(itertools.product((0,1), repeat=4)), M, "all")

print("\n== STEP c=8, eps 4-periodic ==")
per8 = [e + e for e in itertools.product((0,1), repeat=4)]
for M in (0, 1, 2):
    run(8, per8, M, "4-periodic")

print("\n== STEP c=16, eps 8-periodic ==")
per16 = [e + e for e in itertools.product((0,1), repeat=8)]
for M in (0, 1, 2):
    run(16, per16, M, "8-periodic")

print("\n== STEP c=32, eps 16-periodic (M=0 only) ==")
per32 = [e + e for e in itertools.product((0,1), repeat=16)]
run(32, per32, 0, "16-periodic", show=5)

# set-level validation at h=16, exhaustive, fast: v >= 4 / v >= 8 via low z-coefficients
print("\n== SET-LEVEL VALIDATION h=16 ==")
h = 16
viol = {4: 0, 8: 0}; tested = {4: 0, 8: 0}
for Sm in range(1, 1 << h):
    S = [s for s in range(h) if (Sm >> s) & 1]
    if len(S) < 3 or len(S) % 4 != 0: continue
    N = 0
    for t in itertools.combinations(S, 3):
        N ^= 1 << (sum(t) % h)
    if N == 0: continue  # full phase (none expected for m=0 mod 4; skip)
    # z-coefficients: [z^n] = parity of #{a in supp N : n subset a}
    def zc(n):
        s, NN = 0, N
        a = 0
        while NN:
            if NN & 1 and (a & n) == n: s ^= 1
            NN >>= 1; a += 1
        return s
    if all(zc(n) == 0 for n in range(4)):
        tested[4] += 1
        cnt = [0]*4
        for x in S: cnt[x % 4] += 1
        if any(cc % 2 for cc in cnt):
            viol[4] += 1
            if viol[4] <= 3: print(f"  VIOLATION mod-4: {S}")
        if all(zc(n) == 0 for n in range(4, 8)):
            tested[8] += 1
            cnt = [0]*8
            for x in S: cnt[x % 8] += 1
            if any(cc % 2 for cc in cnt):
                viol[8] += 1
                if viol[8] <= 3: print(f"  VIOLATION mod-8: {S}")
print(f"  m=0mod4, v>=4: {tested[4]} sets, mod-4 violations: {viol[4]}")
print(f"  m=0mod4, v>=8: {tested[8]} sets, mod-8 violations: {viol[8]}")
print(f"done [{time.time()-T0:.0f}s]")
