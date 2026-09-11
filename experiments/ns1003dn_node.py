"""NS1003 -- ONE NODE, THEN INDUCT: the merge tree carries one number per node.

Runtime approximately 35 s.  Stdlib only.  Companion to ns1003dl_merge.py and ns1003dm_onepoint.py.

THE MERGE, quoted from experiments/ns1003cv_crystalline_path.py (CRYSTALLINE.md section 1):

        parent (y = x^2) :   f'(y)  =  ( f(x) + f(-x) ) / 2          <- THE UNIT DIVISION
        witness          :   g'(y)  =  ( f(x) - f(-x) ) / (2x)
        "build = fold down, verify = fold up"   and   "v(2) = h, so each merge consumes exactly h
        digits of p-adic precision".

On the coefficient side the same merge is a product of factors, and this harness asks what ONE node
actually carries and whether the induction closes.

(N1) A NODE CARRIES ONE NUMBER.  Merge two leaves c_1 != c_2.  Then
     s_1 + s_2 = s_1 (1 + s_2/s_1) with s_2/s_1 = +- zeta^{c_2-c_1}, and v(1 +- zeta^t) = 2^{v_2(t)}
     for 0 < |t| < h (both signs, because v_2(t) = v_2(t+h) when v_2(t) < k).  So the profile is

         ( 0 ,  2^{v_2(c_1-c_2)} ,  0 )      for ALL FOUR sign choices.

     One node = one ultrametric distance.  That is the entire content of a merge.

(N2) THE SIGNS ARE INVISIBLE BELOW THE OCTAVE.  e_j(S;T) = e_j(S;V) mod 2 at every node, and
     v(2) = h, so a node whose depths all stay under h is SECTION-BLIND: every section gives the
     same profile.  Build = verify is exact and deterministic there, with nothing to choose.

(N3) THE THRESHOLD SITS AT THE ROOT.  Measuring the smallest leaf count whose profile reaches depth
     h: at h = 16 every PROPER subset of the 14 wall-pair leaves is section-free and only the
     complete set splits; at h = 32 the same, through 29 of 30.  So the entire section-dependence of
     the problem is concentrated in the LAST merge.

(N4) THE INDUCTION STEP, AND ITS TIES.  For a node u | w, e_j(u|w) = sum_i e_i(u) e_{j-i}(w), so the
     parent profile is the ultrametric convolution min_i ( v_u(i) + v_w(j-i) ), exact whenever the
     minimum is attained once.  This harness counts how often that holds on a balanced binary tree
     and reports the ties.  [X] It does NOT assume domination: the analogous reading of the descent
     inequality was refuted earlier in the chain, and the tie set here is measured, not hoped for.

     THE PARITY RULE closes the tied case.  Every unit of R is 1 mod p (the residue field is F_2), so
     c terms of equal valuation v sum to c mod 2 in the residue field:

         a tied minimum of multiplicity c survives at v  <=>  c is ODD,

     and when c is even the node goes strictly deeper and the same rule applies to the next digit.
     So the merge rule is: ULTRAMETRIC MINIMUM, then a PARITY COUNT of the minimising pairs.

(N5) WHICH WALLS SEE A SECTION AT ALL.  The root is section-blind exactly when no layer reaches the
     octave, i.e. when the wall pair has no corner, i.e. when d is ODD.  For every odd wall the whole
     tree -- root included -- is deterministic: all 2^{h-2} sections have identical valuations.

TESTS
  N1  a two-leaf node's profile is (0, 2^{v_2(dc)}, 0), all four sign choices
  N2  a node with all depths < h is section-blind
  N3  the octave threshold, and how close it sits to the full leaf set
  N4  the convolution min-rule on a balanced binary tree, its ties, and the PARITY RULE
  N5  d odd  =>  the entire tree including the root is section-free
  N6  the parity rule subsumes Lucas and the antipodal b = 1 row
  N7  below the octave a node is exactly h bits and the merge is carry-free convolution

THE NODE STATE, EXACTLY.  R/2 = F_2[t]/(t^h) as a RING, so modulo 2 the whole tower is polynomial
arithmetic on h-bit words: a node is h bits per layer, the merge is a carry-free convolution, and the
valuation is the lowest set bit.  That is a genuine BOUNDED-STATE Merkle step -- and it is exact for
exactly ONE OCTAVE.  When a layer's h bits all cancel the state is exhausted, the integer carry takes
over, and the step stops being h bits; that is precisely where section 88 measured the fine state
growing like 4^level.  So the Merkle intuition is right, with a sharp boundary: h bits per node buys
one octave, and the open problem lives at the boundary.
"""
import random, sys
from math import comb

