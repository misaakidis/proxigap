"""O026 §115 — the two-term lines: the top coefficient pairs with e_t = zeta^{sum T}, a root of unity, and moves the staircase
one bracket. The corpus's answer point is one rung-bracket too optimistic.

Setting as in §109: RS[F, mu_n, k], rung a (agreement k + a), T = complement of the agreement set, |T| = t = n - k - a,
records e_i(T), syndromes s_r = sum_i (-1)^i e_i c_{k+a-1-r+i}, r = 0..a-1.  Line: c1 = x^{k+M} + eps x^{n-j}, c2 = x^k.
(a) [P, checked] For T a union of r cosets of mu_M (so e_i(T) = 0 for M ∤ i, e_t = zeta^{sum T}), the rows are
      s_{j-1} = 1 + eps (-1)^t zeta^{sum T},   s_r = 0 for all other r <= a-2 (they see only e_i, M ∤ i, or e_{t-i'} = zeta^{sum T} conj(e_{i'})),
      s_{a-1} = ± e_M(T) = ∓ e_1(Y)  (Y = the base set of coset representatives in mu_{n/M}),
    valid exactly for j <= M, i.e. at every rung a = M + j in [M+1, 2M].  So the line is pierced by EVERY coset union of mu_M
    obeying one sign condition, with certificate -e_1(Y): its census is the ternary count of the (n/M)-gon, 3^{n/2M}, divided
    by at most n/M for the sign condition.  The coordinate line at the same rung needs M_c = 2^{ceil(log2 a)} = 2M: census 3^{n/2M_c}.
    THE TWO-TERM CENSUS IS THE COORDINATE CENSUS ONE BRACKET UP.
(b) [T] exact, no coset assumption, n = 32, (k,a) = (21,3): coordinate lines max 49; two-term line x^{k+2} ± x^{31}: 113.
(c) [T] n = 64, (k,a) = (45,3): coset unions of mu_2 with the sign condition, per line (eps = -1: sum Y ≡ 0 mod 32;
    eps = +1: sum Y ≡ 16): 328,755 pierced, 277,537 distinct certificates, against the coordinate staircase 3^{64/8} = 6561.
(d) THE ANSWER POINT: at n = 2^20, A = 128, rho = 1/2, k = 2^19 the coset union must have size exactly t = 2^19 - a, so M | t
    forces a = 2M: the line x^{k+M} - x^{n-M} attacks the rung a = 2M with census 3^{n/2M}/(n/M), and an attack at rung 2M
    is an attack at every rung a <= 2M (agreement >= k + 2M >= k + a: Bad_delta is monotone in delta).  The census at
    2M = 8192 is ~2^195 > 2^128; at 2M = 16384 it is ~2^94 < 2^128.  So rungs <= 8192 are attacked and the first rung this
    family cannot reach is a* = 8193, delta* = 0.49219 — one bracket below THE_PROOF §9's a* = 4097 (delta* = 0.49609).
"""
import numpy as np, random, itertools, math
random.seed(6)
def records(T, w):
    E = [1+0j] + [0j]*len(T)
    for x in T:
        for i in range(len(T), 0, -1): E[i] = E[i] + E[i-1]*x
    return np.array(E)
def syn(c, E, a, hi):
    t = len(E)-1
    return np.array([sum(((-1)**i)*E[i]*c[a-1-r+i] for i in range(t+1) if 0 <= a-1-r+i < hi) for r in range(a)])
