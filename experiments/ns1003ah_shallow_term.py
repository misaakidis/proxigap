#!/usr/bin/env python3
"""
NS1003 section 64 -- the kernel laws of the section map are carried by the shallow term,
which is a sum of geometric progressions in F_2[Z/h].

Setting: A = Z[zeta]/2 = F_2[u]/(u^h - 1) = F_2[z]/(z^h), u = 1 + z, for the rigid fold
V = [0,h) \\ {0, h/2}, j = h/2 - 1, N = j - 1 = h/2 - 2.  By the ground-state twist (section 57(b)),
   e_{j-1}(V \\ v) = [X^N]  E_H(X) / ((1+X)(1+u^{h/2}X)(1+u^v X))   (mod 2),
and since every ebar_l(H), 0 < l < h, lies in z^{h/2}A while u^{h/2} = 1 + z^{h/2},
   e_{j-1}(V \\ v) = g_N(v) + D(v),
   g_N(v) = sum_{c<=N} (N-c+1) u^{vc} + z^{h/2} sum_{c<=N} C(N-c+1,2) u^{vc}      (the l = 0 term),
   D(v)   = sum_{l=1}^{N} ebar_l(H) * sum_{c<=N-l} (N-l-c+1) u^{vc}                 (the deep term).
This harness asserts: the decomposition (h = 32, 64, against direct exact records); that the shallow
term u^v g_N(v) alone has the full kernel structure of section 63 (kernel = multiples of 4, reflection,
one value on 2 mod 4, the pairing law) at h = 32..256; that for v = 2 mod 4 its value is exactly
z^{h-4}(1+z^2); the z-orders (h/2-2 for odd v, h-4 for v = 2 mod 4); and that the deep term vanishes
on every even v and has order h-2 on odd v (h = 32, 64).  Validation only; the proofs are in the note.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec

def make(h):
    def to_z(vec):
        out = [0]*h
        for i, c in enumerate(vec):
            if c % 2:
                for m in range(h):
                    if (m & i) == m: out[m] ^= 1
        return out
    def zmul(a, b):
        r = [0]*h
        for i, x in enumerate(a):
            if x:
                for k, y in enumerate(b):
                    if y and i+k < h: r[i+k] ^= 1
        return r
    def add(a, b): return [x ^ y for x, y in zip(a, b)]
    def upow(e):
        v = [0]*h; v[e % h] = 1; return to_z(v)
    return to_z, zmul, add, upow

def order(vec): return next((m for m, c in enumerate(vec) if c), None)

def check(h, deep):
    to_z, zmul, add, upow = make(h)
    N = h//2 - 2; V = [x for x in range(h) if x not in (0, h//2)]
    zh2 = [0]*h; zh2[h//2] = 1
    def g(v):
        out = [0]*h
        for c in range(N+1):
            if (N-c+1) % 2: out = add(out, upow(v*c))
            if ((N-c+1)*(N-c)//2) % 2: out = add(out, zmul(zh2, upow(v*c)))
        return out
    S = {v: zmul(upow(v), g(v)) for v in V}
    # laws of the shallow term
    assert [v for v in V if not any(S[v])] == [v for v in V if v % 4 == 0], "kernel must be the multiples of 4"
    assert all(S[v] == S[(-v) % h] for v in V), "reflection"
    vals2 = {tuple(S[v]) for v in V if v % 4 == 2}; assert len(vals2) == 1, "one value on 2 mod 4"
    target = [0]*h; target[h-4] = 1; target[h-2] = 1          # z^{h-4}(1+z^2)
    assert list(next(iter(vals2))) == target, "value on 2 mod 4 must be z^{h-4}(1+z^2)"
    assert len({tuple(add(S[a], S[(h//2-a) % h])) for a in V if a % 2}) == 1, "pairing law"
    assert all(order(S[v]) == h//2-2 for v in V if v % 2), "odd v: order h/2-2"
    line = f"h = {h:3d}: shallow term has kernel = multiples of 4, reflection, one value z^{{h-4}}(1+z^2) on 2 mod 4, pairing law; odd order {h//2-2}"
    if deep:
        EH = [to_z(c) for c in erec(list(range(h)), h)]
        def D(v):
            out = [0]*h
            for l in range(1, N+1):
                inner = [0]*h
                for c in range(N-l+1):
                    if (N-l-c+1) % 2: inner = add(inner, upow(v*c))
                out = add(out, zmul(EH[l], inner))
            return out
        Dv = {v: zmul(upow(v), D(v)) for v in V}
        for v in V:
            direct = zmul(upow(v), to_z(erec([x for x in V if x != v], h)[N]))
            assert add(S[v], Dv[v]) == direct, ("decomposition", v)
        assert all(not any(Dv[v]) for v in V if v % 2 == 0), "deep term must vanish on even v"
        assert all(order(Dv[v]) == h-2 for v in V if v % 2), "deep term: odd order h-2"
        line += f"; decomposition verified, deep term = 0 on even v, order {h-2} on odd v"
    print(line)

def main():
    for h, deep in ((32, True), (64, True), (128, False), (256, False)):
        check(h, deep)
    print("PASS")

if __name__ == "__main__":
    main()
