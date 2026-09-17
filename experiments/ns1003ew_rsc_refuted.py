"""NS1003 -- (RSC) IS FALSE, AND (DAP) SURVIVES IT.

Runtime approximately 20 s.  Stdlib only.  Two explicit witnesses refute (RSC); the weaker
statement the chain actually needs, (DAP), survives on both, and (K1) holds on both by brute force.

(RSC), as stated in GALERKIN_ENERGY_GATE_20260915 section 6 step 4: "That locus is, measured
exactly at n <= 64, precisely the REFLECTIVE sets" -- i.e. self-conjugacy of the central record
forces T' to be reflection-symmetric.  It was measured at |T'| <= 5 only.  It is FALSE at |T'| = 9.

  W1 = (1, 9, 18, 24, 29, 34, 36, 48, 57)   sigma = 256, m = 9  (ODD)   no reflection axis
  W2 = (2, 12, 14, 18, 40, 48, 58, 60, 62)  sigma = 314, m = 56         no reflection axis

Both are fold-injective in Z/64 and both have e_J(T') self-conjugate.  Found by adversarial local
search minimising the self-conjugacy defect over NON-reflective sets -- random sampling cannot find
them: at |T'| = 9, n = 64 a 150 000-set sample turned up only 15 self-conjugate sets, all
reflective.

WHY THE CHAIN SURVIVES.  THE_UNIQUE_DANGEROUS_POINT_20260917 separates two statements:

  (RSC)  self-conjugate => reflective                     -- classifies a LOCUS.   NOW FALSE.
  (DAP)  the unique dangerous point s* = m - sigma - h
         is inadmissible (s* in T' union (T'+h))          -- asks about ONE POINT.  SURVIVES.

(RSC) + the fixed-point lemma implies (DAP); (DAP) alone implies (K1) at the surviving layer.  So
the weaker hypothesis was the right one to carry, and the route is not lost.  On both witnesses:

  W1: s* = 41,  41 not in T', but 41 + 32 = 9  in T'   -> inadmissible
  W2: s* = 30,  30 not in T', but 30 + 32 = 62 in T'   -> inadmissible

R1  both witnesses are fold-injective and self-conjugate
R2  neither has a reflection axis                        -- (RSC) FALSE
R3  the duality y = zeta^sigma conj(x) still holds on them
R4  s* is inadmissible on both                           -- (DAP) survives
R5  brute force over EVERY admissible extension point: no vanishing -- (K1) holds on both

A METHOD NOTE.  The search first reported FOUR witnesses; two were artifacts of a bug in the search
itself (it recorded the current set when the defect hit zero without re-checking reflectivity, so a
reflective RESTART SEED with defect 0 was logged).  Independent verification caught them:
(1,4,7,14,58) has axis 8 and (8,28,36,44,52) has axis 16.  Candidate counterexamples from a search
must be re-verified by code that does not share the search's predicates.
"""
import itertools

h = 32; H = 64

def build(T, upto):
    poly = [[0]*h for _ in range(upto+2)]; poly[0][0] = 1; cur = 0
    for c in T:
        e = c % H
        for d in range(min(cur, upto), -1, -1):
            src = poly[d]
            if not any(src): continue
            dst = poly[d+1]
            for i in range(h):
                v = src[i]
                if v:
                    k = i + e
                    if k < h:   dst[k] += v
                    elif k < H: dst[k-h] -= v
                    else:       dst[k-H] += v
        cur += 1
    return poly

def conj(a):
    z = [0]*h
    for i, v in enumerate(a):
        if v:
            k = (-i) % H
            if k < h: z[k] += v
            else:     z[k-h] -= v
    return z

def rot(y, e):
    z = [0]*h
    for i, v in enumerate(y):
        if v:
            k = (i+e) % H
            if k < h: z[k] += v
            else:     z[k-h] -= v
    return z

def axes(T):
    S = set(T)
    return [a for a in range(H) if {(a-c) % H for c in S} == S]

W = {'W1': (1, 9, 18, 24, 29, 34, 36, 48, 57),
     'W2': (2, 12, 14, 18, 40, 48, 58, 60, 62)}
EXPECT = {'W1': dict(sigma=256, m=9,  s=41), 'W2': dict(sigma=314, m=56, s=30)}

for name, T in W.items():
    t = len(T); J = (t+1)//2; sig = sum(T); exp = EXPECT[name]
    assert len(set(T)) == t and all(((c+h) % H) not in T for c in T), (name, 'not fold-injective')
    P = build(T, J); x, y = P[J], P[J-1]
    ms = [e for e in range(H) if rot(conj(x), e) == x]
    assert len(ms) == 1, (name, 'self-conjugacy rotation not unique', ms)   # R1
    m = ms[0]
    assert sig == exp['sigma'] and m == exp['m'], (name, sig, m, exp)
    A = axes(T)
    assert A == [], (name, 'HAS a reflection axis -- not a counterexample', A)  # R2
    assert rot(conj(x), sig % H) == y, (name, 'duality fails')                  # R3
    s = (m - sig - h) % H
    assert s == exp['s'], (name, s, exp['s'])
    assert (s not in T) and (((s+h) % H) in T), (name, '(DAP) FAILED: s* admissible')  # R4
    bad = []
    for sp in range(H):
        if sp in T or ((sp+h) % H) in T: continue
        z = [x[i] + rot(y, sp)[i] for i in range(h)]
        if not any(z): bad.append(sp)
    assert bad == [], (name, '(K1) FAILS here', bad)                            # R5
    print('PASS R1-R5  %s = %s' % (name, T))
    print('            |T\'|=%d  sigma=%d  m=%d%s  axes=[] -> (RSC) FALSE'
          % (t, sig, m, '  (ODD)' if m % 2 else ''))
    print('            s* = m - sigma - h = %d ;  s*+h = %d is in T\'  -> (DAP) SURVIVES' % (s, (s+h) % H))
    print('            brute force over all admissible extension points: no vanishing -> (K1) holds')

# the two FALSE positives, recorded so the bug is not repeated
for T, ax in (((1, 4, 7, 14, 58), 8), ((8, 28, 36, 44, 52), 16)):
    assert ax in axes(T), (T, 'expected reflective', axes(T))
    print('PASS      false positive %s IS reflective (axis %d) -- search bug, not a counterexample'
          % (str(T), ax))

print()
print('ALL PASS.  (RSC) is REFUTED at |T\'| = 9, n = 64 -- it had been measured only to |T\'| <= 5.')
print('(DAP), the weaker statement the chain carries, survives on both witnesses, and (K1) holds')
print('on both.  The prize is not proved.')