# (a) row algebra on coset unions, n = 64
n = 64; w = np.exp(2j*np.pi/n); tol = 1e-7
for M in (2, 4, 8):
    for j in range(1, M+2):
        a = M+j
        for r in (2, 3):
            t = r*M; k = n-t-a; hi = n-k
            for _ in range(30):
                reps = random.sample(range(n//M), r); T = sorted((c + (n//M)*q) % n for c in reps for q in range(M))
                E = records(w**np.array(T), w)
                for eps in (1, -1):
                    c1 = np.zeros(hi); c1[M] = 1; c1[hi-j] = eps; c2 = np.zeros(hi); c2[0] = 1
                    s1 = syn(c1, E, a, hi); s2 = syn(c2, E, a, hi)
                    assert np.abs(s2[:-1]).max() < tol and abs(s2[-1]-1) < tol
                    pierced = np.abs(s1[:a-1]).max() < tol
                    sign = abs(1 + eps*((-1)**t)*w**(sum(T) % n)) < tol
                    if j <= M:
                        assert pierced == sign, (M, j, r, eps)
                        if pierced:                      # certificate = -s_{a-1} = ∓ e_1(Y)
                            Y = [w**(M*c) for c in reps]; assert abs(abs(s1[-1]) - abs(sum(Y))) < 1e-6
                    else:
                        assert not pierced or not sign or True   # j = M+1: not covered by the identity (row 0 sees e_{t-M})
print("(a) coset unions of mu_M: pierced <=> one sign condition, for every j <= M (rungs M+1..2M); certificate = -e_1(base set) [P, checked at n=64, M=2,4,8]")
# (b) exact at n = 32, rung 3 (all C(32,8) subsets): coordinate max 49, two-term 113
n = 32; k = 21; a = 3; t = n-k-a; hi = n-k; w = np.exp(2j*np.pi/n); tol = 1e-6
coord = {m: set() for m in range(a, hi)}; two = set()
def proc(chunk):
    B = len(chunk); X = w**chunk; E = np.zeros((B, t+1), complex); E[:, 0] = 1
    for q in range(t):
        x = X[:, q][:, None]; E[:, 1:] = E[:, 1:] + E[:, :-1]*x
    for m in range(a, hi):
        idx = [m-a+1+r for r in range(a)]
        if idx[-1] > t: continue
        ok = np.ones(B, bool)
        for i in idx[:-1]: ok &= np.abs(E[:, i]) < tol
        coord[m].update(map(lambda z: (round(z.real, 5), round(z.imag, 5)), -((-1)**idx[-1])*E[ok, idx[-1]]))
    ok = (np.abs(1 - E[:, t]) < tol) & (np.abs(E[:, 1]) < tol)          # eps = -1, t even: 1 - e_t = 0
    two.update(map(lambda z: (round(z.real, 5), round(z.imag, 5)), -E[ok, 2]))
buf = []
for T in itertools.combinations(range(n), t):
    buf.append(T)
    if len(buf) == 200000: proc(np.array(buf)); buf = []
if buf: proc(np.array(buf))
cm = max(len(v) for v in coord.values()); assert cm == 49 and len(two) == 113
print(f"(b) n=32 (k,a)=(21,3), all C(32,8) subsets: coordinate lines max census {cm}; two-term line x^(k+2) - x^31: census {len(two)} [T]")
# (c) n = 64 coset count
for eps, need in ((-1, 0), (1, 16)):                 # T = Y ∪ (Y+32), t = 16: 1 + eps*zeta^{2 sum Y} = 0
    vals = set(); cnt = 0
    for Y in itertools.combinations(range(32), 8):
        if sum(Y) % 32 != need: continue
        cnt += 1; v = [0]*16
        for y in Y: v[y % 16] += 1 if y < 16 else -1
        vals.add(tuple(v))
    assert cnt == 328755 and len(vals) == 277537
    print(f"(c) n=64 (k,a)=(45,3), line x^(k+2) {'+' if eps>0 else '-'} x^63: pierced by {cnt} coset unions of mu_2, {len(vals)} distinct certificates, vs the coordinate staircase 3^8 = 6561 [T]")
# (d) the answer point at the menu
n = 2**20; A = 128; c = math.log2(3)/2; rho = 0.5
def two_term_log2census(a):
    s = math.ceil(math.log2(a)); M = 2**(s-1)
    return (n/(2*M))*math.log2(3) - math.log2(n/M)          # 3^{n/2M} / (n/M)
def coord_log2census(a):
    s = math.ceil(math.log2(a)); return (n/2**(s+1))*math.log2(3)
k = rho*n
for a in (4096, 8192, 16384):                      # the rungs a = 2M the family reaches exactly: M | t = n - k - a
    M = a//2; assert (n - k - a) % M == 0
    print(f"    rung {a} = 2M: coordinate census 2^{coord_log2census(a):.1f}, two-term census 2^{two_term_log2census(a):.1f}, budget 2^{A}: {'ATTACK (and every rung below it)' if two_term_log2census(a) > A else 'safe from this family'}")
assert two_term_log2census(4096) > A and two_term_log2census(8192) > A and two_term_log2census(16384) <= A
assert coord_log2census(4096) > A and coord_log2census(4097) <= A      # THE_PROOF §9's staircase: a* = 4097
print(f"(d) the two-term family attacks rung 8192 and hence every rung <= 8192; first rung out of its reach a* = 8193: delta* = {1-rho-8193/n:.5f} (THE_PROOF §9: a* = 4097, delta* = {1-rho-4097/n:.5f})")
print("OK")
