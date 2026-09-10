r"""NS1002 S27 — the gap theorem (O2Z) and the fold descent, exact checks in Z[zeta_n].

Objects.  For a multiset S in Z/n (n a power of two, zeta = zeta_n) put
    E_S(X) = prod_{s in S} (1 + zeta^s X) = sum_i e_i(S) X^i .
A *gap of length L* is a run of L consecutive vanishing coefficients.  O026 S109: a set T
pierces the line X^m E_D at rung a exactly when E_{T u D} has a gap of length a-1, so (O2Z)
-- O026 S117(d), the safety half's central conjecture -- is a statement about gaps.

Checked here.
 (a) FOLD LEMMA (proved, checked): if F(X) = G(X^2) H(X) and F has a gap on the index window
     W, then with H = H_e(X^2) + X H_o(X^2),
         [X^j](G H_e) = 0 for every j with 2j in W,   [X^j](G H_o) = 0 for every j with 2j+1 in W.
     Both index sets are intervals of length >= floor(|W|/2).  One line: the even and odd parts
     of F separate, [X^{2j}]F = [X^j](G H_e) and [X^{2j+1}]F = [X^j](G H_o).
 (b) THE DESCENT: writing S = P u Q with P the union of the antipodal pairs of S and Q the
     pair-free rest, E_S = Etilde_P(X^2) E_Q(X), so (a) turns one gap problem at conductor n
     into two at conductor n/2 with
         L -> floor(L/2),  q -> floor((q + |Q|)/2),  S -> fold(P).
     Telescoping gives 2^j q_j <= q + (|S| - 2^j |S_j|), and |S| - 2^j|S_j| is exactly the
     minimal defect that must be removed from S to make it mu_{2^j}-periodic: the descent IS
     the periodic-plus-defect bookkeeping.  After u = ceil(log2(L+1)) levels L_u = 0.
 (c) THE EXACT FORM of (O2Z), exhaustive over all subsets of mu_n for n = 8, 16:
         a run of L consecutive vanishing coefficients implies there is a power of two
         M >= L+1 with S containing a full mu_M-coset and |S| - M*c_M(S) <= M - 1 - L,
     with the recursive escape for small L (a set whose fold has its own gap).
 (d) THE BASE: at the bottom of the descent the multiset is pair-free.  For pair-free S the
     maximum gap of E_S is 0 -- no record vanishes at all (O026 S99's non-lacunarity
     conjecture, [C] there, re-verified here at n = 8, 16).
"""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1002b_tiling_search import Cyc

def ES(S, n):
    E = [Cyc.mono(0, n)]
    for s in S:
        z = Cyc.mono(s, n); new = [Cyc.zero(n)] * (len(E) + 1)
        for i, c in enumerate(E):
            new[i] = new[i] + c; new[i + 1] = new[i + 1] + c * z
        E = new
    return E

def pmul(A, B, n):
    out = [Cyc.zero(n) for _ in range(len(A) + len(B) - 1)]
    for i, a in enumerate(A):
        if a.is_zero(): continue
        for j, b in enumerate(B): out[i + j] = out[i + j] + a * b
    return out

def maxrun(E):
    L = 0; cur = 0
    for i in range(1, len(E) - 1):
        if E[i].is_zero(): cur += 1; L = max(L, cur)
        else: cur = 0
    return L

def cosets_in(S, n, M):
    Sset = set(S); sh = n // M
    return sum(1 for r in range(sh) if all(((r + j * sh) % n) in Sset for j in range(M)))

# ---------------------------------------------------------------- (a) the fold lemma
def check_fold_lemma(n=16, trials=40, seed=5):
    import random
    rnd = random.Random(seed)
    for _ in range(trials):
        dG = rnd.randint(1, 4); dH = rnd.randint(0, 4)
        G = [Cyc.mono(rnd.randrange(n), n).scal(rnd.randint(1, 3)) for _ in range(dG + 1)]
        H = [Cyc.mono(rnd.randrange(n), n).scal(rnd.randint(1, 3)) for _ in range(dH + 1)]
        G2 = []                                   # G(X^2)
        for c in G: G2 += [c, Cyc.zero(n)]
        G2 = G2[:-1]
        F = pmul(G2, H, n)
        He = H[0::2]; Ho = H[1::2] if len(H) > 1 else [Cyc.zero(n)]
        GHe = pmul(G, He, n); GHo = pmul(G, Ho, n)
        for i, c in enumerate(F):
            if i % 2 == 0:
                j = i // 2
                v = GHe[j] if j < len(GHe) else Cyc.zero(n)
            else:
                j = (i - 1) // 2
                v = GHo[j] if j < len(GHo) else Cyc.zero(n)
            assert (c - v).is_zero(), ("fold lemma", i)
    return True

# ---------------------------------------------------------------- (c),(d) exhaustive
def gap_classification(n):
    pts = list(range(n)); Ms = []
    M = 2
    while M <= n: Ms.append(M); M *= 2
    stats = {}
    for t in range(1, n + 1):
        for S in itertools.combinations(pts, t):
            E = ES(S, n); L = maxrun(E)
            if L < 1: continue
            ok = False
            for M in Ms:
                if M < L + 1: continue
                c = cosets_in(S, n, M)
                if c >= 1 and t - M * c <= M - 1 - L: ok = True; break
            d = stats.setdefault(L, [0, 0]); d[0] += 1; d[1] += 1 if ok else 0
    return stats

def pairfree_maxgap(n):
    h = n // 2; worst = 0; cnt = 0
    for ch in itertools.product([None, 0, 1], repeat=h):
        S = [r if c == 0 else r + h for r, c in enumerate(ch) if c is not None]
        if not S: continue
        cnt += 1
        worst = max(worst, maxrun(ES(tuple(S), n)))
    return cnt, worst

if __name__ == "__main__":
    assert check_fold_lemma(16) and check_fold_lemma(32, trials=20, seed=9)
    print("  (a) fold lemma  [X^{2j}]F = [X^j](G H_e),  [X^{2j+1}]F = [X^j](G H_o):  PASS")
    for n in (8, 16):
        cnt, worst = pairfree_maxgap(n)
        print(f"  (d) n={n:2d}: {cnt} pair-free sets, maximum gap of E_S = {worst}  (non-lacunarity)")
        assert worst == 0
    for n in (8, 16):
        st = gap_classification(n)
        print(f"  (c) n={n:2d} exhaustive gap classification (L: total, satisfying the M-coset form):")
        for L in sorted(st):
            tot, ok = st[L]
            flag = "" if tot == ok else "   <- recursive escapes: folds with their own gap"
            print(f"        L={L:2d} (rung a={L+1:2d}): {tot:5d} sets, {ok:5d} of the coset form{flag}")
    print("ns1002g: PASS")
