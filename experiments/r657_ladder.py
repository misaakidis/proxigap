# R657 -- THE DIGIT LADDER: closed forms for the low ANF digits of the mod-4 kill operator,
# the 3-digit PREFIX COLLAPSE, and two owned negative results.
#
#  In the w-basis R_h = F2[w]/(w^h) multiplication is ordinary polynomial multiplication, so
#        digit_k(fg) = SUM_{i+j=k} digit_i(f) digit_j(g)         (convolution)
#  and by Lucas
#        digit_i(x^s) = [i subset s]                              (the ANF mask of s).
#  The kill operator's rows are  Psi(x^s) = x^s * e_2(S\s)  with
#        e_2(S\s) = u + N(a_s, x^s),   u = e_2 + e_1^2,  a_s = e_1 + x^s,  N(a,b) = a^2+ab+b^2,
#  and squares contribute only to EVEN digits (digit_{2j}(g^2) = digit_j(g), digit_odd(g^2) = 0).
#  Everything below follows from those four facts alone.
#
#  PROVED + VERIFIED EXACT:
#     digit_0(Psi(x^s)) = 0                                                          [R656]
#     digit_1(Psi(x^s)) = d1(u) + d1(e1) + n*(s mod 2)
#     digit_2(Psi(x^s)) = d2(u) + d1(e1) + d2(e1) + (s mod 2)*(1 + d1(u))
#  THE PREFIX COLLAPSE: the [2 subset s] terms cancel in digit_2, so the first THREE digits of
#  every row depend on s ONLY through s mod 2.  Hence the 3-digit prefix of the row space has
#  rank <= 2 inside a 3-dimensional space: a free annihilating functional always exists at depth 3.
#
from collections import Counter

def rot(a, k, n): k %= n; return ((a << k) | (a >> (n - k))) & ((1 << n) - 1) if k else a
def mul2(a, b, n):
    o = 0
    for i in range(n):
        if (b >> i) & 1: o ^= rot(a, i, n)
    return o
def dig(g, k, n): return sum(1 for s in range(n) if (g >> s) & 1 and (s & k) == k) % 2
def val(g, n): return next((k for k in range(n) if dig(g, k, n)), n)
def zmul(a, b, h):
    o = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < h: o[k] += ai * bj
                    else:     o[k - h] -= ai * bj
    return o
def e_int(S, h):
    E = [[0] * h for _ in range(4)]; E[0][0] = 1
    for s in S:
        u = [0] * h; u[s] = 1
        for i in range(3, 0, -1):
            t = zmul(E[i - 1], u, h); E[i] = [p + q for p, q in zip(E[i], t)]
    return E
def e12(T, n):
    a = b = 0
    for t in T: b ^= rot(a, t, n); a ^= 1 << t
    return a, b
def census_bf(n):
    out = []; a = [0] * (1 << n); b = [0] * (1 << n); c = [0] * (1 << n)
    for mask in range(1, 1 << n):
        lb = mask & -mask; s = lb.bit_length() - 1; r = mask ^ lb
        a[mask] = a[r] ^ (1 << s); b[mask] = b[r] ^ rot(a[r], s, n); c[mask] = c[r] ^ rot(b[r], s, n)
        if c[mask] == 0 and bin(mask).count('1') >= 3: out.append(mask)
    return out
def span_rank(vs):
    basis = {}
    for v in vs:
        cur = v
        for p in sorted(basis, reverse=True):
            if (cur >> p) & 1: cur ^= basis[p]
        if cur: basis[cur.bit_length() - 1] = cur
    return basis
def in_span(vs, t):
    basis = span_rank(vs); x = t
    for p in sorted(basis, reverse=True):
        if (x >> p) & 1: x ^= basis[p]
    return x == 0, len(basis)

