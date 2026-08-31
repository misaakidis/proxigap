# S118: verification pass of the local-frame arc (S109-S117) + the dark-equation audit
# + mechanism probes. Every check names the claim; failures print counterexamples and
# are tallied (falsify one named line, never silently).
#
# PART A  the reduction-chain audit (exact, per configuration):
#   (A1) c_a = T_a - 2*O_a          [signed class = counts minus twice odd-parity count]
#   (A2) O_a = W_a + [PsiBar(G)]_a  (mod 2)   [the operator computes the spin part;
#                                              W = wrap/carry parity -- the fresh S118 form]
#   (A3) phase <=> all T_a even;  dark <=> (phase and F_a = O_a mod 2 for all a)
#   (A4) darkness census (expect zero among pair-free -- base safety)
#   (A5) the S116 form WITHOUT W: does PsiBar(G) = F alone characterize dark? (audit)
# PART B  local-frame identities (S111-S114, S116)
# PART C  depth-weight bound + extremal classification (exhaustive h=16)
# PART D  shell-0 exclusion (exhaustive h=16, h=32) + shell-1 probe (prediction)
# PART E  shadow-level solvability + certificate probes (mechanism understanding)

import itertools, random
from math import comb

random.seed(118)
FAILS = []
COUNTS = {}

def tally(name):
    COUNTS[name] = COUNTS.get(name, 0) + 1

def check(name, cond, info=""):
    tally(name)
    if not cond:
        FAILS.append((name, str(info)[:200]))
        if len([f for f in FAILS if f[0] == name]) <= 3:
            print(f"  FAIL {name}: {info}")

# ---------- F2[y]/(y^h-1) as bitmasks ----------
def mask_mod(h):
    return (1 << h) - 1

def mul(f, g, h):
    res, a, M = 0, 0, mask_mod(h)
    while f:
        if f & 1:
            res ^= ((g << a) & M) | (g >> (h - a) if a else 0)
        f >>= 1
        a += 1
    return res & M

def dil(f, k, h):
    res = 0
    for a in range(h):
        if (f >> a) & 1:
            res ^= 1 << ((a * k) % h)
    return res

def zcoef(f, n, h):
    c = 0
    for a in range(n, h):
        if (f >> a) & 1 and (a & n) == n:
            c ^= 1
    return c

def zdepth(f, h):
    if f == 0:
        return None
    for n in range(h):
        if zcoef(f, n, h):
            return n
    return None

def zpow(n, h):  # z^n = (1+y)^n as bitmask
    res = 0
    for k in range(h):
        if (n & k) == k:  # C(n,k) odd (Lucas), k <= n automatically
            res ^= 1 << (k % h)
    return res

def E1m(S, h): return sum(1 << s for s in S)

def E2m(S, h):
    res, Sl = 0, sorted(S)
    for i in range(len(Sl)):
        for j in range(i + 1, len(Sl)):
            res ^= 1 << ((Sl[i] + Sl[j]) % h)
    return res

def E3m(S, h):
    res = 0
    for t in itertools.combinations(sorted(S), 3):
        res ^= 1 << (sum(t) % h)
    return res

def PsiBar(G, S, h):
    return mul(E2m(S, h), G, h) ^ mul(E1m(S, h), dil(G, 2, h), h) ^ dil(G, 3, h)

def TWO(S, G, h):
    """T_a counts, W_a wrap parity, O_a odd-signed count (ints), per shadow triple."""
    T = [0] * h; W = [0] * h; O = [0] * h
    Sl = sorted(S)
    for t in itertools.combinations(Sl, 3):
        s = sum(t); a = s % h; w = s // h
        g = sum((G >> x) & 1 for x in t)
        T[a] += 1
        W[a] ^= (w & 1)
        if (w + g) & 1:
            O[a] += 1
    return T, W, O

def exact_c(config, h):
    """config: dict s->spin; exact signed class c_s = N_s - N_{s+h} at conductor 2h."""
    ts = [s + h * g for s, g in config.items()]
    N = [0] * (2 * h)
    for t in itertools.combinations(ts, 3):
        N[sum(t) % (2 * h)] += 1
    return [N[s] - N[s + h] for s in range(h)]

