r"""
NS1007d -- ARX IS LINEAR ON DIGIT POLYNOMIALS: add, xor and rotate are one ring relation each,
           and a whole ChaCha20 block is ONE equation M z = 0 on a binary witness.

Runtime approximately 2 s.  Stdlib only.

A machine word v has the digit polynomial b_v(X) = sum_d bit_d(v) X^d in Z[X]  (v = b_v(2)).
ns1007b B1: the carry word is the quotient by (X - 2).  This harness reads the three ARX operations
the same way, w = 32:

    XOR   b_u + b_v  =  b_{u^v} + 2 b_{u&v}                          digit 0 is the value, digit 1 THE MEET
    ADD   X (b_u + b_v - b_s)  =  (2 - X) c(X) + 2 X^w co            c = carry word (degrees 1..w-1), co = carry out
    ROT   b_{rotl(v,r)}  =  X^r b_v - (X^w - 1) b_hi                 hi = the r bits that wrap

XOR is addition with the meet left where it falls; ADD re-injects it one digit up, which is the factor
(2 - X); rotation is multiplication by X^r, exact in the cyclic ring and with a wrap word otherwise.
Every row is Z[X]-LINEAR in the digit polynomials.  All non-linearity is one uniform statement:
"every word of the witness is binary".

CLAIMS (all asserted).

A1  THE THREE IDENTITIES [T], w = 32, 2000 random instances each, every rotation 1 <= r < 32.

A2  THE ROWS ARE SOUND ON BINARY WITNESSES [T, exhaustive at w = 4].  If all words are binary then
      the XOR row holds  iff  x = u ^ v and m = u & v                  (all 2^16 tuples)
      the ADD row holds  iff  s = u + v mod 2^w and (c, co) is the true carry   (all 2^16 tuples)
      the ROT row holds  iff  y = rotl(v, r) and hi = v >> (w - r)     (every r, all tuples)
    So a binary witness satisfying the rows IS the computation: no multiplication gate is ever used.

A3  ONE EQUATION FOR A CHACHA20 BLOCK [T].  The block (RFC 7539 section 2.3.2 test vector, asserted) is
    336 additions, 320 xors, 320 rotations: 976 rows D_t z = 0 over Z[X], z the binary witness (every
    word, carry, meet and wrap word).  With one public key A_t in R_q = Z_q[X]/(X^64 + 1) per row,
        M z := sum_t A_t * (D_t z)  =  0   in R_q:         ONE ring element, 576 bits,
    and M is a public matrix determined by the wiring and the keys.  Honest witness: M z = 0.
    Any single flipped witness bit: M z != 0  (0 / 400 accepted).

A4  WHAT A FALSE ACCEPT IS [T at a toy modulus + D].  If M z = 0 but some row fails, then e_t = D_t z
    is a nonzero family of polynomials with coefficients in [-3, 3] (asserted bound over the honest and
    tampered witnesses) and sum_t A_t e_t = 0: a Ring-SIS solution of infinity-norm <= 3 for the row
    keys.  At q = 3, N = 4 such false accepts exist and every one found compiles to that kernel vector.
    So:  ARX correctness  =  (z binary)  AND  (one linear equation),  under Ring-SIS on the ROW keys.

A5  COUNTS [T, arithmetic].  Witness bits, rows, and the size of the one equation.

PARAMETERS, ADDED AFTER ns1007e.  [X] "576 bits": at (q, N) = (257, 64) the row-key instance of ONE block is
broken at about 2^51 by generalized birthday, because its column count grows with the trace.  The identities
and the reduction below are unaffected; the one equation needs N = 256 (2304 bits) for up to ~130 blocks, or
N = 512 (4608 bits) for any trace, or re-keying per segment.  See experiments/ns1007e_sis_parameters.py.

WHAT THIS DOES NOT SAY.  The verifier here holds z.  A succinct verifier needs a commitment to z and a
proof of "binary and M z = 0" -- the native statement of lattice proof systems, not constructed here;
that proof is where coins re-enter.  No security level is claimed for (q, N) = (257, 64).  That binary
addition is linear given its carries is classical; what is recorded is the form -- the carry as the
(2 - X)-quotient, the meet as digit 1, rotation as X^r -- in which it meets the lane's hash.
"""
import random
import struct

