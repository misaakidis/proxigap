"""o026sr -- the depth of a square root of zero is half the depth of the count: on the rigid fold V = [0,h) minus {0, h/2} at conductor 2h
(h = 2^k), middle layer j = h/2 - 1, the energy identity |e_j|^2 = 2 sum_(i<j) (-1)^i |e_i|^2 has the constant h/4 (the number of even layers
below the middle) plus half-turn corrections, so whenever the corrections are deeper than the count, v(e_j) = (h + (k-2)h)/2 = (k-1)h/2
EXACTLY.  The mod-8-periodic sections realise this at every conductor, and at conductor 256 it is three full turns: content THREE exists.
This refutes the ceiling conjecture "content <= 2 / the third turn is bounded / (K1++) as 8 does not divide e_j(T) for pair-free T" (framework
sections 235, 249, 250 and the places note sections 16-19, 24-25) at conductor 256; (K1) (non-vanishing) is untouched since the depth is
finite and the count h/4 is nonzero.  Exact arithmetic in Z[zeta_2h] (coefficient lists, zeta^h = -1, v(2) = h pi-units).

Claims.
  (1) [T] over all 256 mod-8-periodic sections at h = 16, 32, 64, 128 the maximal depth of the middle record is (k-1)h/2 = 24, 64, 160, 384,
          attained by 256, 256, 64, 32 sections (every periodic section at h = 16, 32); at h = 128 this is 3h: 32 pair-free sections of mu_256 have e_63 == 0 mod 8.
  (2) [P] mechanism: e_j^2 = +-2 Sigma, Sigma = h/4 + C with v(C) >= h/2; if v(C) > (k-2)h then v(e_j) = (k-1)h/2; the base has v(C) = 4h - 12
          so v(e_j(V)) = min((k-1)h/2, 5h/2 - 6) (24, 64, 154, 314), exactly as in o026sp; [T] for every maximal section v(C) > (k-2)h.
  (3) [T] 60 random sections at each h never exceed (k-1)h/2 (the ceiling unless a tie between the corrections and the count).
  (4) [X] retracted: "max v = 5h/2 at every conductor" (it is (k-1)h/2, which equals 5h/2 only at k = 6), "content never reaches three turns".
Runtime: about 2 min.
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def mulmono(a, e, h):
    e %= 2 * h
    sgn = 1
    if e >= h:
        e -= h
        sgn = -1
    r = [0] * h
    for i, p in enumerate(a):
        if p:
            q = i + e
            if q < h:
                r[q] += sgn * p
            else:
                r[q - h] -= sgn * p
    return r


def records(pts, h):
    E = [[0] * h]
    E[0][0] = 1
    for e, sg in pts:
        ee = e + (h if sg < 0 else 0)
        new = [row[:] for row in E] + [[0] * h]
        for q in range(len(E)):
            new[q + 1] = [p + r for p, r in zip(new[q + 1], mulmono(E[q], ee, h))]
        E = new
    return E


def conj(a, h):
    r = [0] * h
    for i, p in enumerate(a):
        if p:
            if i == 0:
                r[0] += p
            else:
                r[h - i] -= p
    return r


def run():
    t0 = time.time()
    rng = random.Random(2026)
    out = {}
    for h in (16, 32, 64, 128):
        k = h.bit_length() - 1
        C = Cyc(h)
        j = h // 2 - 1
        V = [v for v in range(h) if v not in (0, h // 2)]
        ceiling = (k - 1) * h // 2
        maxv, attain, base = 0, 0, None
        tie_ok = True
        for pat in range(256):
            s = [(pat >> (v % 8)) & 1 for v in V]
            E = records([(v, -1 if b else 1) for v, b in zip(V, s)], h)
            v = C.val(E[j])
            if pat == 0:
                base = v
            if v > maxv:
                maxv, attain = v, 1
            elif v == maxv:
                attain += 1
            if v == ceiling:
                # (2): corrections deeper than the count for the maximal sections
                corr = [0] * h
                for i in range(j):
                    en = C.mul(E[i], conj(E[i], h))
                    if i % 2 == 0:
                        en[0] -= 1
                        corr = [p + q for p, q in zip(corr, en)]
                    else:
                        corr = [p - q for p, q in zip(corr, en)]
                vc = C.val(corr)
                tie_ok = tie_ok and (vc is None or vc > (k - 2) * h)
        assert maxv == ceiling and base == min(ceiling, 5 * h // 2 - 6) and tie_ok, (h, maxv, ceiling, base, tie_ok)  # (1), (2)
        rmax = 0
        for _ in range(60):
            s = [rng.randrange(2) for _ in V]
            E = records([(v, -1 if b else 1) for v, b in zip(V, s)], h)
            rmax = max(rmax, C.val(E[j]))
        assert rmax <= ceiling, (h, rmax)  # (3)
        out[h] = (maxv, attain, base, rmax)
        print(f"h={h} (conductor {2*h}): max over mod-8-periodic sections {maxv} = (k-1)h/2 = {ceiling}, attained by {attain} sections; "
              f"base {base}; random max {rmax} [t {time.time()-t0:.0f}s]", flush=True)
    assert out[128][0] == 384 == 3 * 128 and [out[h][1] for h in (16, 32, 64, 128)] == [256, 256, 64, 32]  # content three at conductor 256
    print(f"counts attaining the ceiling: {[out[h][1] for h in (16, 32, 64, 128)]}; content three at conductor 256: {out[128][1]} pair-free sections with v = 3h")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