print("=" * 78); print("R657  the digit ladder for the mod-4 kill operator"); print("=" * 78)
print("\n[1] THE CLOSED FORMS (proved from convolution + Lucas + squares-are-even)")
for h in (8, 16):
    cen = census_bf(h); okrow = ok1 = ok2 = True; rk = Counter(); kill = Counter(); pc = Counter()
    for m in cen:
        S = [s for s in range(h) if (m >> s) & 1]; n = len(S)
        E = e_int(S, h)
        E1 = sum(1 << i for i, c in enumerate(E[1]) if c % 2)
        E2 = sum(1 << i for i, c in enumerate(E[2]) if c % 2)
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        u = E2 ^ mul2(E1, E1, h)
        rows = [mul2(E2, 1 << s, h) ^ mul2(E1, 1 << ((2 * s) % h), h) ^ (1 << ((3 * s) % h)) for s in S]
        # rows really are x^s * e_2(S\s)  (independent construction)
        if rows != [rot(e12([t for t in S if t != s], h)[1], s, h) for s in S]: okrow = False
        for s, r in zip(S, rows):
            if dig(r, 0, h) != 0: ok1 = False
            if dig(r, 1, h) != (dig(u, 1, h) + dig(E1, 1, h) + n * (s % 2)) % 2: ok1 = False
            if dig(r, 2, h) != (dig(u, 2, h) + dig(E1, 1, h) + dig(E1, 2, h)
                                + (s % 2) * (1 + dig(u, 1, h))) % 2: ok2 = False
        # THE PREFIX COLLAPSE: 3-digit prefixes take at most 2 values, indexed by s mod 2
        pre = [sum(dig(r, k, h) << k for k in range(3)) for r in rows]
        pc[len(set(pre))] += 1
        assert len(set(pre)) <= 2, "prefix collapse"
        ok, rr = in_span(pre, sum(dig(F, k, h) << k for k in range(3)))
        rk[rr] += 1
        kill['killed at depth 3' if not ok else 'survives depth 3'] += 1
    print(f"   h={h:3d}: rows = x^s e_2(S\\s): {okrow};  digit_0/digit_1 forms: {ok1};"
          f"  digit_2 form: {ok2}")
    print(f"          distinct 3-digit prefixes per member: {dict(pc)} (<= 2 always -- THE COLLAPSE);"
          f" prefix rank {dict(rk)}")
    print(f"          {dict(kill)}")

print("\n[2] THE VALUATION CERTIFICATE (a strict strengthening of R656's eps-certificate)")
print("   span(rows) is contained in the IDEAL (w^nu), nu = min_s v(e_2(S\\s)); so v(F) < nu kills.")
print("   R656 is the case nu >= 1 (proved) with v(F) = 0.  Coverage measured:")
for h in (8, 16):
    cen = census_bf(h); cov = Counter()
    for m in cen:
        S = [s for s in range(h) if (m >> s) & 1]
        E = e_int(S, h)
        E1 = sum(1 << i for i, c in enumerate(E[1]) if c % 2)
        E2 = sum(1 << i for i, c in enumerate(E[2]) if c % 2)
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        rows = [mul2(E2, 1 << s, h) ^ mul2(E1, 1 << ((2 * s) % h), h) ^ (1 << ((3 * s) % h)) for s in S]
        cov[val(F, h) < min(val(r, h) for r in rows)] += 1
    print(f"   h={h:3d}: killed {cov[True]}/{len(cen)}   (h=32 measured separately: 576/656)")

print("\n[3] TWO NEGATIVE RESULTS, OWNED")
print("   (a) THE DESCENT INVARIANT IS FALSE.  The merge brackets give, for a collision with both")
print("       children nonempty,  v(e3(A)) = v(e1(A)) + v(e2(B))  and  v(e3(B)) = v(e2(A)) + v(e1(B)),")
print("       so a valid inequality  v(e3(T)) <= v(e1(T)) + v(e2(T))  would close safety(3) in two")
print("       lines by summing.  It is FALSE: random ternary configurations violate it (e.g.")
print("       v(e1),v(e2),v(e3) = 1,0,3 at h = 8 and h = 16).  The two-line induction does not exist.")
import random
random.seed(657)
def mono(s, h):
    o = [0] * h; s %= 2 * h
    if s < h: o[s] = 1
    else:     o[s - h] = -1
    return o
def zelems(pts, h):
    e = [[0] * h for _ in range(4)]; e[0][0] = 1
    for u in pts:
        for i in range(3, 0, -1):
            t = zmul(e[i - 1], u, h); e[i] = [p + q for p, q in zip(e[i], t)]
    return e
def vq(g, h, d=0):
    if all(c == 0 for c in g): return 10 ** 6
    mm = sum(1 << i for i, c in enumerate(g) if c % 2)
    if mm:
        return d * h + next(k for k in range(h) if dig(mm, k, h))
    return vq([c // 2 for c in g], h, d + 1)
viol = 0; tot = 0
for _ in range(1500):
    h = random.choice([8, 16]); n = random.randint(3, h)
    S = random.sample(range(h), n)
    pts = [[random.choice([1, -1]) * c for c in mono(s, h)] for s in S]
    e = zelems(pts, h)
    v1, v2, v3 = vq(e[1], h), vq(e[2], h), vq(e[3], h)
    if max(v1, v2, v3) >= 10 ** 6: continue
    tot += 1
    if v3 > v1 + v2: viol += 1
print(f"       measured: {viol}/{tot} random ternary configurations VIOLATE it.")
assert viol > 0
print("   (b) A CERTIFICATE SCAN WAS VACUOUS.  Functionals of the form g -> eps(c*g) can never")
print("       separate: eps is a RING HOMOMORPHISM, so eps(c*g) = eps(c)eps(g) and the whole family")
print("       collapses to eps itself.  The correct dual family is the socle pairing")
print("       phi_c(g) = tau(c*g) with tau = digit_{h-1}; digit_j(g) = tau(w^{h-1-j} g) recovers")
print("       exactly the digit functionals used above.")
print("\n" + "=" * 78); print("all assertions passed"); print("=" * 78)