Wd = 32
MASK = (1 << Wd) - 1
rng = random.Random(10074)

fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

# ---- Z[X] as coefficient lists -----------------------------------------------------------------
def bp(v, width=None):
    out = []
    while v: out.append(v & 1); v >>= 1
    return out + [0] * ((width or 0) - len(out))

def padd(*terms):
    """sum of (scalar, shift, poly) terms -> coefficient list."""
    n = max((len(p) + sh for _, sh, p in terms), default=0); out = [0] * n
    for s, sh, p in terms:
        for i, c in enumerate(p):
            if c: out[i + sh] += s * c
    return out

def pmul2mx(p):                                  # (2 - X) * p
    return padd((2, 0, p), (-1, 1, p))

def row_xor(u, v, x, m): return padd((1, 0, bp(u)), (1, 0, bp(v)), (-1, 0, bp(x)), (-2, 0, bp(m)))
def row_add(u, v, s, c, co, w=Wd):
    # c is the carry word with bits at degrees 1..w-1 (bit 0 always clear)
    return padd((1, 1, bp(u)), (1, 1, bp(v)), (-1, 1, bp(s)), (-1, 0, pmul2mx(bp(c))), (-2 * co, w, [1]))
def row_rot(v, y, hi, r, w=Wd): return padd((1, 0, bp(y)), (-1, r, bp(v)), (1, w, bp(hi)), (-1, 0, bp(hi)))

def carry(u, v, w=Wd):
    c = 0; cw = 0
    for d in range(w):
        ud, vd = (u >> d) & 1, (v >> d) & 1
        cw = (ud & vd) | (cw & (ud ^ vd))
        if d + 1 < w: c |= cw << (d + 1)
    return c, cw                                 # carry word (degrees 1..w-1), carry out
def rotl(v, r, w=Wd): return ((v << r) | (v >> (w - r))) & ((1 << w) - 1)

# =================================================================================================
print("A1  THE THREE IDENTITIES, w = 32")
ok = [0, 0, 0]; T = 2000
for _ in range(T):
    u, v = rng.getrandbits(Wd), rng.getrandbits(Wd)
    ok[0] += not any(row_xor(u, v, u ^ v, u & v))
    c, co = carry(u, v); ok[1] += not any(row_add(u, v, (u + v) & MASK, c, co))
    r = rng.randrange(1, Wd); ok[2] += not any(row_rot(v, rotl(v, r), v >> (Wd - r), r))
check("XOR  b_u + b_v = b_{u^v} + 2 b_{u&v}", ok[0] == T, f"{ok[0]}/{T}")
check("ADD  X(b_u + b_v - b_s) = (2 - X) c + 2 X^w co", ok[1] == T, f"{ok[1]}/{T}")
check("ROT  b_rot = X^r b_v - (X^w - 1) b_hi", ok[2] == T, f"{ok[2]}/{T}")

# =================================================================================================
print("\nA2  THE ROWS ARE SOUND ON BINARY WITNESSES, exhaustive at w = 4")
w4 = 4; R4 = range(1 << w4)
bad = tot = 0
for u in R4:
    for v in R4:
        for x in R4:
            for m in R4:
                tot += 1; bad += (not any(row_xor(u, v, x, m))) != (x == u ^ v and m == u & v)