# ---------- PART A ----------
def audit_config(config, h):
    S = sorted(config)
    G = sum(1 << s for s, g in config.items() if g)
    c = exact_c(config, h)
    T, W, O = TWO(S, G, h)
    # A1
    check("A1 c=T-2O", all(c[a] == T[a] - 2 * O[a] for a in range(h)),
          (h, S, G, c, T, O))
    # A2
    PG = PsiBar(G, S, h)
    check("A2 O=W+PsiG mod2",
          all((O[a] - W[a] - ((PG >> a) & 1)) % 2 == 0 for a in range(h)),
          (h, S, G))
    phase = all(x % 2 == 0 for x in c)
    dark = all(x % 4 == 0 for x in c)
    check("A3 phase<=>T even", phase == all(t % 2 == 0 for t in T), (h, S, G))
    if phase:
        F = [(T[a] // 2) % 2 for a in range(h)]
        eqW = all((F[a] + W[a] + ((PG >> a) & 1)) % 2 == 0 for a in range(h))
        check("A3 dark<=>eq(with W)", dark == eqW, (h, S, G, dark, eqW))
        eq_noW = all((F[a] + ((PG >> a) & 1)) % 2 == 0 for a in range(h))
        if eq_noW != dark:
            tally("A5 noW-form WRONG here")
        else:
            tally("A5 noW-form agrees here")
    return phase, dark

def part_A():
    print("== PART A: reduction-chain audit ==")
    h = 8
    n_phase = n_dark = 0
    for states in itertools.product(range(3), repeat=h):
        config = {s: st - 1 for s, st in enumerate(states) if st}  # st=1 -> spin0, st=2 -> spin1
        if len(config) < 3:
            continue
        ph, dk = audit_config(config, h)
        n_phase += ph; n_dark += dk
    print(f"  h=8 exhaustive (3^8): phase configs={n_phase}, dark={n_dark}")
    check("A4 no dark pair-free (h=8)", n_dark == 0, n_dark)
    h = 16
    n_phase = n_dark = 0
    for _ in range(12000):
        config = {}
        for s in range(h):
            r = random.randrange(3)
            if r:
                config[s] = r - 1
        if len(config) < 3:
            continue
        ph, dk = audit_config(config, h)
        n_phase += ph; n_dark += dk
    print(f"  h=16 sampled 12000: phase={n_phase}, dark={n_dark}")
    check("A4 no dark pair-free (h=16 sample)", n_dark == 0, n_dark)

# ---------- PART B ----------
def part_B():
    print("== PART B: local-frame identities ==")
    for h in (8, 16, 32):
        kappa = h.bit_length() - 1
        # z^{h-2^t} = N_{H_t}
        for t in range(1, kappa):
            NH = sum(1 << s for s in range(0, h, 1 << t))
            check("B1 z^{h-2^t}=N_Ht", zpow(h - (1 << t), h) == NH, (h, t))
        # full ring: z^{h-1} = all-ones
        check("B1 z^{h-1}=full", zpow(h - 1, h) == mask_mod(h), h)
        # kernel monomials: (sigma3-1) z^{h-2^v} = 0
        for v in range(0, kappa):
            f = zpow(h - (1 << v), h)
            check("B2 kernel monomial", dil(f, 3, h) ^ f == 0, (h, v))
        # jump law
        for n in range(1, h):
            f = zpow(n, h)
            d = zdepth(dil(f, 3, h) ^ f, h)
            v2 = (n & -n).bit_length() - 1
            expect = n + (1 << v2)
            if expect < h:
                check("B3 jump law", d == expect, (h, n, d, expect))
            else:
                check("B3 jump law (kernel)", d is None, (h, n, d))
        # charge closed form C_j
        for j in range(0, kappa - 1):
            Cj = 0
            for u in range(1, 1 << (kappa - j), 2):
                Cj ^= 1 << (((1 << j) * u) % h)
            check("B4 C_j closed form",
                  Cj == (zpow(h - (1 << (j + 1)), h) ^ zpow(h - (1 << j), h)), (h, j))
        # address ultrametric
        for _ in range(200):
            a, b = random.randrange(h), random.randrange(h)
            if a == b: continue
            d = zdepth((1 << a) ^ (1 << b), h)
            v2 = ((a - b) & -(a - b)).bit_length() - 1
            check("B5 v(y^a+y^b)=2^{v2}", d == (1 << v2), (h, a, b, d))
        # dependency lemma: sum_x PsiBar(y^x) = E3bar(S)
        for _ in range(120):
            S = [s for s in range(h) if random.random() < 0.5]
            if len(S) < 3: continue
            tot = 0
            for x in S:
                tot ^= PsiBar(1 << x, S, h)
            check("B6 dependency", tot == E3m(S, h), (h, S))
        # coset calculus: e3(coset of H_t) = m_{3A}
        for t in range(1, kappa - 1):
            c = random.randrange(1 << t)
            A = list(range(c, h, 1 << t))
            m3A = sum(1 << ((3 * a) % h) for a in A)
            # as sets 3A is a permutation of the coset 3c+H
            m3A = 0
            for a in A:
                m3A ^= 1 << ((3 * a) % h)
            check("B7 e3(coset)=m_3A", E3m(A, h) == m3A, (h, t, c))
    # S116 integer identity: p3 - e1e2 - e1^3 = -9 e3 - 4 Q  (in Z[y]/(y^h-1))
    for h in (8, 16):
        for _ in range(60):
            S = [s for s in range(h) if random.random() < 0.5]
            if len(S) < 3: continue
            p3 = [0]*h; e3 = [0]*h; Q = [0]*h; e1 = [0]*h
            for s in S: e1[s % h] += 1; p3[(3*s) % h] += 1
            for a in S:
                for b in S:
                    if a != b: Q[(2*a+b) % h] += 1
            for t in itertools.combinations(sorted(S), 3):
                e3[sum(t) % h] += 1
            def conv(u, v):
                w = [0]*h
                for i in range(h):
                    if u[i]:
                        for j in range(h):
                            if v[j]: w[(i+j) % h] += u[i]*v[j]
                return w
            e2 = [0]*h
            for i, a in enumerate(sorted(S)):
                for b in sorted(S)[i+1:]:
                    e2[(a+b) % h] += 1
            e1e2 = conv(e1, e2); e1c = conv(conv(e1, e1), e1)
            lhs = [p3[a] - e1e2[a] - e1c[a] for a in range(h)]
            rhs = [-9*e3[a] - 4*Q[a] for a in range(h)]
            check("B8 P3-E1E2-E1^3=-9E3-4Q", lhs == rhs, (h, S))

# ---------- PART C ----------
def part_C():
    print("== PART C: depth-weight bound + extremal classification (h=16 exhaustive) ==")
    h = 16
    for A in range(1, 1 << h):
        w = bin(A).count("1")
        d = zdepth(A, h)
        check("C1 depth-weight", d * w <= h * w - h, (A, w, d)) if False else None
        # v <= h - h/w  <=>  d*w <= h*(w-1)
        check("C1 depth<=h-h/w", d * w <= h * (w - 1), (bin(A), w, d))
        if w & (w - 1) == 0 and w <= h // 2 and d * w == h * (w - 1):
            # equality => coset of H_{kappa-s}: arithmetic progression step h/w
            step = h // w
            bits = [a for a in range(h) if (A >> a) & 1]
            is_coset = all(b % step == bits[0] % step for b in bits)
            check("C2 extremal=>coset", is_coset, (bin(A), w, d))
    # transparency (|S| = 0 mod 4) at h=16, sampled A
    for _ in range(300):
        S = random.sample(range(h), 8)  # |S|=8 => bit1=0, bit0=0
        for __ in range(20):
            A = [x for x in S if random.random() < 0.5]
            if not A: continue
            mA = sum(1 << a for a in A)
            im = PsiBar(mA, S, h)
            check("C3 transparency", im != 0 and zdepth(im, h) == zdepth(mA, h),
                  (S, A, zdepth(mA, h), zdepth(im, h) if im else None))

# ---------- PART D ----------
def part_D():
    print("== PART D: shell-0 exclusion + shell-1 probe ==")
    for h in (16, 32):
        odds = list(range(1, h, 2))
        n_phase_with_coset = 0
        viol = 0
        for Bbits in range(1 << (h // 2)):
            B = [odds[i] for i in range(h // 2) if (Bbits >> i) & 1]
            S = list(range(0, h, 2)) + B
            T = [0] * h
            for t in itertools.combinations(sorted(S), 3):
                T[sum(t) % h] += 1
            if all(x % 2 == 0 for x in T):
                n_phase_with_coset += 1
                if (len(S) >> 1) & 1 == 0:  # bit1(|S|) = 0 would violate the theorem
                    viol += 1
                    check("D1 shell-0 exclusion", False, (h, sorted(S)))
        if viol == 0:
            tally("D1 shell-0 exclusion"); COUNTS["D1 shell-0 exclusion"] += n_phase_with_coset
        print(f"  h={h}: phase members containing the even class: {n_phase_with_coset}, "
              f"exclusion violations: {viol}")
    # shell-1 probe at h=16: do bit1=0 phase members contain an H_2-coset {c,c+4,c+8,c+12}?
    h = 16
    found = 0; tried = 0
    for _ in range(30000):
        S = [s for s in range(h) if random.random() < 0.5]
        if len(S) < 4 or ((len(S) >> 1) & 1): continue
        T = [0] * h
        for t in itertools.combinations(sorted(S), 3):
            T[sum(t) % h] += 1
        if not all(x % 2 == 0 for x in T): continue
        tried += 1
        Sset = set(S)
        if any(all((c + 4 * k) % h in Sset for k in range(4)) for c in range(4)):
            found += 1
    print(f"  shell-1 probe (h=16): bit1=0 phase members sampled={tried}, "
          f"containing an H_2-coset={found}  [prediction target: 0 would suggest a shell-1 exclusion]")

# ---------- PART E ----------
def orbits3(h):
    seen, orbs = set(), []
    for a in range(h):
        if a in seen: continue
        o, x = [], a
        while x not in o:
            o.append(x); x = (3 * x) % h
        orbs.append(sorted(set(o))); seen.update(o)
    return orbs

def part_E():
    print("== PART E: shadow-level solvability + certificate probes ==")
    for h, iters, exhaustive in ((8, None, True), (16, 4000, False)):
        n_phase = n_solvable = 0
        cls_cover = 0
        orbs = orbits3(h)
        pool = (range(1, 1 << h) if exhaustive else
                (random.randrange(1, 1 << h) for _ in range(iters)))
        for Sm in pool:
            S = [s for s in range(h) if (Sm >> s) & 1]
            if len(S) < 3: continue
            T = [0] * h; W = [0] * h
            for t in itertools.combinations(S, 3):
                s = sum(t); T[s % h] += 1; W[s % h] ^= (s // h) & 1
            if not all(x % 2 == 0 for x in T): continue
            n_phase += 1
            SH = 0  # the source: F + W
            for a in range(h):
                if ((T[a] // 2) + W[a]) & 1: SH |= 1 << a
            cols = [PsiBar(1 << x, S, h) for x in S]
            # F2 membership: reduce SH against the column space
            basis = []
            for v in cols:
                for b in basis: v = min(v, v ^ b)
                if v: basis.append(v); basis.sort(reverse=True)
            r = SH
            for b in basis: r = min(r, r ^ b)
            if r == 0:
                n_solvable += 1
                check("E1 no solvable phase shadow", False, (h, S))
            else:
                # class-certificate probe: some orbit functional lambda_B firing?
                fired = False
                for B in orbs:
                    lam = sum(1 << b for b in B)
                    if all(bin(lam & c).count("1") % 2 == 0 for c in cols) \
                       and bin(lam & SH).count("1") % 2 == 1:
                        fired = True; break
                cls_cover += fired
        tally("E1 no solvable phase shadow"); COUNTS["E1 no solvable phase shadow"] += n_phase - 1
        print(f"  h={h}{' exhaustive' if exhaustive else f' sampled'}: phase shadows={n_phase}, "
              f"solvable (would-be-dark)={n_solvable}, class-certificate fires={cls_cover} "
              f"({(100.0*cls_cover/max(1,n_phase)):.1f}%)")
    # the S117 flaw, concretely: pivot-free top depth with nonzero image tail
    h = 16
    demo = 0
    for _ in range(2000):
        S = random.sample(range(h), 8)
        cols = [PsiBar(1 << x, S, h) for x in S]
        depths = sorted(set(zdepth(c, h) for c in cols if c))
        top_tail = any(zcoef(c, h - 1, h) for c in cols)
        if (h - 1) not in depths and top_tail:
            demo += 1
    print(f"  S117 flaw demo (h=16): members with pivot-free top depth but nonzero top tail: "
          f"{demo}/2000  [nonzero confirms the retraction was necessary]")

part_A(); part_B(); part_C(); part_D(); part_E()

print("\n== SUMMARY ==")
for k in sorted(COUNTS):
    nf = len([f for f in FAILS if f[0] == k])
    print(f"  {k}: {COUNTS[k]} checks, {nf} failures")
print(f"TOTAL FAILURES: {len(FAILS)}")
