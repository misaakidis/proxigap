"""R78 (task #132) -- the SMBH spin seed batch, adjudicated.

Pre-registered contacts: BH = a saturated fibre; SPIN = the fibre's angular (Galois-orbit)
content, with AngularMomentum.lean's rotation number as the exact object; chaotic accretion =
random Kawasaki moves (does the model PROVE retrograde-favoured spin-down?); the spin-dependent
mass limit (is capacity angular-blind?); spin-flip in mergers; the GeV excess.

Stdlib only.
"""
import itertools, cmath, math, random, statistics as st

def spec(c, n):
    return [abs(sum(c[i] * cmath.exp(2j * cmath.pi * i * r / n) for i in range(n))) ** 2
            for r in range(n)]

print("=" * 78)
print("1.  [EXACT] the angular content of EVERY configuration is reflection-symmetric,")
print("    so the model's net rotation number is IDENTICALLY ZERO")
print("=" * 78)
print("  AngularMomentum.lean: the mode label r IS the rotation number (r/n), and rotations")
print("  act on functions by translation, so the generator's eigenvalue on chi_r is r.")
print("  For a REAL configuration (1_M, or any 1_A - 1_B), M-hat(-r) = conj(M-hat(r)), hence")
print("  the energy spectrum |M-hat(r)|^2 is EVEN in r.  Verified:")
rng = random.Random(78)
worst = 0.0
for n in (16, 32, 64):
    for _ in range(6):
        t = rng.randint(1, n // 3)
        M = rng.sample(range(n), t)
        c = [0] * n
        for a in M:
            c[a] = 1
        S = spec(c, n)
        worst = max(worst, max(abs(S[r] - S[(-r) % n]) for r in range(n)))
print("   max |E(r) - E(-r)| over 18 random configurations at n = 16, 32, 64 : %.3e" % worst)
print()
print("  CONSEQUENCE.  Angular momentum here is Z/n-VALUED, so an 'expectation' needs a choice")
print("  of fundamental domain; the only invariant statement is about the DISTRIBUTION of r,")
print("  and that distribution is invariant under r -> -r for every configuration.  Any")
print("  ORIENTED quantity (net rotation, chirality, a spin axis) is therefore identically 0.")
print("  ==> THE MODEL'S STATES DO NOT ROTATE.  This is the angular twin of R50.1's no-fermions")
print("  result: a statement about the STATE SPACE, and it disposes of three seeds at once.")

print()
print("=" * 78)
print("2.  chaotic accretion / retrograde spin-down: KILLED as posed, and refined")
print("=" * 78)
print("  The seed asks whether adding a random block REDUCES the net rotation number in")
print("  expectation.  By section 1 the net rotation number is 0 before and after: there is")
print("  nothing to reduce, and no retrograde/prograde distinction to favour.  KILLED.")
print("  WHAT IS WELL DEFINED is the reflection-even angular SPREAD, <L^2> with r taken in")
print("  the symmetric range.  Measured for random configurations vs block unions:")
for n in (32, 64):
    D = 8
    B = n // D
    rs = [((r + n // 2) % n) - n // 2 for r in range(n)]
    def L2(c):
        S = spec(c, n)
        tot = sum(S[1:])
        return sum(rs[r] ** 2 * S[r] for r in range(1, n)) / tot if tot else 0.0
    ran = []
    for _ in range(200):
        M = rng.sample(range(n), B)
        c = [0] * n
        for a in M:
            c[a] = 1
        ran.append(L2(c))
    blk = []
    for j in range(B):
        c = [0] * n
        for a in range(n):
            if a % B == j % B:
                c[a] = 1
        blk.append(L2(c))
    print("   n=%2d : <L^2> random support %.1f  |  block (coset) support %.1f  |  n^2/12 = %.1f"
          % (n, st.mean(ran), st.mean(blk), n * n / 12))
print("  ==> a block's angular spread is NOT smaller than a random support's -- accretion of")
print("  a block does not 'spin down' anything, because there is no spin.  The astrophysical")
print("  lever arm has no in-model analogue: there is no radius, so no lever.")

print()
print("=" * 78)
print("3.  [EXACT] the spin-dependent mass limit: CAPACITY IS ANGULAR-BLIND, and here is")
print("    the proof rather than the check")
print("=" * 78)
print("  The anchored fibre is the set of unions of t/D blocks (R71's repair), so the fibre")
print("  and its size C(B, t/D) depend ONLY on the block-occupancy COUNT.  The block-relabelling")
print("  group S_B acts on configurations and PRESERVES the syndrome-zero condition (each block")
print("  kills every band row on its own), so it acts on the fibre by permutation:")
n, D = 64, 8
B = n // D
print("   n=%d D=%d B=%d : a full coset kills every band row r < D, so any permutation of the" % (n, D, B))
print("   B blocks maps block-unions to block-unions and fixes the zero syndrome.  Hence")
print("   Lambda_max = C(B, t/D) is S_B-INVARIANT: it cannot depend on WHICH blocks, only on")
print("   HOW MANY.  Capacity is therefore SPIN-INDEPENDENT in-model, exactly as pre-registered.")
print()
print("  THE DISAGREEMENT WITH ASTROPHYSICS, and its honest resolution.  The ~5x10^10 M_sun")
print("  limit is spin-dependent because the ISCO radius (hence the radiative efficiency and")
print("  the self-gravity/accretion-disc balance) depends on the spin parameter a.  The model")
print("  has NO ISCO because it has no radial geometry at all -- R42.4's discreteness argument,")
print("  which already killed the Maslov index (R67) and the braiding (R72).  So this is not a")
print("  contradiction but a MISSING STRUCTURE: there is nothing for spin to modulate, and the")
print("  in-model capacity bound is the a = 0 case with no family around it.")
print("  REFINEMENT, not kill: the model's capacity statement is the SPIN-BLIND SKELETON of the")
print("  astrophysical one, and any future 'spin' must enter through structure the model does")
print("  not have (a metric), not through the fibre count.")

print()
print("=" * 78)
print("4.  spin-flip in mergers, and the GeV excess")
print("=" * 78)
print("  SPIN-FLIP: a fibre merge would have to reorient a dominant Galois component, but by")
print("  section 1 there is no orientation to flip (the angular distribution is r -> -r")
print("  symmetric for every configuration).  KILLED, same one line as sections 1 and 2.")
print("  GeV EXCESS: no channel.  The model has no photons (R50 killed the photon row twice),")
print("  no energies in GeV units, and no annihilation cross-section; the only 'excess' object")
print("  in the corpus is the census's excess-over-annealed, which is a COUNT of configurations")
print("  and shares nothing but the English word.  KILLED as VOCAB, fast, as instructed.")
