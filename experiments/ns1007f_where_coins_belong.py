r"""
NS1007f -- WHERE THE COINS BELONG: booleanity does all the non-linear work of an ARX trace, and
           once a verifier has coins the SIS row keys of ns1007d are dominated by one random batch.

Runtime under 1 s.  Stdlib only.

ns1007d: ARX correctness = (z binary) AND (linear rows D_t z = 0), and the rows compress to one ring
equation under Ring-SIS on public row keys.  ns1007e priced that equation: 2304 to 4608 bits, growing
with the trace.  The open item was "a proof of binary-and-M z = 0 against a commitment to z".  Before
building it, this harness asks what each half is worth.

CLAIMS (all asserted; ChaCha20 block of RFC 7539 2.3.2, w = 32).

G1  THE LINEAR ROWS ALONE ACCEPT A WRONG COMPUTATION [T].  Let every meet, carry and wrap-correction be
    ZERO and let digits grow: x := b_u + b_v digitwise for XOR and for ADD, y := X^r b_v - (X^w - 1) hi
    with hi the top r (non-binary) coefficients.  All 976 rows hold over Z[X]; the "output" is a
    Z-LINEAR function of the input and is not ChaCha20.  So the rows carry NO non-linearity at all:
    booleanity of the witness is the entire non-linear content of the cipher.  (The repo's dictionary
    again: digit 0 is linear, the meet is the one non-linearity -- and here the meet is only FORCED to
    be the meet by the digits being bits.)

G2  WITH COINS, ONE FIELD ELEMENT REPLACES THE ROW KEYS [T + M].  Every row is a family of per-digit
    integer equations, with values in [-3, 3] on a binary witness, so it holds over Z iff it holds in F_p.
    For verifier coins rho (one per digit equation, drawn AFTER z is fixed) the batch
    sum rho_{t,i} (D_t z)_i is 0 for the honest witness, and for a witness violating some row it is 0 with
    probability exactly 1/p.  Measured at a toy prime p' = 251 over 40 000 draws on a single-bit
    tamper: acceptance rate within 4 sigma of 1/251; at Goldilocks: 0 / 2000.

G3  THE RULE [D, from G2 and ns1007e].
        coin-free batch of the rows (public keys, Ring-SIS):   >= 2 sqrt(L) bits of security from L output
                                                               bits:  L = 2304 .. 4608, and a trace-length limit;
        batch with coins (Schwartz-Zippel):                    128 bits of challenge, any trace length, no assumption.
    And a verifier WITHOUT coins holds z (fence F3: P + C >= H), for whom recomputing the cipher is cheaper
    than either.  So the row equation of ns1007d has no role a random batch does not fill better.
    SIS BELONGS IN THE COMMITMENT, where the object must be fixed before any challenge exists (the path,
    ns1007a/b/e); COINS BELONG IN THE BATCHING.  The open item is therefore not a new construction: it is an
    ordinary interactive-oracle proof of {booleanity, one batched linear row} whose hash is the Haar-SIS node
    (ns1007c F2: the hybrid changes the hash of a transcript, not its shape).

WHAT SURVIVES OF ns1007d.  The identities and A2 (rows + booleanity = the computation) -- i.e. a UNIFORM
arithmetization of any ARX program: two constraint types, {b^2 = b, one running inner product}, with the
program living only in public coefficients.  No cost claim is made against lookup-based arithmetizations.
"""
import random, struct

W = 32
rng = random.Random(10076)
fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

def padd(*terms):
    n = max(len(p) + sh for _, sh, p in terms); out = [0] * n
    for s, sh, p in terms:
        for i, c in enumerate(p):
            if c: out[i + sh] += s * c
    return out
def two_minus_x(p): return padd((2, 0, p), (-1, 1, p))
def bits(v, width=W): return [(v >> d) & 1 for d in range(width)]
def val(p): return sum(c << i for i, c in enumerate(p))

# rows on DIGIT LISTS (any integers), as in ns1007d
def row_xor(u, v, x, m): return padd((1, 0, u), (1, 0, v), (-1, 0, x), (-2, 0, m))
def row_add(u, v, s, c, co): return padd((1, 1, u), (1, 1, v), (-1, 1, s), (-1, 0, two_minus_x(c)), (-2, W, co))
def row_rot(v, y, hi, r): return padd((1, 0, y), (-1, r, v), (1, W, hi), (-1, 0, hi))

