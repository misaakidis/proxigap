# R628 SectionB -- THE DEEP-ALI FORM OF THE SAFETY STATEMENT (unwrapping the group ring).
#
#   Domain      Omega = mu_h,  vanishing polynomial  v_Omega(y) = y^h - 1 = (y+1)^h  (char 2, h = 2^kappa)
#   Constraint  Etilde_j(y) = sum_{|T|=j, T subset S} y^{sum T}  in Z[y]   (INTEGER sums: no wrap)
#
# (B1)  Boolean phase (collision)  <=>  v_Omega | Etilde_3 mod 2  <=>  ord_{y=1}(Etilde_3 mod 2) >= h.
# (B2)  THE CARRY IS THE ALI QUOTIENT:  write Etilde_3 = (y^h - 1) Q + delta,  deg delta < h.
#       Then the wrap-parity vector K[r] = #{triples with odd wrap} mod 2 equals the image of Q
#       in F2[Z/h]  (i.e. sum_j Q_{r+jh} mod 2).   Verified identically, collisions or not.
# (B3)  Measure the exact order ord_{y=1}(Etilde_3) on the co-ball habitat -- the DEEP quotient's depth.
from itertools import combinations
import random

def etilde(S, j):
    d = {}
    for T in combinations(S, j):
        s = sum(T); d[s] = d.get(s, 0) + 1
    return d                                    # sparse Z[y]

def ord_at_1_mod2(d, deg_cap):
    """order of vanishing at y=1 of (d mod 2) in F2[y]; returns None if the poly is 0."""
    c = [0]*(deg_cap+1)
    for e, v in d.items(): c[e] ^= (v & 1)
    if not any(c): return None
    o = 0
    while True:
        if sum(c) % 2: return o      # (y+1) | c  <=>  c(1) = 0  <=>  coefficient sum even
        # divide by (y+1) in F2[y]: c = (y+1)*b  => b_i = c_{i+1} + b_{i+1}
        b = [0]*len(c)
        for i in range(len(c)-2, -1, -1): b[i] = c[i+1] ^ b[i+1]
        c = b; o += 1
        if not any(c): return None

def carry_vec(S, h):
    K = [0]*h
    for T in combinations(S, 3):
        cs = sum(T); K[cs % h] ^= (cs // h) & 1
    return K

def quotient_image(S, h):
    """Q = Etilde_3 div (y^h - 1) over Z; return its image in F2[Z/h]."""
    d = etilde(S, 3); maxdeg = max(d) if d else 0
    nblk = maxdeg // h + 1
    # coefficients c[r][q]
    c = [[0]*(nblk+1) for _ in range(h)]
    for e, v in d.items(): c[e % h][e // h] += v
    img = [0]*h
    for r in range(h):
        # q_{r,q} = -sum_{q'>q} c[r][q'] ;  sum_q q_{r,q} = -sum_q' q' c[r][q']
        tot = 0
        for q in range(nblk+1):
            tot -= q * c[r][q]
        img[r] = tot & 1
    return img

def habitat(h):
    out = []; k = h.bit_length()-1
    for a in range(1, k):
        size = h >> a
        for cpos in range(1 << a):
            B = [cpos + (i << a) for i in range(size)]
            if size == 2:
                out.append((a, cpos, None, tuple(sorted(set(range(h))-set(B)))))
            else:
                for hb in (0, 1):
                    Hb = [x for x in B if ((x >> a) & 1) == hb]
                    for P in combinations(Hb, 2):
                        out.append((a, cpos, P, tuple(sorted(set(range(h))-(set(B)-set(P))))))
    return out

print("== (B2) THE CARRY IS THE ALI QUOTIENT:  K == image of Etilde_3/(y^h-1) in F2[Z/h] ==")
random.seed(7)
for h in (8, 16, 32):
    bad = 0; n = 0
    for _ in range(400):
        m = random.randint(3, h); S = sorted(random.sample(range(h), m)); n += 1
        if carry_vec(S, h) != quotient_image(S, h): bad += 1
    print(f"  h={h:3d}: random supports {n}: mismatches {bad}")
for h in (16, 32):
    bad = 0; n = 0
    for _, _, _, S in habitat(h):
        n += 1
        if carry_vec(list(S), h) != quotient_image(list(S), h): bad += 1
    print(f"  h={h:3d}: habitat {n}: mismatches {bad}")

print("== (B1)/(B3) ord_{y=1}(Etilde_3 mod 2) : collisions are exactly ord >= h ==")
for h in (8, 16):
    ok = 0; tot = 0; orders = {}
    for m in range(3, h+1):
        for S in combinations(range(h), m):
            d = etilde(S, 3); o = ord_at_1_mod2(d, 3*(h-1))
            coll = all(v % 2 == 0 for v in
                       [sum(cnt for e, cnt in d.items() if e % h == r) for r in range(h)])
            tot += 1
            if (o is None or o >= h) == coll: ok += 1
            if coll: orders[o] = orders.get(o, 0) + 1
    print(f"  h={h:3d}: equivalence ord>=h <=> collision: {ok}/{tot};  collision order profile {dict(sorted(orders.items(), key=lambda t:(t[0] is None, t[0])))}")

print("== (B3) exact order profile on the co-ball habitat (h = 3(h-1) is the degree cap) ==")
for h in (16, 32, 64):
    prof = {}
    for a, cpos, P, S in habitat(h):
        o = ord_at_1_mod2(etilde(list(S), 3), 3*(h-1))
        prof.setdefault(a, {}).setdefault(o, 0)
        prof[a][o] += 1
    print(f"  h={h:3d}:  by ball scale a -> {{order: count}}: " +
          "; ".join(f"a={a}: {dict(sorted(v.items(), key=lambda t:(t[0] is None, t[0])))}" for a, v in sorted(prof.items())))
