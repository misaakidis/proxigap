"""NS1001 §2–§3 — the joint rung and the core lemma for pencils, checked over F_p at n = 16 (runtime ~20 s).

Claims (both field-free, proved in notes/PRIZE_PROOF_NS1001_20260906.md):
  §2(b)  for a pencil (f1, f2) with joint rung a0 (largest a0 with both words agreeing with codewords on a common set of size k + a0),
         two bad gammas with error sets T, T' satisfy |T \ T'| >= a - a0.
  §3(a)  two sets pierced by the pencil with the SAME certificate gamma and |T \ T'| = s <= a have their core R = T ∩ T' pierced by
         C_gamma = C1 + gamma*C2 at rung a + s (coefficients at X-degrees [t-s, t+a-1] vanish), and every t-set through R is pierced by
         C_gamma at rung a.
Instances: n = 16, p = 97, (k, a) = (8, 4) and (8, 3); random pencils, the hidden-codeword pencil (a0 = a-1), and a two-term/free-row pencil.
"""
import itertools, random
random.seed(1)
p = 97; n = 16
g = next(x for x in range(2, p) if pow(x, n, p) == 1 and pow(x, n // 2, p) != 1)
L = [pow(g, i, p) for i in range(n)]
def pmul(A, B):
    C = [0] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a:
            for j, b in enumerate(B): C[i + j] = (C[i + j] + a * b) % p
    return C
def V(T):
    c = [1]
    for x in T: c = pmul(c, [(-x) % p, 1])
    return c
def win(C, T, t, a, lo=None):
    P = pmul(C, V(T)); lo = t if lo is None else lo
    return [P[j] if j < len(P) else 0 for j in range(lo, t + a)]
def rank2(u, v):
    if all(x == 0 for x in u) and all(x == 0 for x in v): return 0
    for i in range(len(u)):
        for j in range(len(u)):
            if (u[i] * v[j] - u[j] * v[i]) % p: return 2
    return 1
def certificates(C1, C2, t, a):
    out = {}
    for T in itertools.combinations(L, t):
        u, v = win(C1, T, t, a), win(C2, T, t, a)
        if rank2(u, v) == 1 and any(v):
            j = next(i for i, x in enumerate(v) if x); gam = (-u[j] * pow(v[j], -1, p)) % p
            out.setdefault(gam, []).append(T)
    return out
def joint_rung(C1, C2, t, a, k):
    # largest a0 such that some set S of size k+a0 has both words extending to codewords: window of length a0 on T=complement vanishes
    best = 0
    for a0 in range(1, a):
        tt = n - k - a0
        for T in itertools.combinations(L, tt):
            if not any(win(C1, T, tt, a0)) and not any(win(C2, T, tt, a0)): best = a0; break
        else: break
    return best
def check(C1, C2, k, a, label):
    t = n - k - a; hi = n - k
    cert = certificates(C1, C2, t, a)
    a0 = joint_rung(C1, C2, t, a, k)
    # §2(b): distinct certificates => |T \ T'| >= a - a0
    gams = list(cert)
    for i in range(len(gams)):
        for j in range(i + 1, len(gams)):
            for T in cert[gams[i]]:
                for Tp in cert[gams[j]]:
                    assert len(set(T) - set(Tp)) >= a - a0, (label, a0, T, Tp)
    # §3(a): same certificate, s <= a => core pierced at rung a+s by C_gamma and every t-set through the core pierced
    ncore = 0
    for gam, Ts in cert.items():
        Cg = [(x + gam * y) % p for x, y in zip(C1, C2)]
        for T in Ts:
            for Tp in Ts:
                s = len(set(T) - set(Tp))
                if 0 < s <= a:
                    R = tuple(sorted(set(T) & set(Tp), key=L.index))
                    assert not any(win(Cg, R, t, a, lo=t - s)), (label, "core not pierced", T, Tp)
                    for N in itertools.combinations([x for x in L if x not in R], s):
                        Tpp = R + N
                        assert not any(win(Cg, Tpp, t, a)), (label, "star member not pierced")
                    ncore += 1
    print(f"{label}: (k,a)=({k},{a}) census {len(cert)}, joint rung a0={a0}, min separation {min([len(set(T)-set(Tp)) for gi in gams for gj in gams if gi!=gj for T in cert[gi] for Tp in cert[gj]] or [None])}, core checks {ncore}")
    return len(cert), a0
for (k, a) in ((8, 4), (8, 3)):
    hi = n - k
    for r in range(3):
        C1 = [random.randrange(p) for _ in range(hi)]; C2 = [random.randrange(p) for _ in range(hi)]
        check(C1, C2, k, a, f"random pencil {r}")
    # hidden-codeword pencil: both words supported on Q of size t+1 (as functions on mu_n), i.e. jointly close at rung a-1
    t = n - k - a
    Q = random.sample(range(n), t + 1)
    def high_part(vals):  # values on mu_n -> polynomial of degree < n -> high part (degrees k..n-1) reindexed to degree 0..hi-1
        # interpolate: f(x) = sum_j c_j x^j, c_j = (1/n) sum_i vals[i] L[i]^{-j}
        c = [(pow(n, -1, p) * sum(vals[i] * pow(L[i], (-j) % n, p) for i in range(n))) % p for j in range(n)]
        return c[k:]
    v1 = [0] * n; v2 = [0] * n
    for i in Q: v1[i] = random.randrange(1, p); v2[i] = random.randrange(1, p)
    cen, a0 = check(high_part(v1), high_part(v2), k, a, "hidden-codeword pencil (support t+1)")
    assert a0 == a - 1 and cen <= t + 1
    # free-row / two-term pencil at (8,4): M = 2, words on one residue class after no defect: C1 = X^2 - X^{t+2}? use O026 §115 form vs x^k
    if a == 4:
        C1 = [0] * hi; C1[2] = 1; C1[t + 2] = (-1) % p; C2 = [0] * hi; C2[0] = 1
        cen, a0 = check(C1, C2, k, a, "two-term line X^2 - X^{t+2} vs x^k")
print("NS1001 §2(b) and §3(a) hold on every instance tested")

# ---- NS1001 §6: Bad_a (all S with |S| >= k+a, MCA definition) equals Cert_a (exact-size rank-one certificates) ----
def bad_mca(C1, C2, k, a):
    """gamma is bad iff exists S, |S| >= k+a, with f1+gamma f2 close on S and (f1,f2) not jointly close on S; closeness on S = window of length
    a' = n-k-|T| on T = complement vanishes (O026 §109(a))."""
    bad = set()
    for tt in range(0, n - k - a + 1):            # |T| = tt <= t, |S| = n - tt >= k + a
        aa = n - k - tt
        for T in itertools.combinations(L, tt):
            u, v = win(C1, T, tt, aa), win(C2, T, tt, aa)
            joint = not any(u) and not any(v)
            if joint: continue
            # gammas with u + gamma v == 0
            if not any(v):
                continue                          # then u + gamma v = u != 0 for all gamma
            j = next(i for i, x in enumerate(v) if x); gam = (-u[j] * pow(v[j], -1, p)) % p
            if all((u[i] + gam * v[i]) % p == 0 for i in range(aa)): bad.add(gam)
    return bad
for (k, a) in ((8, 4), (8, 3), (8, 5)):
    t = n - k - a; hi = n - k
    for r in range(2):
        C1 = [random.randrange(p) for _ in range(hi)]; C2 = [random.randrange(p) for _ in range(hi)]
        assert bad_mca(C1, C2, k, a) == set(certificates(C1, C2, t, a)), ("§6", k, a, r)
    Q = random.sample(range(n), t + 1); v1 = [0]*n; v2 = [0]*n
    for i in Q: v1[i] = random.randrange(1, p); v2[i] = random.randrange(1, p)
    def hp(vals): return [(pow(n, -1, p) * sum(vals[i] * pow(L[i], (-j) % n, p) for i in range(n))) % p for j in range(n)][k:]
    assert bad_mca(hp(v1), hp(v2), k, a) == set(certificates(hp(v1), hp(v2), t, a)), ("§6 hidden", k, a)
    if a == 4:
        C1 = [0]*hi; C1[2] = 1; C1[t+2] = (-1) % p; C2 = [0]*hi; C2[0] = 1
        assert bad_mca(C1, C2, k, a) == set(certificates(C1, C2, t, a)), "§6 two-term"
print("NS1001 §6 holds: Bad_a (MCA definition, all |S| >= k+a) == Cert_a on every instance tested")
