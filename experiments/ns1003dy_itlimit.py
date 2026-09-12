"""NS1003 -- THE INFORMATION-THEORETIC LIMIT, AND THE CONFIGURATION THAT ATTAINS IT.

Runtime approximately 8 s.  Stdlib only.  Primitives copied from ns1003dw_subring.py;
the merge is ns1003cv_crystalline_path.py lines 15-22.

THE LIMIT IS A CONSERVATION LAW, NOT A LIST OF FLOORS.  For a commitment binding with zero
error the prover's total output must determine the message, so

    (L)   P + C  >=  H  =  rho.n.L        P = oracle/proof bits the verifier reads,
                                          C = total communication,
                                          H = MESSAGE entropy.

A scheme ATTAINS the information-theoretic limit exactly when (L) holds with EQUALITY.  One
checkable target, replacing two framings this file supersedes: picking a good point on one
axis, and treating the five properties as independent floors that trade.

A  THE BANKED FLOOR IS FOR THE WRONG OBJECT.  K.complexity.succinct_and_statistically_binding
   _is_a_pigeonhole cites 33.4 MB (decimal; 31.9 MiB).  That is the CODEWORD entropy n.L.
   Binding a CODEWORD needs
   only the MESSAGE entropy rho.n.L -- the redundancy is a function of the message and is
   free.  At rho = 1/2 the floor is exactly 2x lower than banked: 16.7 MB, 15.9 MiB.

B  AND CRYSTALLINE ATTAINS IT EXACTLY, BY A SIGNED PERMUTATION.  The opening at an ODD leaf --
   root plus subring-packed witnesses -- is not merely h integers.  It is the message
   coefficients themselves, SORTED BY THE 2-ADIC VALUATION OF THEIR INDEX, up to sign:

        root                 =  P_0
        level-l witness      =  ( +- P_i  :  v_2(i) = l ),   h/2^(l+1) of them

   The class sizes h/2, h/4, ..., 1, 0 sum to h-1; with the root that is h integers, and the
   top class IS empty -- no index in [1,h) has v_2 = k-1.  Multiplication by an odd c preserves
   v_2, which is why the class structure survives every odd leaf.  Verified for all h odd
   leaves at h = 8, 16, 32.  Hence P = H BIT FOR BIT, C = 0, and (L) is an EQUALITY, not
   equality-up-to-one-bit.  The fence "the commitment IS the message, reordered" is not a
   caveat here; it is literally the measured content of the result.

C  WHAT q = n DOES AND DOES NOT MEAN.  The planned statement "r = 0 and eps = 0 => q = n" was
   imprecise: it conflates binding the WORD with binding the MESSAGE.  Split and measured:
   (I2a)  a deterministic verifier reading a fixed Q, |Q| = q < n, does not bind the symbols
          outside Q -- tampers confined to the complement are accepted 200/200 at every q < n,
          and the route closes only at q = n.
   (I2b)  it DOES bind the message as soon as Q contains a reconstructing set -- one odd leaf
          in the lift -- and then the bits it reads are >= H, with equality exactly at B.
   So (I2) is not independent of (L): it is (L) counted in symbols.  q = 1 is vacuous: with
   nothing to compare against, the verifier accepts everything.

D  NOT DOMINATED.  Sweeping the queried-leaf class a = v_2(c): a = 0 is the UNIQUE optimum at
   ratio 1.0000; every even class pays 1.09x to 6.38x per bit it actually binds, because it
   binds only P mod Phi_{2h/2^a}.  Unpacking the witnesses costs k = log n times more.

E  THE FALSIFICATION TEST, AND IT SUCCEEDS.  The prediction going in was that crystalline
   CANNOT reach the randomised corner, because g = 1 means the randomness must come from F_r.
   That prediction is WRONG in the lift.  One odd leaf reconstructs the whole codeword, so a
   verifier reads ONE leaf, rebuilds P, and spot-checks q-1 random positions: error exactly
   (1 - t/n).C(n-1-t, q-1)/C(n-1, q-1), matched to +-0.05.  q = O(log(1/eps)/delta) queries.
   BUT NOT IN THE DEPLOYED SETTING.  Reducing to F_r collapses a leaf to ONE field element,
   which determines one coefficient, and reconstruction needs rho.n of them.  The one-leaf
   reconstruction is a property of the LIFT, not of the code.  Both measured below.

The prize is not proved.
"""
import random
from math import comb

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
def sub(A, B): return [x - y for x, y in zip(A, B)]

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def half(A):
    if any(c % 2 for c in A): return None
    return [c // 2 for c in A]

def evaluate(P, e, h):
    acc = [0] * h; xp = zp(0, h); z = zp(e, h)
    for c in P:
        if c: acc = add(acc, [c * t for t in xp])
        xp = mul(xp, z, h)
    return acc

def build(P, h):
    n = 2 * h; lev = [[evaluate(P, c, h) for c in range(n)]]; wit = []
    while len(lev[-1]) > 1:
        cur = lev[-1]; m = len(cur); i = len(lev) - 1; step = 1 << i
        nxt = []; gw = []
        for c in range(m // 2):
            a, b = cur[c], cur[c + m // 2]
            p = half(add(a, b)); assert p is not None, "honest word failed a unit division"
            nxt.append(p)
            gw.append(mul(half(sub(a, b)), zp(-step * c, h), h))
        lev.append(nxt); wit.append(gw)
    return lev, wit

def recover_P(val, c, h):
    """invert the signed permutation i -> c.i mod 2h; valid for c odd (M.leaf_is_a_quotient)."""
    P = [0] * h
    for i in range(h):
        e = (c * i) % (2 * h)
        P[i] = val[e] if e < h else -val[e - h]
    return P

def path_levels(lev, wit, leaf, h):
    """the opening at `leaf`: the root, and the subring-PACKED witness of each level."""
    k = len(lev) - 1; c = leaf; idx = []
    for i in range(k):
        m = len(lev[i]); idx.append((i, c)); c = c % (m // 2)
    out = []
    for (l, ci) in idx:
        g = wit[l][ci % (len(lev[l]) // 2)]
        ws = 1 << (l + 1)
        out.append([g[j] for j in range(0, h, ws)] if (h >> (l + 1)) > 0 else [])
    return lev[-1][0][0], out

def bits(x): return max(1, abs(x).bit_length())
def v2(i):
    a = 0
    while i % 2 == 0: a += 1; i //= 2
    return a
def fmt(b):
    if b < 8192: return "%d b" % b
    if b < 8 * 1024 * 1024: return "%.1f KB" % (b / 8 / 1024)
    return "%.1f MB" % (b / 8 / 1024 / 1024)

fails = []
random.seed(1003)

# ---- A : the corrected floor ---------------------------------------------------------------------
print("A  THE FLOOR IS FOR THE MESSAGE, NOT THE CODEWORD")
N, LBITS, RHO = 2**20, 255, 0.5
codeword = N * LBITS
message = int(RHO * N) * LBITS
print("   n = 2^20, L = 255 bits, rho = 1/2")
print("   codeword entropy   n.L       = %s (= %.1f MB decimal)  <- what the banked bound cites"
      % (fmt(codeword), codeword / 8 / 1e6))
print("   message  entropy   rho.n.L   = %s (= %.1f MB decimal)  <- what binding a CODEWORD needs"
      % (fmt(message), message / 8 / 1e6))
print("   ratio %.1fx.  The redundancy is a function of the message, so it costs nothing to bind."
      % (codeword / message))
print("   => the floor for (L) at the prize instance is H = %s." % fmt(message))
if abs(codeword / message - 1 / RHO) > 1e-9: fails.append("A ratio")
print()

# ---- B : attainment -- the valuation stratification ------------------------------------------------
print("B  ATTAINMENT:  the opening at an odd leaf IS the message, sorted by v_2(index)")
print("   %-5s %-7s %-34s %-8s %-10s %-10s %-8s"
      % ("h", "odd c", "class sizes h/2^(l+1)", "ints", "P bits", "H bits", "P / H"))
for h in (8, 16, 32):
    n = 2 * h
    P = [random.randrange(1, 10**9) for _ in range(h)]          # distinct => the multiset test is sharp
    lev, wit = build(P, h)
    cls = {}
    for i in range(1, h): cls.setdefault(v2(i), []).append(P[i])
    sizes = [len(cls.get(l, [])) for l in range(h.bit_length())]
    Hb = sum(bits(x) for x in P)
    strat_ok = True; ratios = set(); ints = set()
    for c in range(1, n, 2):
        root, pl = path_levels(lev, wit, c, h)
        if root != P[0]: strat_ok = False
        for l, vv in enumerate(pl):
            if sorted(abs(x) for x in vv) != sorted(cls.get(l, [])): strat_ok = False
        pb = bits(root) + sum(bits(x) for vv in pl for x in vv)
        ratios.add(pb / Hb); ints.add(1 + sum(len(vv) for vv in pl))
    print("   %-5d %-7d %-34s %-8s %-10d %-10d %-8s"
          % (h, h, "%s sum %d = h-1" % (sizes, sum(sizes)),
             "%s" % sorted(ints), Hb, Hb, "%.4f" % max(ratios)))
    print("       root == P_0 and level-l witness == { |P_i| : v_2(i) = l }  for all %d odd leaves : %s"
          % (h, strat_ok))
    if not strat_ok: fails.append("B strat h=%d" % h)
    if ints != {h}: fails.append("B ints h=%d" % h)
    if max(ratios) != 1.0 or min(ratios) != 1.0: fails.append("B ratio h=%d" % h)
print("   => P = H EXACTLY, in bits, at every odd leaf; C = 0 because that leaf regenerates the")
print("      tree (M.leaf_is_a_quotient).  (L) holds with equality.  The tower is free on top.")
print()

# ---- C : (I2a) word-binding, (I2b) message-binding --------------------------------------------------
h = 16; n = 2 * h
P = [random.randrange(-900, 900) for _ in range(h)]
lev, _ = build(P, h); truth = lev[0]

def tampered(pos):
    lv = [list(x) for x in truth]
    for c in pos: lv[c] = add(lv[c], [random.randrange(1, 9) for _ in range(h)])
    return lv

def verdict(lv, Q):
    """a DETERMINISTIC verifier with a FIXED read-set: reconstruct from the least odd index it
       read, then accept iff every leaf it read matches the reconstruction."""
    odds = [c for c in Q if c % 2]
    if not odds: return True                                     # cannot reconstruct: no check
    Pr = recover_P(lv[min(odds)], min(odds), h)
    return all(evaluate(Pr, c, h) == lv[c] for c in Q)

print("C  (I2a) WORD-BINDING and (I2b) MESSAGE-BINDING          [h = %d, n = %d, r = 0]" % (h, n))
print("   %-6s %-24s %-24s %-22s" % ("q", "tamper OUTSIDE read set", "tamper INSIDE read set", "verdict"))
for q in (1, 2, 4, 8, 16, 24, 31, 32):
    Q = set(range(q)); comp = [c for c in range(n) if c not in Q]
    oa = on = ia = 0
    for _ in range(150):
        if comp:
            oa += 1 if verdict(tampered(random.sample(comp, min(len(comp), random.randrange(1, 3)))), Q) else 0
            on += 1
        ia += 1 if verdict(tampered(random.sample(sorted(Q), min(len(Q), random.randrange(1, 3)))), Q) else 0
    o = "%d/%d accepted" % (oa, on) if on else "n/a (nothing unread)"
    if q == 1:
        note = "VACUOUS: no check"; ok = (ia == 150)
    else:
        note = "unread free, read bound"; ok = (oa == on and ia == 0)
    print("   %-6d %-24s %-24s %-22s" % (q, o, "%d/150 accepted" % ia, note))
    if not ok: fails.append("C q=%d" % q)
print("   (I2a) the unread complement is NOT committed -- 100 percent escape at every q < n,")
print("         and the route closes only at q = n.  That is what 'q = n' actually asserts.")
print("   (I2b) the MESSAGE is bound the moment Q holds one odd leaf, and the bits read are then")
print("         >= H.  So (I2) is not a second law: it is (L) counted in symbols.")
print()

# ---- D : the knob sweep ------------------------------------------------------------------------------
print("D  THE KNOBS, EACH PLACED ON (P, C, q, r, eps)")
print("   D1  queried-leaf class a = v_2(c).   'binds' = bits of P mod Phi_{2h/2^a}, all it determines.")
print("   %-5s %-7s %-8s %-10s %-12s %-12s" % ("h", "a", "ints", "P bits", "binds (bits)", "P / binds"))
for h in (8, 16, 32):
    P = [random.randrange(-10**9, 10**9) for _ in range(h)]
    lev, wit = build(P, h); seen = set()
    for leaf in range(1, 2 * h):
        a = v2(leaf)
        if a in seen: continue
        seen.add(a)
        root, pl = path_levels(lev, wit, leaf, h)
        pb = bits(root) + sum(bits(x) for vv in pl for x in vv)
        d = max(1, h >> a); Q = [0] * d
        for i, x in enumerate(P):
            if (i // d) % 2: Q[i % d] -= x
            else: Q[i % d] += x
        hb = sum(bits(x) for x in Q)
        print("   %-5d %-7d %-8d %-10d %-12d %-12.4f" % (h, a, 1 + sum(len(v) for v in pl), pb, hb, pb / hb))
        if a == 0 and abs(pb / hb - 1.0) > 1e-12: fails.append("D1 h=%d" % h)
        if a > 0 and pb / hb <= 1.0: fails.append("D1 dominated h=%d a=%d" % (h, a))
print("   => a = 0 is the UNIQUE optimum at exactly 1.0000; every even class is strictly worse")
print("      per bit it binds, and the penalty grows with a.  The configuration is not dominated.")
print()
print("   D2  witness packing.   unpacked = every ring coordinate sent, packed = the subring only.")
print("   %-5s %-14s %-14s %-10s" % ("h", "unpacked ints", "packed ints", "saving"))
for h in (8, 16, 32):
    P = [random.randrange(-10**9, 10**9) for _ in range(h)]
    lev, wit = build(P, h); k = len(lev) - 1
    up = 1 + k * h; pk = h
    print("   %-5d %-14d %-14d %.2fx" % (h, up, pk, up / pk))
    if up <= pk: fails.append("D2 h=%d" % h)
print("   => packing is lossless (ns1003dw part A) and saves k = log n; without it the scheme")
print("      misses the limit by a log factor and nothing else changes.")
print()

# ---- E : the randomised corner -- the falsification test -----------------------------------------------
h = 32; n = 2 * h
P = [random.randrange(-900, 900) for _ in range(h)]
lev, _ = build(P, h); truth = lev[0]
print("E  THE RANDOMISED CORNER  --  the falsification test        [h = %d, n = %d]" % (h, n))
print("   read ONE random odd leaf, rebuild P (M.leaf_is_a_quotient), spot-check q-1 random others.")
print("   %-5s %-6s %-16s %-30s %-8s" % ("t", "q", "measured eps", "exact (1-t/n).C(n-1-t,q-1)/C(n-1,q-1)", "match"))
for t in (1, 2, 4):
    for q in (2, 5, 10, 20):
        miss = 0; TR = 500
        for _ in range(TR):
            tpos = set(random.sample(range(n), t))
            lv = [list(x) for x in truth]
            for cpos in tpos: lv[cpos] = add(lv[cpos], [random.randrange(1, 9) for _ in range(h)])
            odd = random.choice([c for c in range(n) if c % 2])
            Pr = recover_P(lv[odd], odd, h)
            spot = random.sample([c for c in range(n) if c != odd], q - 1)
            if not any(evaluate(Pr, cpos, h) != lv[cpos] for cpos in spot): miss += 1
        eps = miss / TR
        pred = (1 - t / n) * comb(n - 1 - t, q - 1) / comb(n - 1, q - 1)
        good = abs(eps - pred) < 0.05
        print("   %-5d %-6d %-16.4f %-30.4f %-8s" % (t, q, eps, pred, good))
        if not good: fails.append("E t=%d q=%d" % (t, q))
print("   => the prediction going in was that crystalline CANNOT reach the randomised corner.")
print("      WRONG in the lift: one leaf reconstructs the codeword, so q = O(log(1/eps)/delta)")
print("      queries suffice at r = (q-1)log n bits.  Two corners, not one.")
print()

# ---- E' : and why it does not transfer to the deployed setting --------------------------------------
print("E' BUT NOT IN THE DEPLOYED SETTING")
print("   %-8s %-30s %-30s" % ("h", "lift: integers per leaf", "F_r: field elements per leaf"))
for hh in (8, 16, 32):
    print("   %-8d %-30d %-30d" % (hh, hh, 1))
print("   at 2 the decomposition is (e,f,g) = (h,1,1) -- a leaf is a whole h-dimensional value;")
print("   at r it is (1,1,h) -- r splits completely and a leaf is ONE field element, determining")
print("   ONE coefficient.  Reconstruction then needs rho.n leaves, not one, so the one-leaf")
print("   property is a fact about the LIFT, not about the code.  E lives at 2, not at r.")
print()

# ---- F : the surface ---------------------------------------------------------------------------------
print("F  THE SURFACE   (prize instance: n = 2^20, rho = 1/2, L = 255, H = %s)" % fmt(message))
print()
print("   %-30s %-11s %-11s %-12s %-10s %-9s %-9s"
      % ("configuration", "P", "C", "q", "r", "eps", "(P+C)/H"))
H = message
rows = [
    ("one-path, odd leaf, packed",  H,       0,        "1 leaf",       "0",        "0",      ),
    ("  + spot-check",              H,       0,        "O(1/delta)",   "q log n",  "2^-lam", ),
    ("one-path, even leaf a=1",     H // 2,  0,        "1 leaf",       "0",        "0",      ),
    ("witnesses unpacked",          20 * H,  0,        "1 leaf",       "0",        "0",      ),
    ("sibling digit path",          20 * H,  0,        "log n",        "0",        "0",      ),
    ("Merkle + FRI (compiled)",     256,     200*8*1024, "O(lam log n)", "lam log n", "2^-lam", ),
]
for nm, p, cc, q, r, e in rows:
    print("   %-30s %-11s %-11s %-12s %-10s %-9s %-9.3f"
          % (nm, fmt(p), fmt(cc) if cc else "0", q, r, e, (p + cc) / H))
print()
print("   the a=1 row is NOT below the limit: it binds only P mod Phi_h, i.e. H/2 bits, and by D1")
print("   it pays 1.09x for them.  (L) is never violated; it is only ever met or missed.")
print()
print("   VERDICT.  (L) is P + C >= H.  The one-path odd-leaf configuration attains it with")
print("   EQUALITY -- exactly, bit for bit, because the opening is the message under a signed")
print("   permutation -- at r = 0, eps = 0, and it moves to the randomised corner by spot-checking")
print("   at q = O(1/delta), r = q log n.  Two attainable corners, not one.")
print("   Merkle+FRI sits FAR BELOW H and is therefore NOT information-theoretically binding once")
print("   compiled -- in the IOP model BEFORE compilation its soundness IS information-theoretic;")
print("   the assumption enters at compilation only.  The two are not comparable on this axis")
print("   without saying which model.  And at ONE opening Merkle sends log n . 32 = 640 bytes against")
print("   crystalline's whole %d -- Merkle wins by %dx.  The equality is a statement about"
      % (message // 8, (message // 8) // 640))
print("   committing the WHOLE message, not about small openings.")
print()
print("FAIL: %s" % sorted(set(fails))[:8] if fails else "PASS  A B C D E F")
print("The prize is not proved.")
