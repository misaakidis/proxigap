r"""
NS1007a -- THE LATTICE-PINNED PATH: a short-input linear hash pins the crystalline sibling,
           and the price of pinning is the carry word.

Runtime approximately 6 s.  Stdlib only.

THE QUESTION.  experiments/ns1003du_digitpath.py (M5) measured that the crystalline path binds a
leaf against a FIXED tree and not against an adversary who also supplies the path: the fold
(a, b) -> (a + b)/2 is Z-linear and the compensating tamper (a + delta, b - delta) is invisible
to it.  CRYSTALLINE.md section 2 [FENCE] lists three ways to pin the sibling from outside the
arithmetic: a hash, the codeword structure of the level, a random projection.  This harness
measures a FOURTH, which is a hybrid of the first and the arithmetic itself: a COMPRESSING
LINEAR hash with SHORT inputs (Ajtai / SWIFFT shape, over the same negacyclic ring the fold
lives in), whose short inputs are the 2-adic DIGIT PLANES of the node values.

CONVENTIONS.  R = Z[X]/(X^h + 1), h = 2^kappa, word = evaluations of P on mu_2h (verbatim from
ns1003cv / ns1003du).  A value v in R is carried as D bit-planes in two's complement,
bits_d(v) in {0,1}^h, each plane one machine integer.  R_q = Z_q[X]/(X^h + 1), q = 257 (the
SWIFFT prime; 2h | q - 1 for every h <= 128, the same condition FRI puts on its field).
A key A = (A_0 .. A_{D-1}), A_d in R_q, hashes digit planes:  H_A(v) = sum_d A_d * bits_d(v).
A_d * (a bit-plane) is a sum of negacyclic ROTATIONS of A_d; carries are AND / XOR / OR on
planes.  The whole harness is rotations and bit operations.

The butterfly of a node with children a, b (antipodal, a = b mod 2 for a genuine word):
        p = (a + b)/2   (even part, handed UP the tower)
        d = (a - b)/2   (odd part, x * (the witness g' of ns1003cv), KEPT at the node)
with inverse a = p + d, b = p - d.  c = carry word of a + b, beta = borrow word of a - b:
        c_{d+1} = maj(a_d, b_d, c_d),    beta_{d+1} = maj(~a_d, b_d, beta_d),    c_0 = beta_0 = 0.

CLAIMS (every one asserted below; [T] exact at h = 8, 16, 32, every node of the tree).

C1  THE BUTTERFLY-HASH IDENTITY [T].  For independent keys A^L, A^R put A^+- = (A^L +- A^R)/2.
    Then at every node
        H_{A^L}(a) + H_{A^R}(b)  =  H_{A^+}^{up}(p) + H_{A^-}^{up}(d) + Def_{A^+}(c) - Def_{A^-}(beta)
    where H^{up} uses the key shifted one digit (bits(2p) = shift of bits(p): ONE DIGIT OF
    PRECISION IS SPENT PER LEVEL -- the staircase of ns1003du, now on the key), and
        Def_A(w) = sum_d A_d * (2 w_{d+1} - w_d).
    An asymmetric (binding-shaped) hash of the children IS the hash of the butterfly outputs,
    up to the carry and borrow words.  The first carry digit is THE MEET:
        c_1 = a_0 AND b_0,   beta_1 = 0,   and digit 0 of both a + b and a - b is 0.

C2  THE TWO DEGENERATIONS ARE THE TWO FENCES [T].
    (a) A^- = 0 (one key for both children): the odd part drops out of C1, the node digest is a
        function of p alone, and the compensating tamper is an EXACT digest collision (200/200).
        A digest tree on the fold VALUES therefore pins nothing, with any key: "a linear map
        cannot authenticate its own inputs" survives hashing, because H(p) is still a function of p.
    (b) gadget key A_d = 2^d A_0: Def_A(w) collapses to the carry-OUT term 2^D A_0 w_D alone, H_A is
        value-linear (H_A(v) = A_0 * v) and injective on D-digit values: no defect <=> value-linear
        <=> no compression.  The defect key B_d = 2 A_{d-1} - A_d measures exactly the departure
        from the gadget, and the carry word is what it is paid in.

C3  THE HAAR-SIS TREE [T completeness, M binding].  C1 says: do not hash (a, b) and pay carries;
    hash (p, d) -- and p is handed up, so only the odd parts are ever hashed:
        tau_w = L * bits(tau_left) + R * bits(tau_right) + A * bits(d_w),   commit = (tau_root, p_root).
    An opening of a leaf is the odd parts d_w along its path plus the sibling labels
    bits(tau_sib); the verifier recomputes tau upward (rotations, additions mod q) and the leaf
    DOWNWARD as p_root +- d_k +- ... +- d_1 -- ADDITIONS ONLY.  The unit divisions happened once,
    at commit.  Completeness: every leaf at h = 8, 16, 32.
    The compensating tamper is d_1 -> d_1 + delta with p fixed; it and every other single tamper of
    an odd part or a label moves tau_root.  Measured: accepted 0 / N.  The hash sees d only modulo
    2^D, so the range -2^(D-1) <= d < 2^(D-1) is part of the opening's type and is checked.

C4  A FORGERY IS A SHORT KERNEL VECTOR [T at a toy modulus].  At q = 3, h = 4, D = 4 the node hash
    has 3^4 outputs on 2^16 inputs, so collisions are found by table.  For each one found,
    z = bits(d) - bits(d') is a nonzero {0, +-1} vector with A z = 0 mod q: the forgery compiles
    to a ternary kernel vector by subtraction, no rewinding, no loss -- the same shape as the
    forgery compiler of CRYSTALLINE.md section 4 1/2 and the TIV vector of LANDING_DIGITAL.md
    section 10.2, with a rank-m module in place of the rank-1 ideal.

C5  COST [T, arithmetic].  Per level an opening carries h*D bits of odd part and h*ceil(log2 q)
    bits of sibling label, against 256 bits of a hash-Merkle path; and it delivers both children
    of every node on the path (b = p - d), which a Merkle path does not.  The carry and borrow
    words cost h*(2D-1) bits per node and are needed ONLY by a party that checks C1 on commitments
    without seeing values (recursion / aggregation); beta_1 = 0 is free, c_1 is the meet (C1).

WHAT THIS DOES NOT SAY.  No security level is claimed: q = 257 with these h is a toy, and the
Ring-SIS parameters of a deployment are not chosen here.  The Haar-SIS tree binds ARBITRARY words
that pass the unit divisions; it is a commitment, not a proximity test.  The labels are sent as
bit-planes, so "short" is enforced by the type; a verifier working on commitments to the labels
would owe a range proof, and that is where coins would re-enter.
"""
import random

