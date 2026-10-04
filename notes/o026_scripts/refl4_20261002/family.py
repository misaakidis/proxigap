# The minimal failing family (Galois lane): dressed point D(sigma) = sigma {1, zeta_16^{+-1}, zeta_16^{+-3}} plus two partners.
# Anchor at horizon 64 (128-gon): centre t^9, transversal {1,17,33,113}, partners (5,37): "centred" (fails, tie) vs
# "uncentred" {1,17,33,49} (generic). Compute w0, h2, h3, v_64(G''), and the two-rung mod-4 split of G''/i = F_[1]Q_1,[1] - F_[3]Q_1,[3]:
#   T1 = D13_[1] H6_[1] - D13_[3] H6_[3]            (first digit: top rungs)
#   T2 = 2 [ D12_[1] H6_[1] - D12_[3] H6_[3] ]       (carry: second rung of F)
#   T3 = 2 [ D13_[1] H4_[1] - D13_[3] H4_[3] ]       (carry: second rung of Q1)
#   T4 = 2 m [ H6_[1] H6_[1] - H6_[3] H6_[3] ]       (carry: the (n1-1) Q1 term, m = 3)
# and the valuation of each at zeta, plus the valuation of G'' - (T1+T2+T3+T4) (the mod-4 remainder).
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build, lp_mul, lp_add, lp_sub_it, val_level, mod_1pi, ord_at_1, esym
from final_case import cls, scal, imag, x_coeffs, v2

def mono(k): return {k: (1, 0)}
def y_of(k): return lp_add(mono(k), mono(-k))
def esym_lp(xs):
    e = [{0: (1, 0)}]
    for x in xs:
        new = [e[0]]
        for k in range(1, len(e)): new.append(lp_add(e[k], lp_mul(e[k - 1], x)))
        new.append(lp_mul(e[-1], x)); e = new
    return e
def H(e, k): return lp_add(lp_mul(e[1], e[k]), scal(e[k + 1], -1))                 # e1 e_k - e_{k+1}
def D1(e, j): return lp_add(lp_mul(e[3], e[2 * j]), scal(lp_mul(e[2], e[2 * j + 1]), -1))   # e3 e_2j - e2 e_2j+1
def digits(f, n, J=400):
    g = imag(f) if any(a for a, b in f.values()) is False else {e: a for e, (a, b) in f.items() if a}
    # f should be purely real or purely imaginary; pick the nonzero part
    re = {e: a for e, (a, b) in f.items() if a}; im = {e: b for e, (a, b) in f.items() if b}
    g = re if re else im
    if not g: return None, None, None
    c = x_coeffs(g, J)
    hs = []
    for r in (1, 2, 3):
        hs.append(next((j for j in range(J) if c[j] % (2 ** r)), None))
    return tuple(hs)

def analyse(ks, n):
    n1 = len(ks); m = (n1 - 1) // 2
    Q1, Q2, G = build(ks); Gpp = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    ys = [y_of(k) for k in ks]; e = esym_lp(ys)
    H6, H4, D13, D12 = H(e, 6), H(e, 4), D1(e, 3), D1(e, 2)
    def bil(A, B): return lp_add(lp_mul(cls(A, 1), cls(B, 1)), scal(lp_mul(cls(A, 3), cls(B, 3)), -1))
    T1 = bil(D13, H6); T2 = scal(bil(D12, H6), 2); T3 = scal(bil(D13, H4), 2); T4 = scal(bil(H6, H6), 2 * m)
    # G''/i = i^{-1} G'' : multiply G'' by -i : (a+bi)(-i) = b - ai
    Gi = {ex: (b, -a) for ex, (a, b) in Gpp.items()}
    S = lp_add(lp_add(T1, T2), lp_add(T3, T4)); R = lp_add(Gi, scal(S, -1))
    out = {"w0": ord_at_1(mod_1pi(Gpp)), "v": val_level(Gpp, n), "digits(G'')": digits(Gpp, n),
           "v(T1)": val_level(T1, n), "v(T2)": val_level(T2, n), "v(T3)": val_level(T3, n), "v(T4)": val_level(T4, n),
           "v(T1+T2+T3+T4)": val_level(S, n), "v(rest mod 4)": val_level(R, n),
           "v(Q1)": val_level(Q1, n), "v(F)": val_level(lp_add(Q2, scal(Q1, n1 - 1)), n), "v(Q2)": val_level(Q2, n)}
    return out

if __name__ == "__main__":
    n = 64
    for name, ks in [("centred   {1,17,33,113} + 9 + (5,37)", [1, 17, 33, 113, 9, 5, 37]),
                     ("uncentred {1,17,33,49}  + 9 + (5,37)", [1, 17, 33, 49, 9, 5, 37]),
                     ("galois-lane example (regime 2)", [-63, -59, -55, -47, -31, -27, 49]),
                     ("galois-lane example (regime 3)", [-63, -59, -55, -31, -27, -15, 17]),
                     ("control [61,53,13,-39,-31,5,-27]", [61, 53, 13, -39, -31, 5, -27])]:
        ks = [((k + n) % (2 * n)) - n for k in ks]       # balanced representatives
        r = analyse(ks, n)
        print(name, ks, flush=True)
        print("   ", {k: v for k, v in r.items()}, flush=True)
