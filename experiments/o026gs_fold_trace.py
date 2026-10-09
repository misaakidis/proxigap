"""o026gs -- the certificate as the fold-trace of the Pell product (framework note, section 25).

With Q_1, Q_2 the Pell coordinates of o026gi (odd degree in the real coordinates eta_i = x_i + 1/x_i) and tau the quarter turn,
G = Q_2 tau(Q_1) + tau(Q_2) Q_1 + 2(N-1) Q_1 tau(Q_1).  Write Q_j = zeta q_j; tau restricted to Q(zeta_n) is the half turn sigma of the
fold Q(zeta_n)/Q(zeta_{n/2}).  Then, with z = q_2 sigma(q_1):   G = zeta_n^{1+n/4} ( Tr_sigma z + 2(N-1) N_sigma q_1 ),
and the anti-certificate A = Q_2 tau(Q_1) - tau(Q_2) Q_1 = zeta_n^{1+n/4} (z - sigma z) is the odd channel.

Claims (levels 32 and 64, N = 5, 7, random admissible chiral configurations; one named exception at level 128).
  (1) [P]/[T] Q_1, Q_2 have odd frequencies only; G has frequencies 2 mod 4 only (tau-odd); v(G) is a multiple of 4.
  (2) [T] v(tau Q_j - Q_j) = v(Q_j) + n/2 exactly, for j = 1, 2 (the quarter turn moves each Pell coordinate by exactly half a turn).
  (3) [P]/[T] the two translates tie, v(Q_2 tau Q_1) = v(tau Q_2 Q_1) = v(Q_1) + v(Q_2) =: w, and min(v(G'), v(A)) = w + n exactly,
      where G' = G - 2(N-1) Q_1 tau Q_1 is the trace channel; the constant term is deeper than w + n.
  (4) [T] which channel is deeper depends on the configuration: in the sample the certificate is the deeper channel in all five-point
      cases and in most seven-point cases, but the seven-point configurations (25, 77, 81, 97, 101, 105, 109) at level 64
      (v(G) = w + n = 172, v(A) = 176) and (9, 13, 53, 89, 197, 201, 221) at level 128 (v(G) = 236, v(A) = 248) have the
      anti-certificate deeper.  The typical picture (Pell product nearly fold-odd) is not universal.
Runtime: a few seconds (the certificate is computed from its pieces; levels 32, 64 and one configuration at 128).
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def pieces(C, ks):
    n = C.n
    X = [C.mono(k) for k in ks]
    Xi = [C.mono(-k) for k in ks]
    I = C.mono(n // 2)

    def esym(vs, m):
        e = [C.mono(0)] + [[0] * n for _ in range(m)]
        for v in vs:
            for r in range(m, 0, -1):
                e[r] = C.add(e[r], C.mul(v, e[r - 1]))
        return e

    def qs(vs):
        a, b = [0] * n, C.mono(0)
        for eta in vs:
            a, b = C.sub(b, C.mul(eta, a)), C.sub(C.scal(2, a), C.mul(eta, b))
        e = esym(vs, 3)
        return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))

    q1, q2 = qs([C.add(p, q) for p, q in zip(X, Xi)])
    p1, p2 = qs([C.mul(I, C.sub(p, q)) for p, q in zip(X, Xi)])
    x, y = C.mul(q2, p1), C.mul(p2, q1)
    rest = C.scal(2 * (len(ks) - 1), C.mul(q1, p1))
    G = C.add(C.add(x, y), rest)
    assert G == C.G(ks)
    return dict(q1=q1, q2=q2, t1=p1, t2=p2, x=x, y=y, G=G, Gp=C.add(x, y), A=C.sub(x, y), rest=rest)


def freqs(v):
    return {e % 4 for e in range(len(v)) if v[e]}


def check(C, ks):
    n = C.n
    P = pieces(C, ks)
    val = C.val
    assert freqs(P["q1"]) <= {1, 3} and freqs(P["q2"]) <= {1, 3}, ks
    assert freqs(P["G"]) == {2}, (ks, freqs(P["G"]))
    assert val(P["G"]) % 4 == 0
    for j in ("1", "2"):
        assert val(C.sub(P["t" + j], P["q" + j])) == val(P["q" + j]) + n // 2, (ks, j)
    w = val(P["q1"]) + val(P["q2"])
    assert val(P["x"]) == w == val(P["y"]), ks
    assert min(val(P["Gp"]), val(P["A"])) == w + n, (ks, val(P["Gp"]), val(P["A"]), w)
    assert val(P["rest"]) > w + n
    return val(P["G"]), val(P["A"]), w


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(29)
    deeper = 0
    total = 0
    for n in (32, 64):
        C = Cyc(n)
        ks_all = list(range(1, 2 * n, 4))
        for N in (5, 7):
            for _ in range(4):
                while True:
                    ks = sorted(rng.sample(ks_all, N))
                    if len({k % n for k in ks}) == N:
                        break
                vG, vA, w = check(C, ks)
                total += 1
                deeper += vG > vA
                if N == 5:
                    assert vG > vA == w + n, (n, ks, vG, vA, w)
    print(f"(1)-(3) hold on {total} configurations at levels 32 and 64; (4) certificate the deeper channel in {deeper} of them (all five-point ones)")
    vG, vA, w = check(Cyc(64), [25, 77, 81, 97, 101, 105, 109])
    assert (vG, vA, w) == (172, 176, 108), (vG, vA, w)
    vG2, vA2, w2 = check(Cyc(128), [9, 13, 53, 89, 197, 201, 221])
    assert (vG2, vA2, w2) == (236, 248, 108), (vG2, vA2, w2)
    print(f"(4) exceptions: level 64 v(G) = {vG} = w + n, v(anti) = {vA}; level 128 v(G) = {vG2} = w + n, v(anti) = {vA2}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