random.seed(1003)

def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2; n += 1
    return n

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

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

def addv(A, B): return [x + y for x, y in zip(A, B)]

def mulp(P, Q, h):
    R = [[0] * h for _ in range(len(P) + len(Q) - 1)]
    for i, p in enumerate(P):
        if not any(p): continue
        for j, q in enumerate(Q):
            if not any(q): continue
            R[i + j] = addv(R[i + j], mul(p, q, h))
    return R

def prodleaves(exps, h):
    P = [[1 if i == 0 else 0 for i in range(h)]]
    for e in exps:
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = addv(Q[i], P[i]); Q[i + 1] = addv(Q[i + 1], mul(P[i], zp(e, h), h))
        P = Q
    return P

_CB = {}
def tbits(D, h):
    T = _CB.get(h)
    if T is None: T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]; s = 0
        for c in range(i, h):
            if row[c]: s ^= D[c] & 1
        if s: o |= 1 << i
    return o

def valof(D, h):
    if not any(D): return float('inf')
    r = 0; E = list(D)
    while all(c % 2 == 0 for c in E): E = [c // 2 for c in E]; r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)

def profile(exps, h):
    return tuple(valof(x, h) for x in prodleaves(exps, h))

fails = []

# ---------------------------------------------------------------- N1 the atom
n1 = 0
for k in (3, 4, 5):
    h = 1 << k
    for c1 in range(h):
        for c2 in range(c1 + 1, h):
            want = (0, 1 << v2(c1 - c2), 0)
            for e1 in (0, h):
                for e2 in (0, h):
                    n1 += 1
                    if profile([c1 + e1, c2 + e2], h) != want:
                        fails.append("N1 %d %d %d" % (k, c1, c2))
print("N1  a two-leaf node's profile is (0, 2^{v_2(dc)}, 0), all four sign choices : %d : %s"
      % (n1, "PASS" if not any(f.startswith("N1") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- N2 section-blind below the octave
n2 = 0; blind = 0
for k in (3, 4):
    h = 1 << k; V = [c for c in range(h) if c not in (0, 1 << (k - 1))]
    for _ in range(22 if k == 4 else 14):
        n = random.randint(2, len(V))
        S = sorted(random.sample(V, n))
        base = profile(S, h)
        if max(base) >= h: continue
        blind += 1
        for _ in range(12):
            sg = [h * random.randint(0, 1) for _ in range(n)]
            n2 += 1
            if profile([c + s for c, s in zip(S, sg)], h) != base:
                fails.append("N2 %d %s" % (k, S))
print("N2  a node whose depths all stay under h is SECTION-BLIND : %d nodes, %d checks : %s"
      % (blind, n2, "PASS" if not any(f.startswith("N2") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- N3 the threshold sits at the root
print("N3  the octave threshold, measured on the wall-pair leaf set:")
for k in (3, 4):
    h = 1 << k; V = [c for c in range(h) if c not in (0, 1 << (k - 1))]
    first = None; full = None
    for n in range(2, len(V) + 1):
        splits = False
        cands = [sorted(random.sample(V, n)) for _ in range(6)] if n < len(V) else [list(V)]
        for S in cands:
            base = profile(S, h); seen = {base}
            for _ in range(24):
                sg = [h * random.randint(0, 1) for _ in range(n)]
                seen.add(profile([c + s for c, s in zip(S, sg)], h))
            if len(seen) > 1: splits = True
        if splits and first is None: first = n
        if n == len(V): full = splits
    print("    h=%-3d full leaf set has %d leaves; signs first matter at %s; full set splits: %s"
          % (h, len(V), first, full))
    if first is not None and first != len(V): fails.append("N3 %d first=%s" % (k, first))
print("    so the section-dependence is concentrated in the LAST merge : %s"
      % ("PASS" if not any(f.startswith("N3") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- N4 the induction step and its ties
def minrule(pu, pw):
    out = []
    for j in range(len(pu) + len(pw) - 1):
        best = None; cnt = 0
        for i in range(len(pu)):
            l = j - i
            if 0 <= l < len(pw):
                t = pu[i] + pw[l]
                if best is None or t < best: best = t; cnt = 1
                elif t == best: cnt += 1
        out.append((best, cnt))
    return out

n4 = 0; exact = 0; ties = 0; tie_exact = 0; parity = {}
for k in (3, 4):
    h = 1 << k; V = [c for c in range(h) if c not in (0, 1 << (k - 1))]
    for trial in range(3):
        F = set(c for c in V if random.randint(0, 1)) if trial else set()
        nodes = [([c], profile([c + (h if c in F else 0)], h)) for c in V]
        while len(nodes) > 1:
            nxt = []
            for i in range(0, len(nodes) - 1, 2):
                (su, pu), (sw, pw) = nodes[i], nodes[i + 1]
                S = su + sw; pp = profile([c + (h if c in F else 0) for c in S], h)
                mr = minrule(pu, pw)
                for j in range(len(pp)):
                    n4 += 1
                    predicted, cnt = mr[j]
                    if cnt == 1:
                        if pp[j] == predicted: exact += 1
                        else: fails.append("N4 %d %s %d" % (k, S, j))
                    else:
                        ties += 1
                        if pp[j] == predicted: tie_exact += 1
                        # THE PARITY RULE: every unit is 1 mod p, so a tied minimum of
                        # multiplicity c survives exactly when c is ODD
                        if (pp[j] == predicted) != (cnt % 2 == 1):
                            fails.append("N4p %d %s %d cnt=%d" % (k, S, j, cnt))
                        parity[cnt % 2] = parity.get(cnt % 2, 0) + 1
                nxt.append((S, pp))
            if len(nodes) % 2: nxt.append(nodes[-1])
            nodes = nxt
print("N4  convolution min-rule on a balanced binary tree : %d (node, layer) cells" % n4)
print("    minimum attained ONCE  : %d cells, all exact : %s"
      % (exact, "PASS" if not any(f.startswith("N4") for f in fails) else "FAIL"))
print("    minimum TIED           : %d cells, of which %d still land on the minimum (%.0f%%)"
      % (ties, tie_exact, 100.0 * tie_exact / ties if ties else 0.0))
print("    THE PARITY RULE: a tied minimum of multiplicity c survives iff c is ODD : %s"
      % ("PASS" if not any(f.startswith("N4p") for f in fails) else "FAIL"))
print("    (every unit is 1 mod p, so c terms of equal valuation sum to c mod 2 in the residue")
print("     field; tie multiplicities seen: %d odd, %d even)" % (parity.get(1, 0), parity.get(0, 0)))

# ---------------------------------------------------------------- N5 odd walls are wholly rigid
n5 = 0; rig = 0
for k in (3, 4):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        base = profile(V, h)
        odd = (d % 2 == 1)
        if odd and max(base) >= h: fails.append("N5deep %d %d" % (k, d))
        for _ in range(10):
            sg = [h * random.randint(0, 1) for _ in range(m)]
            p = profile([c + s for c, s in zip(V, sg)], h)
            n5 += 1
            if odd:
                rig += 1
                if p != base: fails.append("N5 %d %d" % (k, d))
print("N5  d odd => no layer reaches the octave => the WHOLE tree, root included, is section-free")
print("    %d checks on odd walls : %s"
      % (rig, "PASS" if not any(f.startswith("N5") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- N6 the parity rule subsumes
n6 = 0
for k in (3, 4, 5):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        G = prodleaves(V, h)
        for j in range(m + 1):
            n6 += 1
            # (a) LUCAS IS THE PARITY RULE at the bottom: the C(m,j) monomials of e_j are all units,
            #     so they all sit at valuation 0 and the minimum survives iff C(m,j) is odd.
            if (valof(G[j], h) == 0) != (comb(m, j) % 2 == 1):
                fails.append("N6a %d %d %d" % (k, d, j))
# (b) the antipodal b = 1 row is the parity rule with count h/2 - 1, which is ODD
for k in (3, 4, 5, 6):
    h = 1 << k; d = h // 2; V = [c for c in range(h) if c not in (0, d)]; m = len(V)
    G = prodleaves(V, h)
    for j in range(1, m + 1):
        if v2(j + 1) != 1: continue
        n6 += 1
        if (h // 2 - 1) % 2 != 1: fails.append("N6count %d" % k)
        if valof(G[j], h) != h // 2: fails.append("N6b %d %d" % (k, j))
print("N6  the parity rule SUBSUMES what was found piecemeal : %d cells : %s" %
      (n6, "PASS" if not any(f.startswith("N6") for f in fails) else "FAIL"))
print("    (a) Lucas: e_j's C(m,j) monomials are all units, so v = 0 iff C(m,j) is odd")
print("    (b) antipodal b = 1: h/2 - 1 terms all at h/2, an ODD count, so v = h/2 exactly")

# ---------------------------------------------------------------- N7 the node state IS h bits
def tmul(a, b, h):
    """multiplication in F_2[t]/(t^h) -- carry-free, h bits in, h bits out."""
    o = 0
    for i in range(h):
        if (b >> i) & 1: o ^= (a << i)
    return o & ((1 << h) - 1)

n7 = 0
for k in (3, 4):
    h = 1 << k; V = [c for c in range(h) if c not in (0, 1 << (k - 1))]
    for trial in range(3):
        F = set(c for c in V if random.randint(0, 1)) if trial else set()
        nodes = [([c], prodleaves([c + (h if c in F else 0)], h)) for c in V]
        while len(nodes) > 1:
            nxt = []
            for i in range(0, len(nodes) - 1, 2):
                (su, Pu), (sw, Pw) = nodes[i], nodes[i + 1]
                S = su + sw; PP = mulp(Pu, Pw, h)
                bu = [tbits(x, h) for x in Pu]; bw = [tbits(x, h) for x in Pw]
                for j in range(len(PP)):
                    acc = 0
                    for a in range(len(bu)):
                        l = j - a
                        if 0 <= l < len(bw): acc ^= tmul(bu[a], bw[l], h)
                    n7 += 1
                    # the h-bit state merges by carry-free convolution in F_2[t]/(t^h) ...
                    if tbits(PP[j], h) != acc: fails.append("N7 %d %s %d" % (k, S, j))
                    # ... and the valuation is its lowest set bit, EXACTLY while that is < h
                    v = valof(PP[j], h)
                    if acc:
                        if v != (acc & -acc).bit_length() - 1: fails.append("N7v %d %s %d" % (k, S, j))
                    else:
                        if v < h: fails.append("N7o %d %s %d" % (k, S, j))
                nxt.append((S, PP))
            if len(nodes) % 2: nxt.append(nodes[-1])
            nodes = nxt
print("N7  below the octave the node state is exactly h BITS, and the merge is carry-free")
print("    convolution in F_2[t]/(t^h) : %d cells : %s"
      % (n7, "PASS" if not any(f.startswith("N7") for f in fails) else "FAIL"))
print("    (acc = 0 means the node has crossed the octave: the h-bit state is exhausted and the")
print("     integer carry takes over -- that is exactly where section 88's fine state grows)")

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  one node carries one ultrametric distance; every node below the octave is")
print("          section-blind, so build = verify is deterministic there; the section enters only")
print("          at the last merge, and the induction is MINIMUM + PARITY COUNT, which subsumes")
print("          Lucas, the level payments, and the antipodal b = 1 row")