check("XOR row holds iff x = u^v and m = u&v", bad == 0, f"{tot} tuples")
bad = tot = 0
for u in R4:
    for v in R4:
        tc, tco = carry(u, v, w4)
        for s in R4:
            for c in range(0, 1 << w4, 2):
                for co in (0, 1):
                    tot += 1
                    bad += (not any(row_add(u, v, s, c, co, w4))) != (s == (u + v) % 16 and (c, co) == (tc, tco))
check("ADD row holds iff s = u+v mod 2^w and (c, co) is the true carry", bad == 0, f"{tot} tuples")
bad = tot = 0
for r in range(1, w4):
    for v in R4:
        for y in R4:
            for hi in range(1 << r):
                tot += 1
                bad += (not any(row_rot(v, y, hi, r, w4))) != (y == rotl(v, r, w4) and hi == v >> (w4 - r))
check("ROT row holds iff y = rotl(v, r) and hi = v >> (w - r)", bad == 0, f"{tot} tuples")

# =================================================================================================
print("\nA3  ONE EQUATION FOR A CHACHA20 BLOCK")
z = []                       # the witness: list of [value, width]
rows = []                    # (kind, variable indices, r)
def var(val, width=Wd): z.append([val, width]); return len(z) - 1
def ADD(i, j):
    s = (z[i][0] + z[j][0]) & MASK; c, co = carry(z[i][0], z[j][0])
    k = var(s); rows.append(("add", (i, j, k, var(c), var(co, 1)), 0)); return k
def XOR(i, j):
    k = var(z[i][0] ^ z[j][0]); rows.append(("xor", (i, j, k, var(z[i][0] & z[j][0])), 0)); return k
def ROT(i, r):
    k = var(rotl(z[i][0], r)); rows.append(("rot", (i, k, var(z[i][0] >> (Wd - r), r)), r)); return k

def qr(st, a, b, c, d):
    st[a] = ADD(st[a], st[b]); st[d] = ROT(XOR(st[d], st[a]), 16)
    st[c] = ADD(st[c], st[d]); st[b] = ROT(XOR(st[b], st[c]), 12)
    st[a] = ADD(st[a], st[b]); st[d] = ROT(XOR(st[d], st[a]), 8)
    st[c] = ADD(st[c], st[d]); st[b] = ROT(XOR(st[b], st[c]), 7)

# RFC 7539 2.1.1 quarter-round vector
z0 = len(z); t = [var(x) for x in (0x11111111, 0x01020304, 0x9b8d6f43, 0x01234567)]
qr(t, 0, 1, 2, 3)
check("quarter round, RFC 7539 2.1.1", [z[i][0] for i in t] == [0xea2a92f4, 0xcb1cf8ce, 0x4581472e, 0x5881c4bb])
del z[z0:]; rows.clear()

key = bytes(range(32)); nonce = bytes([0, 0, 0, 9, 0, 0, 0, 0x4a, 0, 0, 0, 0])
init = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574, *struct.unpack("<8I", key), 1, *struct.unpack("<3I", nonce)]
st0 = [var(x) for x in init]; st = list(st0)
for _ in range(10):
    qr(st, 0, 4, 8, 12); qr(st, 1, 5, 9, 13); qr(st, 2, 6, 10, 14); qr(st, 3, 7, 11, 15)
    qr(st, 0, 5, 10, 15); qr(st, 1, 6, 11, 12); qr(st, 2, 7, 8, 13); qr(st, 3, 4, 9, 14)
mid = [z[i][0] for i in st]
st = [ADD(st[i], st0[i]) for i in range(16)]
out = [z[i][0] for i in st]
check("ChaCha20 block, RFC 7539 2.3.2", (mid[0], out[0], out[15]) == (0x837778ab, 0xe4e7f110, 0x4e3c50a2),
      f"{mid[0]:08x} {out[0]:08x} {out[15]:08x}")
kinds = {k: sum(1 for r in rows if r[0] == k) for k in ("add", "xor", "rot")}
check("336 additions, 320 xors, 320 rotations", kinds == {"add": 336, "xor": 320, "rot": 320}, str(kinds))

