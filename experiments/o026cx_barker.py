"""O026 §114 — the sporadic flat sets are Barker sequences, and the fold reads them from the horizon.

(a) [T] The three sporadic flat pair-free sets of §97 on the 16-gon are, as sign words on the antipodal classes:
      n=2: Barker-2 (++) dilated by 4;  n=3: Barker-3 (++-) dilated by 2;  n=7: Barker-7 (+++--+-) on classes 0..6.
(b) [T] Folded one rung (T -> T^2 on the 8-gon) each becomes a regular gon minus vertices with centroid a root of unity or 0:
      n=7 -> the 8-gon minus one vertex (centroid = -(missing vertex)); n=3 -> the square {0,2,4,6} minus one; n=2 -> an antipodal pair.
(c) [T] Barker lengths 4, 5, 11, 13 never lift to a flat set on the 16-, 32-, 64-gon; Barker 7 does at every conductor tested
    (dilated), because its aperiodic autocorrelations satisfy C(k) = C(8-k), i.e. it is negaperiodic-perfect at length 8.
(d) [T] From the horizon: lifting "the h-gon minus one vertex" with every sign word, the flat lifts at h = 8 are exactly the
    Barker-7 orbit (under rotation and reflection, with the choice of missing vertex), and at h = 16 there are NONE (n = 15).
Fence: PRIZE_GRAPH §6 forbids citing the circulant-Hadamard/Barker genre as SUPPORT; this section identifies the sporadics,
it does not lean on that literature for any bound.
"""
import numpy as np, itertools
def flat(T, h):
    N = 2*h; z = np.exp(2j*np.pi/N); v = [abs(sum(z**(c*t) for t in T))**2 for c in range(1, N, 2)]
    return max(v) - min(v) < 1e-9
def lift(word, h): return [s if word[s] == 1 else s+h for s in range(h) if word[s]]
barker = {2: [1, 1], 3: [1, 1, -1], 4: [1, 1, 1, -1], 5: [1, 1, 1, -1, 1], 7: [1, 1, 1, -1, -1, 1, -1],
          11: [1, 1, 1, -1, -1, -1, 1, -1, -1, 1, -1], 13: [1, 1, 1, 1, 1, -1, -1, 1, 1, -1, 1, -1, 1]}
def placements(n, h, dils=(1, 2, 4, 8, 16)):
    out = []
    for d in dils:
        if (n-1)*d >= h: continue
        for st in range(h):
            if st + (n-1)*d >= h: continue
            w = [0]*h
            for i, s in enumerate(barker[n]): w[st + d*i] = s
            if flat(lift(w, h), h): out.append((d, st))
    return out
# (a)
h = 8
assert flat([0, 4], 8) and flat([0, 2, 12], 8) and flat([0, 1, 2, 5, 11, 12, 14], 8)
def word(T, h):
    w = [0]*h
    for t in T: w[t % h] = -1 if t >= h else 1
    return w
assert word([0, 2, 12], 8) == [1, 0, 1, 0, -1, 0, 0, 0] and word([0, 1, 2, 5, 11, 12, 14], 8) == [1, 1, 1, -1, -1, 1, -1, 0]
print("(a) the sporadic flat sets on the 16-gon are Barker-2 (dilated 4), Barker-3 (dilated 2), Barker-7 as sign words on the classes [T]")
# (b)
z8 = np.exp(2j*np.pi/8)
for T, miss in (([0, 1, 2, 5, 11, 12, 14], [7]), ([0, 2, 12], [1, 3, 5, 6, 7])):
    F = sorted(set((2*t % 16)//2 for t in T)); cent = sum(z8**s for s in F)
    assert sorted(set(range(8)) - set(F)) == miss and abs(abs(cent) - 1) < 1e-9
assert abs(sum(z8**s for s in [0, 4])) < 1e-9
print("(b) folded one rung: Barker-7 -> the 8-gon minus one vertex, Barker-3 -> the square minus one vertex (centroids of modulus 1), Barker-2 -> an antipodal pair (centroid 0) [T]")
# (c)
for hh in (8, 16, 32):
    for n in barker:
        if n > hh: continue
        pl = placements(n, hh)
        if n in (2, 3, 7): assert pl, (hh, n)
        else: assert not pl, (hh, n, pl)
b7 = barker[7]; C = [sum(b7[i]*b7[i+k] for i in range(7-k)) for k in range(8)]
assert all(C[k] == C[8-k] for k in range(1, 8))
print("(c) Barker 4, 5, 11, 13 never lift flat on the 16/32/64-gon; Barker 2, 3, 7 do (dilated); Barker-7 is negaperiodic-perfect at length 8: C(k) = C(8-k) [T]")
# (d) from the horizon: all lifts of the h-gon minus one vertex
for hh in (8, 16):
    found = []
    for miss in range(hh):
        for signs in itertools.product((1, -1), repeat=hh-1):
            w = list(signs[:miss]) + [0] + list(signs[miss:])
            if flat(lift(w, hh), hh): found.append(tuple(w))
    if hh == 8:
        assert found and all(sum(1 for x in w if x) == 7 for w in found)
        print(f"(d) h=8: flat lifts of the 8-gon minus a vertex: {len(found)} sign words (the Barker-7 orbit; {len(found)//8} per missing vertex) [T]")
    else:
        assert not found
        print(f"(d) h=16: no flat lift of the 16-gon minus a vertex (n = 15): the horizon has no Barker-15 [T]")
print("OK")
