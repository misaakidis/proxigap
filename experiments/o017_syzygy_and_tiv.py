"""O017 — the syzygy module, and TIV as a finite group action.

SYZYGY.  Psi is ADDITIVE (Psi(f) = e2 f + e1 Frob(f) + sigma3(f), all three terms
additive), so Psi(e_u) + Psi(e_v) = Psi(x^u + x^v) and therefore

    ker A  =  ker Psi  intersect  F2^S        (kernel vectors supported on S)

which makes "two columns collide" the statement  x^u + x^v in ker Psi.

S035 IS THE PRIOR ART AND IT IS SUBSTANTIAL: dim ker A in [2,7], with the
all-ones vector and b^(0) -- THE PARITY SYZYGY, proved by the d=0 digit lemma --
always inside, verified on all 700 members.  Reproduced here 656/656.  S035 also
names the open item: "the excess kernel dimensions (up to 5) remain the open
syzygy census."

WHAT IS NEW

 (1) ker A = ker Psi intersect F2^S, from additivity (656/656).
 (2) THE UNIVERSAL WEIGHT-2 CIRCUIT.  Every phase member has a colliding pair
     Psi(e_u) = Psi(e_v): 592 members have exactly one, 64 have three.
 (3) THE SAME-PARITY LAW.  The difference (v-u) mod h is ALWAYS EVEN -- the
     colliding pair is always same-parity -- with 240 of them at exactly h/2.
 (4) PARTIAL PROGRESS ON S035'S OPEN CENSUS: the weight-2 circuit is a THIRD
     INDEPENDENT syzygy on 256/656 members (dependent on the other 400).  It is
     therefore part of the "excess", identified in closed form on 256 members --
     not a universal third generator.

TIV, MADE FINITE.  The sampler <3> has INDEX 2 in (Z/32)^x, and
(Z/32)^x = <3> x <-1>: the ANTIPODE is exactly the direction the sampler misses
(the corpus's comma, -1 not in <3>).  So in the O lane TIV is the action of -1 on
the orbit set:

 (5) 16 orbits under the full isometry group Z/h x| (Z/h)^x;
     20 orbits under the sampler group Z/h x| <3>;
     THE ANTIPODE FIXES 12 AND PAIRS 8 -- FOUR FREE-BIT DOUBLETS.
 (6) The (ONE OCTAVE) firing set CHANGES on 0 of the 20 sampler-orbits under the
     antipode: the certificate is completely blind to the free bit.  That is
     O011 7's blindness and SAFETY.md L11's "the sampler is structurally blind to
     exactly the TIV line", now as a group action on the census.

Run: python3 experiments/o017_syzygy_and_tiv.py            (~2 minutes)
"""
import os
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o012_the_minor import system                                       # noqa: E402
from o013_one_octave import zmul                                        # noqa: E402
from o014_closed_form import ek_ring                                    # noqa: E402
from o016_census32 import census32, fires                               # noqa: E402

H, G = 32, 16


# ------------------------------------------------------------------ ring tools
def cmul(a, b, n):
    r = 0
    for i in range(n):
        if (a >> i) & 1:
            r ^= (((b << i) | (b >> (n - i))) & ((1 << n) - 1)) if i else b
    return r


def dil(f, r, n):
    o = 0
    for i in range(n):
        if (f >> i) & 1:
            o ^= 1 << ((r * i) % n)
    return o


def Psi(f, e1, e2, n):
    return cmul(e2, f, n) ^ cmul(e1, dil(f, 2, n), n) ^ dil(f, 3, n)


def rank2(vs):
    piv = []
    for v in vs:
        for p in piv:
            v = min(v, v ^ p)
        if v:
            piv.append(v)
    return len(piv)


def kerdim(cols):
    return len(cols) - rank2(list(cols))


def act(S, a, b, n=H):
    return tuple(sorted(set((a * s + b) % n for s in S)))


def firing(S):
    t, cols = system(S, H)
    return frozenset(d for d in range(G)
                     if fires(zmul(t, d, H), [zmul(c, d, H) for c in cols], H))


def orbits(MEM, units):
    seen, out = set(), []
    for S in MEM:
        if S in seen:
            continue
        o = {act(S, a, b) for a in units for b in range(H)}
        seen |= o
        out.append(sorted(o))
    return out


