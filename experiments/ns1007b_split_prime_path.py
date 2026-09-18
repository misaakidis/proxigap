r"""
NS1007b -- THE LATTICE-PINNED PATH AT THE SPLIT PRIME: one-word leaves, the carry as a quotient
           by (X - 2), and the reduction trit as the third defect.

Runtime approximately 12 s.  Stdlib only.

ns1007a worked over R = Z[zeta_2h], where the unit division is a SHIFT and children always agree
mod 2.  A deployment folds over F_p (here Goldilocks, p = 2^64 - 2^32 + 1, the field of
rust/diamantane), where a leaf is ONE machine word, the halving is a multiplication by (p+1)/2,
and the parity of a + b is a coin.  This harness carries the butterfly-hash identity across.

CONVENTIONS.  A residue v in [0, p) has the DIGIT POLYNOMIAL b_v(X) = sum_d bit_d(v) X^d, so that
v = b_v(2).  The hash ring is R_q = Z_q[X]/(X^N + 1) and the key is ROTATIONAL: one ring element
A, the digit-d column is X^d A (the SWIFFT shape), H_A(v) = A * b_v mod (X^N + 1, q).  N = 64 so
that one word is one ring element.  Butterfly mod p:  pe = (a + b)/2,  d = (a - b)/2  in F_p,
inverse a = pe + d, b = pe - d.

CLAIMS (all asserted).

B1  THE CARRY IS THE QUOTIENT BY (X - 2) [T].  In Z[X], for integers u, v >= 0,
        b_u + b_v - b_{u+v}  =  (2 - X)/X * c(X),      c = the carry word of u + v, c_0 = 0.
    The VALUE map is reduction modulo (X - 2); the HASH is reduction modulo (X^N + 1, q); the carry
    word is exactly what separates them.  With a rotational key the defect key of ns1007a is one
    element, (2 - X) X^{-1} A, and the gadget degeneration "A_d = 2 A_{d-1}" reads X = 2.

B2  THE REDUCTION TRIT [T].  Over the integers, for a, b in [0, p):
        a + b = 2 pe + k p,   k in {-1, 0, +1},   k = 0 iff a_0 = b_0,   k = +1 iff (odd and a + b >= p)
        a - b = 2 d  + k' p,  k' in {-2, -1, 0},  k' = -1 iff a_0 != b_0, k' = -2 iff (even and a < b).
    In Z[zeta] the unit division is legal exactly because a = b mod 2, so k = k' = 0 always; mod p the
    parity is free and the trits are the price.  They carry at most 2 bits per node between them
    (k and k' share the parity bit).

B3  THE BUTTERFLY-HASH IDENTITY MOD p [T].  With L = A+ + A-, R = A+ - A-:
        L b_a + R b_b  =  A+ (X b_pe + k b_p) + A- (X b_d + k' b_p) + (2 - X) X^{-1} (A+ w + A- w')
    in R_q, where w, w' are the EXACT quotients by (X - 2) of the two integer relations of B2, with
    coefficients in a fixed small range (asserted: w in [-1, 2], w' in [-2, 2]; measured: both in [-1, 2]).  The third
    defect is the public constant b_p times a trit, plus one more unit of range in the carry digits.
    Checked at every node of an honest rate-1/2 tower on mu_64 and on 2000 random pairs, edge
    cases included.

B4  THE HAAR-SIS TREE WITH ONE-WORD PAYLOAD [T completeness, M binding].
        tau_w = sum_j L_j lab_j(tau_left) + sum_j R_j lab_j(tau_right) + A b_{d_w},   commit = (tau_root, pe_root)
    (a) q = 257, N = 64: 9 label planes; node input 18*64 + 64 = 1216 bits, output 64*log2(257) = 512.4 bits.
    (b) q = p (the hash modulus IS the field), N = 16 toy: 64 label planes; the hash is F_p-LINEAR, so
        inside an F_p arithmetization it costs only the bit decompositions of its inputs.
    Every leaf of the honest word opens (additions mod p on the way down); single tampers of an odd
    part or a label, the compensating tamper included, accepted 0 / N; a non-canonical d (>= p) is
    refused by the range check.

B5  COST [T, arithmetic; no security level implied].  Opening bits per level and at n = 2^20, against a
    256-bit hash-Merkle path; and the count of bit constraints a verifier-in-a-circuit owes per level.

WHAT THIS DOES NOT SAY.  Parameters are shapes, not security levels: (q, N) = (257, 64) is SWIFFT's
shape and is not claimed adequate; (p, 16) is a toy.  This is still a commitment, not a proximity
test: the FRI round on this tree is the next harness.
"""
import random