Q = 257

# ---- R = Z[X]/(X^h+1), conventions verbatim from ns1003cv / ns1003du ---------------------------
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
    """levels of fold values, and the odd part d_w = (a - b)/2 kept at every internal node."""
    n = 2 * h
    lev = [[evaluate(P, c, h) for c in range(n)]]; odd = [None]
    while len(lev[-1]) > 1:
        cur = lev[-1]; m = len(cur); nxt = []; dd = []
        for c in range(m // 2):
            p = half(add(cur[c], cur[c + m // 2])); d = half(sub(cur[c], cur[c + m // 2]))
            assert p is not None and d is not None, "honest word failed a unit division"
            nxt.append(p); dd.append(d)
        lev.append(nxt); odd.append(dd)
    return lev, odd

# ---- digit planes: a value is D machine integers, plane d holds digit d of every coefficient ---
def planes(v, D):
    out = [0] * D
    for i, c in enumerate(v):
        u = c % (1 << D)
        for d in range(D):
            if (u >> d) & 1: out[d] |= 1 << i
    return out

def carry_word(a, b, D, h):
    """c_0 = 0, c_{d+1} = maj(a_d, b_d, c_d); returns c_0..c_D."""
    c = [0] * (D + 1)
    for d in range(D): c[d + 1] = (a[d] & b[d]) | (c[d] & (a[d] ^ b[d]))
    return c

def borrow_word(a, b, D, h):
    """beta_0 = 0, beta_{d+1} = maj(~a_d, b_d, beta_d); returns beta_0..beta_D."""
    M = (1 << h) - 1; w = [0] * (D + 1)
    for d in range(D):
        na = ~a[d] & M
        w[d + 1] = (na & b[d]) | (w[d] & ~(a[d] ^ b[d]) & M)
    return w

# ---- R_q and the hash: key * plane = a sum of negacyclic rotations of the key ------------------
def rot(A, i, h, q):
    """X^i * A in Z_q[X]/(X^h+1)."""
    return [(-A[j - i + h]) % q if j < i else A[j - i] for j in range(h)]

def kp(A, plane, h, q=Q):
    out = [0] * h; i = 0
    while plane:
        if plane & 1:
            r = rot(A, i, h, q); out = [(x + y) % q for x, y in zip(out, r)]
        plane >>= 1; i += 1
    return out

def qadd(*vs):
    q = Q
    return [sum(t) % q for t in zip(*vs)]
def qsub(A, B, q=Q): return [(x - y) % q for x, y in zip(A, B)]
def qscale(s, A, q=Q): return [(s * x) % q for x in A]

def H(key, pl, h, q=Q):
    out = [0] * h
    for A, p in zip(key, pl): out = [(x + y) % q for x, y in zip(out, kp(A, p, h, q))]
    return out

def H_up(key, pl, h):
    """hash of 2v from the planes of v: the key shifted one digit, top digit of v unused."""
    return H(key[1:], pl[:-1], h)

def Def(key, w, h):
    """sum_{d<D} A_d * (2 w_{d+1} - w_d)."""
    out = [0] * h
    for d, A in enumerate(key):
        out = qadd(out, qscale(2, kp(A, w[d + 1], h)), qscale(-1, kp(A, w[d], h)))
    return out

def rkey(D, h, rng, q=Q): return [[rng.randrange(q) for _ in range(h)] for _ in range(D)]

LQ = (Q - 1).bit_length()                       # 9 label planes per digest at q = 257
def label(tau): return planes(tau, LQ)          # digest coefficients are in [0, q): plain binary

# ---- the Haar-SIS tree -------------------------------------------------------------------------
def haar_sis(odd, keys, D, h):
    L, R, A = keys
    tau = [None]
    for l in range(1, len(odd)):
        row = []
        m = len(odd[l])
        for c in range(m):
            t = H(A, planes(odd[l][c], D), h)
            if l > 1:
                t = qadd(t, H(L, label(tau[l - 1][c]), h), H(R, label(tau[l - 1][c + m]), h))
            row.append(t)
        tau.append(row)
    return tau

def open_leaf(lev, odd, tau, leaf):
    """per level: (is_right_child, planes-free odd part d_w, sibling label or None)."""
    out = []; c = leaf
    for l in range(1, len(lev)):
        m = len(lev[l - 1]); right = c >= m // 2; c %= m // 2
        sib = None
        if l > 1:
            # the child subtree we came from is index c_prev at level l-1; its sibling is the other
            sib = label(tau[l - 1][c if right else c + m // 2])
        out.append((right, odd[l][c], sib))
    return out

def verify(opening, p_root, tau_root, keys, D, h):
    """tau UPWARD by rotations and additions mod q; the leaf DOWNWARD by additions only."""
    L, R, A = keys
    t = None
    for l, (right, d, sib) in enumerate(opening, start=1):
        # the hash sees d only modulo 2^D, so the RANGE is part of the opening's type
        if any(not -(1 << (D - 1)) <= c < 1 << (D - 1) for c in d): return None
        nt = H(A, planes(d, D), h)
        if l > 1:
            mine = label(t)
            nt = qadd(nt, H(L, sib if right else mine, h), H(R, mine if right else sib, h))
        t = nt
    if t != tau_root: return None
    v = list(p_root)
    for right, d, _ in reversed(opening): v = sub(v, d) if right else add(v, d)
    return v

fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

rng = random.Random(1007)
D = 16

# =================================================================================================
print("C1  THE BUTTERFLY-HASH IDENTITY, every node, h = 8, 16, 32")
trees = {}
for h in (8, 16, 32):
    P = [rng.randrange(-40, 40) for _ in range(h)]
    lev, odd = build(P, h)
    trees[h] = (lev, odd)
    big = max(abs(c) for row in lev for v in row for c in v)
    assert big < 1 << (D - 2), "D too small for the two's complement identities"
    AL, AR = rkey(D, h, rng), rkey(D, h, rng)
    inv2 = pow(2, -1, Q)
    Ap = [qscale(inv2, qadd(x, y)) for x, y in zip(AL, AR)]
    Am = [qscale(inv2, qsub(x, y)) for x, y in zip(AL, AR)]
    nodes = bad = meet_bad = 0
    for l in range(1, len(lev)):
        m = len(lev[l - 1])
        for c in range(m // 2):
            a, b = planes(lev[l - 1][c], D), planes(lev[l - 1][c + m // 2], D)
            p, d = planes(lev[l][c], D), planes(odd[l][c], D)
            cw, bw = carry_word(a, b, D, h), borrow_word(a, b, D, h)
            lhs = qadd(H(AL, a, h), H(AR, b, h))
            rhs = qsub(qadd(H_up(Ap, p, h), H_up(Am, d, h), Def(Ap, cw, h)), Def(Am, bw, h))
            nodes += 1; bad += lhs != rhs
            meet_bad += not (cw[1] == a[0] & b[0] == a[0] and bw[1] == 0 and a[0] == b[0])
    check(f"h={h:2d}: H_L(a) + H_R(b) = H+^up(p) + H-^up(d) + Def+(c) - Def-(beta)",
          bad == 0, f"{nodes - bad}/{nodes} nodes")
    check(f"h={h:2d}: c_1 = a_0 AND b_0 (the meet), beta_1 = 0, digit 0 of a+-b is 0",
          meet_bad == 0, f"{nodes - meet_bad}/{nodes}")

# =================================================================================================
print("\nC2  THE TWO DEGENERATIONS ARE THE TWO FENCES")
h = 16; lev, odd = trees[h]
A1 = rkey(D, h, rng)
hit = 0; T = 200
for _ in range(T):
    l = rng.randrange(1, len(lev)); m = len(lev[l - 1]); c = rng.randrange(m // 2)
    a, b = lev[l - 1][c], lev[l - 1][c + m // 2]
    delta = [rng.randrange(-9, 10) for _ in range(h)]
    if not any(delta): delta[0] = 1
    t0 = qadd(H(A1, planes(a, D), h), H(A1, planes(b, D), h))
    a2, b2 = add(a, delta), sub(b, delta)
    # the tampered node's own, honestly computed, carry word -- the adversary supplies it
    c0 = carry_word(planes(a, D), planes(b, D), D, h); c2 = carry_word(planes(a2, D), planes(b2, D), D, h)
    t2 = qadd(H(A1, planes(a2, D), h), H(A1, planes(b2, D), h))
    hit += qsub(t0, Def(A1, c0, h)) == qsub(t2, Def(A1, c2, h)) == H_up(A1, planes(lev[l][c], D), h)
check("(a) one key for both children: digest - Def(c) = H^up(p); compensating tamper collides",
      hit == T, f"{hit}/{T}")

A0 = [rng.randrange(Q) for _ in range(h)]
G = [qscale(pow(2, d, Q), A0) for d in range(D)]
ok = 0
for _ in range(T):
    w = [0] + [rng.getrandbits(h) for _ in range(D)]
    ok += Def(G, w, h) == qscale(pow(2, D, Q), kp(A0, w[D], h))
check("(b) gadget key A_d = 2^d A_0: Def(w) = 2^D A_0 w_D, the carry-out alone", ok == T, f"{ok}/{T}")
ok = 0
for _ in range(T):
    v = [rng.randrange(0, 1 << D) for _ in range(h)]
    ok += H(G, planes(v, D), h) == [x % Q for x in mul(A0, v, h)]
check("(b) gadget key: H(v) = A_0 * v, value-linear", ok == T, f"{ok}/{T}")

# =================================================================================================
print("\nC3  THE HAAR-SIS TREE: completeness at every leaf, and single tampers")
for h in (8, 16, 32):
    lev, odd = trees[h]
    keys = (rkey(LQ, h, rng), rkey(LQ, h, rng), rkey(D, h, rng))
    tau = haar_sis(odd, keys, D, h)
    p_root, tau_root = lev[-1][0], tau[-1][0]
    n = 2 * h
    good = sum(verify(open_leaf(lev, odd, tau, x), p_root, tau_root, keys, D, h) == lev[0][x]
               for x in range(n))
    check(f"h={h:2d}: every leaf opens to its value, additions only on the way down",
          good == n, f"{good}/{n}")
    acc = comp = 0; T = 300
    for t in range(T):
        x = rng.randrange(n); op = open_leaf(lev, odd, tau, x)
        op = [(r, list(d), s if s is None else list(s)) for r, d, s in op]
        if t % 3 == 0:                                   # the compensating tamper: d_1 += delta
            j = 0; comp += 1
        else:
            j = rng.randrange(len(op))
        r, d, s = op[j]
        if t % 3 == 2 and s is not None:
            s[rng.randrange(LQ)] ^= 1 << rng.randrange(h)           # flip one label bit
        else:
            d[rng.randrange(h)] += rng.choice((-2, -1, 1, 2)) << rng.randrange(0, 6)
        acc += verify(op, p_root, tau_root, keys, D, h) is not None
    check(f"h={h:2d}: tampered openings accepted", acc == 0,
          f"{acc}/{T}  ({comp} of them the compensating tamper)")
    wrap = 0
    for x in range(n):                                   # d + 2^D hashes identically: the range check holds it
        op = [(r, list(d), s) for r, d, s in open_leaf(lev, odd, tau, x)]
        op[0][1][0] += 1 << D
        wrap += verify(op, p_root, tau_root, keys, D, h) is not None
    check(f"h={h:2d}: odd part shifted by 2^D (same planes, same tau) accepted", wrap == 0, f"{wrap}/{n}")

# =================================================================================================
print("\nC4  A FORGERY IS A SHORT KERNEL VECTOR (toy modulus, collisions found by table)")
q4, h4, D4 = 3, 4, 4
A4 = rkey(D4, h4, rng, q4)
seen = {}; cols = good = 0
for u in range(1 << (h4 * D4)):
    pl = [(u >> (h4 * d)) & ((1 << h4) - 1) for d in range(D4)]
    t = tuple(H(A4, pl, h4, q4))
    if t in seen:
        cols += 1
        z = [[((pl[d] >> i) & 1) - ((seen[t][d] >> i) & 1) for i in range(h4)] for d in range(D4)]
        img = [0] * h4
        for d in range(D4):
            img = [(x + y) % q4 for x, y in zip(img, [c % q4 for c in mul(A4[d], z[d], h4)])]
        good += any(any(r) for r in z) and all(c in (-1, 0, 1) for r in z for c in r) and not any(img)
    else:
        seen[t] = pl
check("every collision compiles, by subtraction, to a nonzero ternary z with A z = 0 mod q",
      cols > 0 and good == cols, f"{good}/{cols} collisions, {len(seen)} of {q4 ** h4} digests hit")

# =================================================================================================
print("\nC5  COST PER LEVEL OF AN OPENING (bits), this harness's parameters, against 256")
print("      h    odd part h*D   label h*ceil(log2 q)   total   /256    carry+borrow per node (C1 only)")
for h in (8, 16, 32):
    oddb, lab = h * D, h * LQ
    print(f"    {h:3d}    {oddb:10d}   {lab:18d}   {oddb + lab:6d}   {(oddb + lab) / 256:5.2f}   {h * (2 * D - 1):10d}")
    check(f"h={h:2d}: arithmetic", (oddb, lab) == (h * 16, h * 9))
print("    the model's leaf is itself h*D bits; per level the opening costs one leaf plus one digest,")
print("    and returns both children of every node on the path.")

print()
print("PASS C1 C2 C3 C4 C5" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