if __name__ == "__main__":
    T0 = time.time()
    MEM = census32()
    assert len(MEM) == 656
    print(f"census {len(MEM)}  [{time.time()-T0:.0f}s]", flush=True)

    # -------------------------------------------------- (1)-(4) the syzygies
    kd, npairs, diffs, indep = Counter(), Counter(), Counter(), Counter()
    for S in MEM:
        su = sorted(S)
        m = len(su)
        t, cols = system(S, H)
        e1, e2 = ek_ring(S, 1, H), ek_ring(S, 2, H)
        ps = [Psi(1 << u, e1, e2, H) for u in su]
        assert ps == cols, S                                  # A's columns ARE Psi(e_u)
        # (1) additivity => ker A = ker Psi cap F2^S
        for i in range(0, m, 3):
            for j in range(i + 1, m, 5):
                assert ps[i] ^ ps[j] == Psi((1 << su[i]) ^ (1 << su[j]), e1, e2, H)
        # S035: the all-ones and the PARITY syzygy are both in ker A
        ones = (1 << m) - 1
        b0 = sum(1 << i for i, u in enumerate(su) if u % 2)
        for b in (ones, b0):
            acc = 0
            for i in range(m):
                if (b >> i) & 1:
                    acc ^= cols[i]
            assert acc == 0, (S, b)
        kd[(m, kerdim(cols))] += 1
        # (2)-(3) the weight-2 circuit
        w2 = [(i, j) for i in range(m) for j in range(i + 1, m) if cols[i] == cols[j]]
        assert w2, S                                          # ALWAYS exists
        npairs[len(w2)] += 1
        for i, j in w2:
            d = (su[j] - su[i]) % H
            assert d % 2 == 0, (S, su[i], su[j])              # SAME PARITY, always
            diffs[d] += 1
        # (4) is it a third independent syzygy?
        base = rank2([ones, b0])
        vecs = [(1 << i) ^ (1 << j) for i, j in w2]
        indep[rank2([ones, b0] + vecs) > base] += 1

    assert set(k[1] for k in kd) <= set(range(2, 8))           # S035's window
    print(f"  S035 reproduced: 1-vector and b^(0) in ker A on all {len(MEM)};"
          f" dim ker A in [{min(k[1] for k in kd)},{max(k[1] for k in kd)}]  [S035: [2,7]]")
    print(f"  (2) colliding pairs per member -> {dict(sorted(npairs.items()))}")
    print(f"  (3) differences (v-u) mod {H} -> {dict(sorted(diffs.items()))}")
    assert all(d % 2 == 0 for d in diffs)
    print(f"      ALL EVEN (same-parity law); {diffs[H//2]} of them at h/2 = {H//2}")
    print(f"  (4) weight-2 circuit independent of {{1, b^(0)}} on {indep[True]}/{len(MEM)}")
    assert indep[True] == 256

    # -------------------------------------------------------- (5)-(6) TIV
    samp, x = set(), 1
    for _ in range(H):
        samp.add(x)
        x = (3 * x) % H
    assert (H - 1) not in samp                                 # the comma: -1 not in <3>
    full = orbits(MEM, range(1, H, 2))
    so = orbits(MEM, samp)
    print(f"\n  (5) orbits: full isometry group {len(full)} | sampler group <3> {len(so)}"
          f"   (|<3>| = {len(samp)}, index {(H//2)//len(samp)})")
    where = {}
    for i, o in enumerate(so):
        for S in o:
            where[S] = i
    fixed = sum(1 for i, o in enumerate(so) if where[act(o[0], H - 1, 0)] == i)
    print(f"      the antipode -1 FIXES {fixed} sampler-orbits and PAIRS {len(so)-fixed}"
          f"  ->  {(len(so)-fixed)//2} FREE-BIT DOUBLETS")
    assert (fixed, len(so)) == (12, 20)
    assert fixed + (len(so) - fixed) // 2 == len(full)          # the pairing recovers 16

    changed = sum(1 for o in so if firing(o[0]) != firing(act(o[0], H - 1, 0)))
    print(f"  (6) (ONE OCTAVE) firing set changes under the antipode on"
          f" {changed}/{len(so)} sampler-orbits")
    assert changed == 0
    print("      >>> the certificate is COMPLETELY BLIND to the free bit.")
    print(f"\nall assertions passed  [{time.time()-T0:.0f}s]")