P = (1 << 64) - (1 << 32) + 1
GEN = 7
W = 64                                           # planes of a canonical residue

# ---- F_p and the honest tower ------------------------------------------------------------------
def tower(n, rng):
    """rate-1/2 codeword on mu_n, folded by the butterfly; returns levels and odd parts."""
    w = pow(GEN, (P - 1) // n, P)
    coef = [rng.randrange(P) for _ in range(n // 2)]
    xs = [pow(w, i, P) for i in range(n)]
    word = []
    for x in xs:
        acc = 0
        for c in reversed(coef): acc = (acc * x + c) % P
        word.append(acc)
    inv2 = (P + 1) // 2
    lev = [word]; odd = [None]
    while len(lev[-1]) > 1:
        cur = lev[-1]; m = len(cur)
        lev.append([(cur[c] + cur[c + m // 2]) * inv2 % P for c in range(m // 2)])
        odd.append([(cur[c] - cur[c + m // 2]) * inv2 % P for c in range(m // 2)])
    return lev, odd

# ---- Z[X] : digit polynomials as coefficient lists ---------------------------------------------
def bpoly(v, width):
    assert 0 <= v < 1 << width
    return [(v >> d) & 1 for d in range(width)]

def quot_x_minus_2(f):
    """exact quotient of f by (X - 2) in Z[X]; asserts the remainder f(2) is 0."""
    g = [0] * (len(f) - 1); carry = 0
    for i in range(len(f) - 1, 0, -1):
        carry = f[i] + 2 * carry; g[i - 1] = carry
    assert f[0] + 2 * carry == 0, "not divisible by (X - 2)"
    return g

# ---- R_q = Z_q[X]/(X^N + 1) --------------------------------------------------------------------
def rmul(A, f, N, q):
    """A * f for a small-coefficient f (list, any length): a signed sum of negacyclic rotations of A."""
    out = [0] * N
    for i, c in enumerate(f):
        if not c: continue
        s = i % (2 * N); sg = c
        if s >= N: s -= N; sg = -c
        for j in range(N):
            k = j + s
            if k >= N: out[k - N] -= sg * A[j]
            else: out[k] += sg * A[j]
    return [x % q for x in out]

def radd(*vs, q): return [sum(t) % q for t in zip(*vs)]
def rkey(N, q, rng): return [rng.randrange(q) for _ in range(N)]

fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

rng = random.Random(10072)

# =================================================================================================
print("B1  THE CARRY IS THE QUOTIENT BY (X - 2)")
ok = 0; T = 2000
for _ in range(T):
    u, v = rng.randrange(P), rng.randrange(P)
    f = [x + y - z for x, y, z in zip(bpoly(u, 66), bpoly(v, 66), bpoly(u + v, 66))]
    g = quot_x_minus_2(f)                       # f = (X - 2) g   =>   (2 - X)/X * c = f  with  c = -X g
    c = [0]                                      # the carry word by bit operations
    for dgt in range(65):
        ud, vd = (u >> dgt) & 1, (v >> dgt) & 1
        c.append((ud & vd) | (c[-1] & (ud ^ vd)))
    ok += [-x for x in g] == c[1:66]
check("b_u + b_v - b_{u+v} = (2 - X)/X * c(X), c the maj-carry word", ok == T, f"{ok}/{T}")

# =================================================================================================
print("\nB2 + B3  THE REDUCTION TRIT AND THE IDENTITY MOD p   (q = 257, N = 64)")
N, q = 64, 257
inv2q = pow(2, -1, q)
Ap, Am = rkey(N, q, rng), rkey(N, q, rng)
L = radd(Ap, Am, q=q); R = radd(Ap, [-x for x in Am], q=q)
BP = bpoly(P, 66)
Xinv = [0] * (2 * N - 1) + [1]                   # X^{2N-1} = X^{-1} in R_q

lev, odd = tower(64, rng)
pairs = []
for l in range(1, len(lev)):
    m = len(lev[l - 1])
    pairs += [(lev[l - 1][c], lev[l - 1][c + m // 2], lev[l][c], odd[l][c]) for c in range(m // 2)]
honest = len(pairs)
inv2 = (P + 1) // 2
edge = [0, 1, 2, P - 1, P - 2, (P - 1) // 2, (P + 1) // 2, (1 << 32) - 1, 1 << 32, (1 << 63)]
for a in edge:
    for b in edge: pairs.append((a, b, (a + b) * inv2 % P, (a - b) * inv2 % P))
while len(pairs) < honest + 2000:
    a, b = rng.randrange(P), rng.randrange(P); pairs.append((a, b, (a + b) * inv2 % P, (a - b) * inv2 % P))

trit_ok = ident_ok = 0; wr = [0, 0]; wpr = [0, 0]; hist = {}
for a, b, pe, d in pairs:
    k, r = divmod(a + b - 2 * pe, P); k2, r2 = divmod(a - b - 2 * d, P)
    assert r == 0 and r2 == 0
    par = (a ^ b) & 1
    trit_ok += (k in (-1, 0, 1) and k2 in (-2, -1, 0) and (k == 0) == (par == 0)
                and (k == 1) == (par == 1 and a + b >= P)
                and (k2 == -1) == (par == 1) and (k2 == -2) == (par == 0 and a < b))
    hist[(k, k2)] = hist.get((k, k2), 0) + 1
    ba, bb, bpe, bd = bpoly(a, 66), bpoly(b, 66), [0] + bpoly(pe, 65), [0] + bpoly(d, 65)   # X*b = shift
    f = [x + y - z - k * t for x, y, z, t in zip(ba, bb, bpe, BP)]
    f2 = [x - y - z - k2 * t for x, y, z, t in zip(ba, bb, bd, BP)]
    w = [0] + [-x for x in quot_x_minus_2(f)]    # f  = (2 - X)/X * w
    w2 = [0] + [-x for x in quot_x_minus_2(f2)]
    wr = [min(wr[0], *w), max(wr[1], *w)]; wpr = [min(wpr[0], *w2), max(wpr[1], *w2)]
    lhs = radd(rmul(L, ba, N, q), rmul(R, bb, N, q), q=q)
    tw = [2 * x for x in w] ; tw2 = [2 * x for x in w2]
    # (2 - X) X^{-1} A w  =  2 X^{-1} A w  -  A w
    def defect(A, ww):
        Aw = rmul(A, ww, N, q)
        return radd(rmul(rmul(Aw, Xinv, N, q), [2], N, q), [-x for x in Aw], q=q)
    rhs = radd(rmul(Ap, [x + k * t for x, t in zip(bpe, BP)], N, q),
               rmul(Am, [x + k2 * t for x, t in zip(bd, BP)], N, q),
               defect(Ap, w), defect(Am, w2), q=q)
    ident_ok += lhs == rhs
check("k in {-1,0,1}, k' in {-2,-1,0}, both decided by the parity bit and one comparison",
      trit_ok == len(pairs), f"{trit_ok}/{len(pairs)}   (k,k') histogram {dict(sorted(hist.items()))}")
check("L b_a + R b_b = A+(X b_pe + k b_p) + A-(X b_d + k' b_p) + (2-X)/X (A+ w + A- w')",
      ident_ok == len(pairs), f"{ident_ok}/{len(pairs)}  ({honest} honest nodes, {len(edge) ** 2} edge pairs)")
check("quotient ranges: w in [-1, 2], w' in [-2, 2]", wr[0] >= -1 and wr[1] <= 2 and wpr[0] >= -2 and wpr[1] <= 2,
      f"w in {wr}, w' in {wpr}")
hk = [v for (k, k2), v in hist.items() if k == 0]
print(f"         parity-free nodes (k = 0): {sum(hk)}/{len(pairs)} -- in Z[zeta] it is every node")

# =================================================================================================
print("\nB4  THE HAAR-SIS TREE, ONE-WORD PAYLOAD")
def make_tree(lev, odd, N, q, LQ, keys):
    Lk, Rk, A = keys
    def lab(t): return [[(c >> j) & 1 for c in t] for j in range(LQ)]          # LQ planes, each a 0/1 poly
    def node(d, tl, tr):
        t = rmul(A, bpoly(d, W), N, q)
        if tl is not None:
            for j in range(LQ):
                t = radd(t, rmul(Lk[j], lab(tl)[j], N, q), rmul(Rk[j], lab(tr)[j], N, q), q=q)
        return t
    tau = [None]
    for l in range(1, len(odd)):
        m = len(odd[l])
        tau.append([node(odd[l][c], *( (tau[l-1][c], tau[l-1][c+m]) if l > 1 else (None, None))) for c in range(m)])
    def open_leaf(x):
        out = []; c = x
        for l in range(1, len(lev)):
            m = len(lev[l - 1]); right = c >= m // 2; c %= m // 2
            sib = tau[l - 1][c if right else c + m // 2] if l > 1 else None
            out.append([right, odd[l][c], sib])
        return out
    def verify(op, pe_root, tau_root):
        t = None
        for l, (right, d, sib) in enumerate(op, start=1):
            if not 0 <= d < P: return None                                     # canonical residue
            if sib is not None and any(not 0 <= c < q for c in sib): return None
            t = node(d, *((None, None) if l == 1 else ((sib, t) if right else (t, sib))))
        if t != tau_root: return None
        v = pe_root
        for right, d, _ in reversed(op): v = (v - d) % P if right else (v + d) % P
        return v
    return tau, open_leaf, verify

for name, N4, q4, n4, T in (("(a) q = 257, N = 64", 64, 257, 64, 150), ("(b) q = p,   N = 16", 16, P, 32, 60)):
    LQ = (q4 - 1).bit_length()
    lev, odd = tower(n4, rng)
    keys = ([rkey(N4, q4, rng) for _ in range(LQ)], [rkey(N4, q4, rng) for _ in range(LQ)], rkey(N4, q4, rng))
    tau, open_leaf, verify = make_tree(lev, odd, N4, q4, LQ, keys)
    pe_root, tau_root = lev[-1][0], tau[-1][0]
    good = sum(verify(open_leaf(x), pe_root, tau_root) == lev[0][x] for x in range(n4))
    check(f"{name}: every leaf of mu_{n4} opens, additions mod p on the way down", good == n4, f"{good}/{n4}")
    acc = 0
    for t in range(T):
        op = open_leaf(rng.randrange(n4))
        if t % 3 == 0: j = 0                                                   # the compensating tamper
        else: j = rng.randrange(len(op))
        if t % 3 == 2 and op[j][2] is not None:
            s = list(op[j][2]); i = rng.randrange(N4); s[i] = (s[i] ^ (1 << rng.randrange(LQ))) % q4; op[j][2] = s
        else:
            op[j][1] = (op[j][1] + rng.choice((1, -1)) * (1 << rng.randrange(64))) % P
        acc += verify(op, pe_root, tau_root) is not None
    check(f"{name}: tampered openings accepted", acc == 0, f"{acc}/{T}")
    op = open_leaf(0); op[0][1] += P
    check(f"{name}: non-canonical odd part d + p refused", verify(op, pe_root, tau_root) is None)

# =================================================================================================
print("\nB5  COST  (shapes, not security levels)")
def cost(N, LQ, levels):
    per = W + N * LQ                                                           # odd part + sibling label
    total = W + levels * W + (levels - 1) * N * LQ                             # root value + path
    bits_in_circuit = W + 2 * N * LQ                                           # decompositions owed per level
    return per, total, bits_in_circuit
lv = 20
mk = 256; mk_total = W + lv * mk
print(f"    hash-Merkle            : {mk:5d} bits/level   {mk_total:6d} bits at n = 2^20   returns 1 leaf")
for name, N5, LQ5, red in (("Haar-SIS q=257, N=64", 64, 9, "64 reductions mod 257"), ("Haar-SIS q=p,   N=N ", None, 64, "0 reductions")):
    if N5 is None:
        print(f"    {name}   : 64 + 64N bits/level; in-circuit: 64 + 128N bit constraints/level, {red} (F_p-linear)")
        continue
    per, total, bic = cost(N5, LQ5, lv)
    print(f"    {name}   : {per:5d} bits/level   {total:6d} bits at n = 2^20   returns {2 * lv} values;"
          f"  in-circuit: {bic} bit constraints/level + {red}")
    check("arithmetic", (per, total, bic) == (640, 12288, 1216))
print(f"    ratio to Merkle at n = 2^20: {12288 / mk_total:.2f}x the bits for {2 * lv}x the authenticated values")

print()
print("PASS B1 B2 B3 B4 B5" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