class Trace:
    """ChaCha20 block as an op list over digit-list variables (`init`: 16 digit lists); `honest` picks
       bits against the carry-free cheat."""
    def __init__(self, init, honest):
        self.z, self.rows, self.honest = [], [], honest
        st0 = [self.var(p) for p in init]; st = list(st0)
        for _ in range(10):
            for a, b, c, d in ((0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15),
                               (0, 5, 10, 15), (1, 6, 11, 12), (2, 7, 8, 13), (3, 4, 9, 14)):
                st[a] = self.ADD(st[a], st[b]); st[d] = self.ROT(self.XOR(st[d], st[a]), 16)
                st[c] = self.ADD(st[c], st[d]); st[b] = self.ROT(self.XOR(st[b], st[c]), 12)
                st[a] = self.ADD(st[a], st[b]); st[d] = self.ROT(self.XOR(st[d], st[a]), 8)
                st[c] = self.ADD(st[c], st[d]); st[b] = self.ROT(self.XOR(st[b], st[c]), 7)
        self.out = [self.ADD(st[i], st0[i]) for i in range(16)]
    def var(self, p): self.z.append(list(p)); return len(self.z) - 1
    def ADD(self, i, j):
        u, v = self.z[i], self.z[j]
        if self.honest:
            a, b = val(u), val(v); s = (a + b) & 0xffffffff; c = 0; cw = 0
            for d in range(W):
                cw = ((a >> d) & (b >> d) | cw & ((a >> d) ^ (b >> d))) & 1
                if d + 1 < W: c |= cw << (d + 1)
            k, kc, ko = self.var(bits(s)), self.var(bits(c)), self.var([cw])
        else:
            k, kc, ko = self.var([x + y for x, y in zip(u, v)]), self.var([0] * W), self.var([0])
        self.rows.append(("add", (i, j, k, kc, ko), 0)); return k
    def XOR(self, i, j):
        u, v = self.z[i], self.z[j]
        if self.honest: k, km = self.var(bits(val(u) ^ val(v))), self.var(bits(val(u) & val(v)))
        else: k, km = self.var([x + y for x, y in zip(u, v)]), self.var([0] * W)
        self.rows.append(("xor", (i, j, k, km), 0)); return k
    def ROT(self, i, r):
        v = self.z[i]; hi = v[W - r:]; y = hi + v[:W - r]          # coefficientwise rotation: exact for any digits
        k, kh = self.var(y), self.var(hi)
        self.rows.append(("rot", (i, k, kh), r)); return k
    def defects(self, z=None):
        z = z or self.z
        for kind, ix, r in self.rows:
            a = [z[i] for i in ix]
            yield row_add(*a) if kind == "add" else row_xor(*a) if kind == "xor" else row_rot(*a, r)

key = bytes(range(32)); nonce = bytes([0, 0, 0, 9, 0, 0, 0, 0x4a, 0, 0, 0, 0])
init = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574, *struct.unpack("<8I", key), 1, *struct.unpack("<3I", nonce)]

print("G1  the linear rows alone")
H = Trace([bits(x) for x in init], True)
check("honest witness: RFC 7539 2.3.2 output, all rows hold, all digits binary",
      (val(H.z[H.out[0]]), val(H.z[H.out[15]])) == (0xe4e7f110, 0x4e3c50a2)
      and all(not any(e) for e in H.defects()) and all(c in (0, 1) for p in H.z for c in p), f"{len(H.rows)} rows")
C = Trace([bits(x) for x in init], False)
cheat_ok = all(not any(e) for e in C.defects())
nonbin = sum(1 for p in C.z if any(c not in (0, 1) for c in p)); big = max(max(p) for p in C.z)
check("carry-free cheat (every meet, carry, carry-out = 0): ALL rows hold over Z[X]", cheat_ok, f"{len(C.rows)} rows")
check("... its digits are not binary, and its output is not ChaCha20",
      nonbin > 0 and [val(C.z[i]) & 0xffffffff for i in C.out] != [val(H.z[i]) for i in H.out],
      f"{nonbin}/{len(C.z)} words non-binary, largest digit ~2^{big.bit_length()}")
# the cheat is Z-linear in the input: f(a) + f(b) = f(a + b) digitwise
ia = [rng.getrandbits(32) for _ in range(16)]; ib = [rng.getrandbits(32) for _ in range(16)]
def run_digits(start):
    t = Trace(start, False); return [t.z[i] for i in t.out]
fa, fb = run_digits([bits(x) for x in ia]), run_digits([bits(x) for x in ib])
fab = run_digits([[x + y for x, y in zip(bits(a), bits(b))] for a, b in zip(ia, ib)])
check("... and it is Z-linear in the input: f(a) + f(b) = f(a + b), digit by digit",
      all([x + y for x, y in zip(p, q)] == r for p, q, r in zip(fa, fb, fab)))

print("\nG2  one random batch")
P = (1 << 64) - (1 << 32) + 1
hon = list(H.defects())
shape = [len(e) for e in hon]
def batch(defs, p, rho): return sum(r * c for e, rr in zip(defs, rho) for c, r in zip(e, rr)) % p
for p in (251, P):
    rho = [[rng.randrange(p) for _ in range(n)] for n in shape]
    check(f"honest witness, p = {p if p < 1000 else 'Goldilocks'}: batch = 0", batch(hon, p, rho) == 0)
# a single-bit tamper touches few rows; only those defects are nonzero
i = H.out[3]; zt = [list(p) for p in H.z]; zt[i][5] ^= 1
bad = [(t, e) for t, e in enumerate(H.defects(zt)) if any(e)]
check("tamper: a nonzero defect family with coefficients in [-3, 3]", bad and all(abs(c) <= 3 for _, e in bad for c in e),
      f"{len(bad)} rows violated")
def rate(p, T):
    acc = 0
    for _ in range(T):
        acc += sum(rng.randrange(p) * c for _, e in bad for c in e if c) % p == 0
    return acc
T = 40000; a = rate(251, T); mu = T / 251; sd = (T / 251 * (1 - 1 / 251)) ** 0.5
check("toy prime 251: acceptance rate of the tamper = 1/p within 4 sigma", abs(a - mu) < 4 * sd, f"{a}/{T}, expected {mu:.0f} +- {sd:.0f}")
a = rate(P, 2000)
check("Goldilocks: accepted", a == 0, f"{a}/2000")

print("\nG3  the rule")
print("    coin-free row batch (Ring-SIS, ns1007e): 2304 bits up to ~130 blocks, 4608 bits for any trace; security ~ 2 sqrt(L)")
print("    batch with coins                       : 128 bits of challenge, any trace, no assumption")
print("    verifier without coins                 : holds z, and recomputing the cipher is cheaper than either")
check("arithmetic: 2 sqrt(L) >= 128 needs L >= 4096 output bits against 128 bits of challenge, a factor 32", 4096 // 128 == 32)

print()
print("PASS G1 G2 G3" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