def row_poly(row, val):
    kind, ix, r = row; a = [val(i) for i in ix]
    if kind == "add": return row_add(*a)
    if kind == "xor": return row_xor(*a)
    return row_rot(*a, r)

def rmul(A, f, N, q):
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

N, q = 64, 257
keys = [[rng.randrange(q) for _ in range(N)] for _ in rows]
honest = lambda i: z[i][0]
check("every row D_t z = 0 over Z[X]", all(not any(row_poly(rw, honest)) for rw in rows), f"{len(rows)} rows")
total = [0] * N
for A, rw in zip(keys, rows): total = [(x + y) % q for x, y in zip(total, rmul(A, row_poly(rw, honest), N, q))]
check("M z = 0 in R_q: one ring element", not any(total))

uses = {}
for t_, rw in enumerate(rows):
    for i in rw[1]: uses.setdefault(i, []).append(t_)
acc = 0; T = 400; emax = 0
for _ in range(T):
    i = rng.randrange(len(z)); bit = rng.randrange(z[i][1])
    if rows[uses[i][0]][0] == "add" and i == rows[uses[i][0]][1][3] and bit == 0: bit = 1   # carry word has no bit 0
    tam = lambda j, i=i, bit=bit: z[j][0] ^ (1 << bit) if j == i else z[j][0]
    tot = [0] * N
    for t_ in uses[i]:
        e = row_poly(rows[t_], tam); emax = max(emax, max(abs(c) for c in e))
        tot = [(x + y) % q for x, y in zip(tot, rmul(keys[t_], e, N, q))]
    acc += not any(tot)
check("single flipped witness bits accepted", acc == 0, f"{acc}/{T}")

# =================================================================================================
print("\nA4  A FALSE ACCEPT IS A SHORT KERNEL VECTOR OF THE ROW KEYS")
check("row defects of a binary witness have coefficients in [-3, 3]", emax <= 3, f"max |e| = {emax}")
bound = 0
for _ in range(4000):                           # the bound over ARBITRARY binary words, not only near-honest ones
    a = [rng.getrandbits(Wd) for _ in range(4)]
    for e in (row_xor(*a), row_add(a[0], a[1], a[2], a[3] & ~1, rng.randrange(2)), row_rot(a[0], a[1], a[2] >> 16, 16)):
        bound = max(bound, max(abs(c) for c in e))
check("the same bound over arbitrary binary words", bound <= 3, f"max |e| = {bound}")
q4, N4, w4 = 3, 4, 3                             # toy: two XOR rows, find a false accept by search
K = [[rng.randrange(q4) for _ in range(N4)] for _ in range(2)]
found = good = 0
for _ in range(20000):
    a = [rng.randrange(1 << w4) for _ in range(8)]
    e = [row_xor(*a[:4]), row_xor(*a[4:])]
    if not any(any(x) for x in e): continue
    tot = [0] * N4
    for A, f in zip(K, e): tot = [(x + y) % q4 for x, y in zip(tot, rmul(A, f, N4, q4))]
    if not any(tot):
        found += 1; good += all(abs(c) <= 3 for f in e for c in f)
check("toy modulus: every false accept found is a nonzero family e, |e| <= 3, with sum A_t e_t = 0",
      found > 0 and good == found, f"{good}/{found}")

# =================================================================================================
print("\nA5  COUNTS")
bits = sum(wd for _, wd in z)
print(f"    witness: {len(z)} words, {bits} bits   rows: {len(rows)}   equation: {N} coefficients mod {q} = {N * 9} bits")
print(f"    non-linear obligations: {bits} booleanity checks, uniform; multiplication gates: 0")
check("arithmetic", bits == 16 * 32 + 336 * (32 + 32 + 1) + 320 * 64 + 320 * 32 + 80 * (16 + 12 + 8 + 7))

print()
print("PASS A1 A2 A3 A4 A5" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
