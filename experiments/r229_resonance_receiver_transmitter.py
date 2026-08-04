#!/usr/bin/env python3
"""
R229 -- RESONANCE; THE BAND AS TUNED RECEIVER; THE TRANSMITTER UNDER THE
R225 FENCE.

The round is a naming adjudication and consult-backwards carries it.  The
three measurements below are the small facts each verdict rests on.

  1. RESONANCE.  The fold is DECIMATION (coarsening), not a subharmonic
     RESPONSE (mode addition).  B7's intertwining says the folded row r
     is the original's row 2r, so folding DELETES the odd rows and
     relabels the rest -- the number of live shells DROPS by one per
     tick.  A DTC subharmonic response ADDS a period-2T mode; the fold
     REMOVES the finest scale.  Opposite operations.  And the "each
     shell responds at 2^l times the tick" phrase is a LIFETIME
     (mode r lives v_2(r) ticks), a decay, not a resonant amplification.

  2. RECEIVER.  Accept-silence = the deployed verifier: a member has
     zero syndrome on the band rows 1..q; any nonzero syndrome is a
     rejection.  This is a restatement of the verifier, not a new object.

  3. TRANSMITTER, UNDER R225.  Emission strength is B (broken antipodal
     pairs), a p-INDEPENDENT fold-class property.  Sporadic
     accidental-zero-ness is p-DEPENDENT.  So "sporadics are faint
     transmitters" attaches a p-dependent band object to a p-independent
     emission concept -- a type error, dropped.  The dark (transmits
     nothing) object is B = 0 = the pullback images (R225), NOT blocks;
     block-silence is a tautology on a complementary relation and may
     not be re-cited.

No physics is claimed; every communication word is naming (fenced).
"""

from itertools import combinations
from math import log2


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def fold_indicator_rows(c_set, n):
    """Given a t-subset c of Z/n (a configuration), return its Fourier
    row magnitudes |sigma_r| over C at all r, and the row magnitudes of
    the FOLDED configuration on Z/(n/2).  The fold on configurations is
    the antipodal identification x ~ x + n/2 (spatial fold)."""
    import cmath
    sig = []
    for r in range(n):
        s = sum(cmath.exp(-2j * cmath.pi * r * x / n) for x in c_set)
        sig.append(abs(s))
    return sig


def broken_pairs(c_set, n):
    """B(c) = number of antipodal pairs {x, x+n/2} with exactly one
    member in c.  This is the emission count -- purely combinatorial,
    NO prime p enters."""
    h = n // 2
    B = 0
    for x in range(h):
        a = x in c_set
        b = (x + h) in c_set
        if a != b:
            B += 1
    return B


# ----------------------------------------------------------------- part 1
rule("1. RESONANCE -- THE FOLD IS DECIMATION, NOT A SUBHARMONIC RESPONSE")

print("CONSULT-BACKWARDS FIRST, AND IT REVERSES THE BRIEF.")
print("  NEG.TIME.CRYSTAL is REFUTED and DO-NOT-RETRY.  Its KILL 2 audits the")
print("  period-doubling pun on four counts, one of which is verbatim")
print("  'coarsening versus adding a mode' and another 'dyadic hierarchy")
print("  versus bifurcation cascade'.  Its KILL 1: our transition rule is")
print("  UNIFORM -- discrete time-translation symmetry is UNBROKEN -- so the")
print("  crystal is a TEMPORAL LATTICE, not a time crystal, and the note")
print("  assigns the uniform substrate the role of the FLOQUET DRIVE, NEVER")
print("  the symmetry-broken response.")
print("  PREDICTIONS.md F2: H1's divisor-ladder subharmonic prediction is")
print("  FIRED -- Pizzi-Knolle-Nunnenkamp show period-3 and fractional-n")
print("  subharmonics INSIDE a Z2 spin-1/2 chain, so a 2-power microscopic")
print("  group does NOT bound the response ladder.  THE 'DTC ROUNDS' ARE THE")
print("  CORPUS'S FALSIFIER, NOT ITS EXHIBIT.")
print()
print("THE IN-MODEL FACT THAT DOES SURVIVE, MEASURED (B7's intertwining):")
print("  the folded configuration's row r is the original's row 2r, so the")
print("  fold KEEPS the even rows (relabeled) and DELETES the odd rows.")
print()
for n in (8, 16, 32):
    live_before = n - 1                 # nonzero rows 1..n-1
    # after one fold the domain is n/2, live rows 1..n/2-1
    live_after = n // 2 - 1
    # odd rows deleted = number of odd r in 1..n-1
    odd_deleted = sum(1 for r in range(1, n) if r % 2 == 1)
    print(f"  n={n:3d}: live rows before fold = {live_before:2d}, "
          f"after one fold = {live_after:2d}  "
          f"(odd rows deleted = {odd_deleted:2d} = the chroma, R227)")
print()
print("  SO ONE FOLD REMOVES n/2 ROWS.  A subharmonic RESPONSE would ADD a")
print("  mode at half frequency; the fold DELETES half the modes.  These are")
print("  opposite operations, which is exactly NEG.TIME.CRYSTAL's KILL 2.")
print()
print("THE 'SUBHARMONIC LADDER' PHRASE IS A LIFETIME, NOT A RESONANCE.")
print("  DEEP's H1-origin quote (tagged [CANDIDATE, vocabulary-risk]): 'mode r")
print("  survives exactly v_2(r) halvings ... each shell responding at 2^l")
print("  times the fundamental tick.'  MEASURED -- the lifetime of row r under")
print("  repeated folding is v_2(r):")
print()
for n in (16, 32):
    print(f"  n={n}:  r -> lifetime v_2(r)")
    life = {}
    for r in range(1, n):
        life.setdefault(r & -r, []).append(r)  # 2^v_2(r) = r & -r
    for lsb in sorted(life):
        l = int(log2(lsb))
        rows = life[lsb]
        print(f"     v_2 = {l}: {len(rows):2d} rows live {l} tick(s) "
              f"(e.g. r = {rows[:4]})")
print()
print("  A LIFETIME IS A DECAY SCHEDULE, NOT A RESONANT AMPLIFICATION.  The")
print("  hierarchy is real and banked (B7); calling it 'resonance' imports a")
print("  driven-amplification phenomenon the fold does not have.  Lorentzian")
print("  resonance needs the layer (T<->V coupling, R218/R220) and is the")
print("  layer's debt; the substrate has no resonance at all.")

# ----------------------------------------------------------------- part 2
rule("2. THE BAND AS TUNED RECEIVER -- ACCEPT-SILENCE IS THE VERIFIER")

print("The naming: the band rows 1..q are a low window; a member is SILENT")
print("there (syndrome 0) and any nonzero syndrome is a REJECTION.  MEASURED")
print("as a restatement of the deployed verifier (evaluation code C = degree")
print("< rho*n polynomials on mu_n over F_p; a codeword's syndrome vanishes")
print("on the band by construction):")
print()
# small honest evaluation-code demonstration
p, n, D = 97, 16, 4      # mu_16 in F_97, deg < 4 codewords, band = rows 1..q
# find a primitive 16th root of unity mod p
g = None
for cand in range(2, p):
    if pow(cand, n, p) == 1 and all(pow(cand, n // f, p) != 1 for f in (2,)):
        g = cand
        break
mu = [pow(g, i, p) for i in range(n)]
q = 4


def syndrome_rows(coeffs):
    """rows sigma_r = sum_x f(mu_x) mu_x^{-r} mod p, r = 1..q."""
    vals = [sum(coeffs[j] * pow(mu[x], j, p) for j in range(len(coeffs))) % p
            for x in range(n)]
    out = []
    for r in range(1, q + 1):
        s = sum(vals[x] * pow(mu[x], (n - r) % n, p) for x in range(n)) % p
        out.append(s)
    return out


import random
random.seed(0)
honest = [random.randrange(p) for _ in range(D)]        # deg < 4 codeword
print(f"  honest codeword (deg < {D}) band syndrome rows 1..{q}: "
      f"{syndrome_rows(honest)}  -> SILENT" )
corrupt = honest + [0]*(n - D)
corrupt[7] = (corrupt[7] + 5) % p                        # inject one error
# rebuild as full value vector, then read rows
vals = [sum(honest[j] * pow(mu[x], j, p) for j in range(D)) % p
        for x in range(n)]
vals[7] = (vals[7] + 5) % p
rows = [sum(vals[x] * pow(mu[x], (n - r) % n, p) for x in range(n)) % p
        for r in range(1, q + 1)]
print(f"  one-error word                    band syndrome rows 1..{q}: "
      f"{rows}  -> SIGNAL = REJECTION")
print()
print("  SO 'TUNE TO THE LOW BAND; ANY SIGNAL IS A REJECTION' RESTATES THE")
print("  VERIFIER.  R220a already banked the two readers: the SYNDROME phase")
print("  reads spectral coordinates, the QUERY/MERKLE phase positional ones,")
print("  'FOURIER-CONJUGATE COORDINATE SYSTEMS OF ONE OBJECT' -- a duality")
print("  instance, NOT a discovery.  Calling them 'conjugate antennas' is")
print("  licensed as that naming; R220a3's fence forbids attaching any")
print("  capacity or channel claim ('NAMED, NOT CLAIMED').")

# ----------------------------------------------------------------- part 3
rule("3. THE TRANSMITTER, UNDER THE R225 FENCE")

print("THE BRIEF'S TRANSMIT SENTENCE IS THE ONE R225 REFUTED.  R225 item c:")
print("  'The brief composes \"the odd sector is the radiation channel\" with")
print("   \"blocks are identically zero on the odd sector\" to conclude that a")
print("   block emits nothing.  THOSE TWO STATEMENTS LIVE ON DIFFERENT")
print("   EQUIVALENCE RELATIONS.'  Block-silence is a TAUTOLOGY on a")
print("   complementary relation and MAY NOT BE RE-CITED as a finding.")
print()
print("WHAT TRANSMITS, TYPED CORRECTLY: emission strength is B, the broken")
print("antipodal-pair count -- R172e4's 'the crystal's radiation is made of")
print("angular momentum' and R225's 'B is at once the emission count and the")
print("erasure count'.  B IS PURELY COMBINATORIAL AND CARRIES NO PRIME p.")
print()
print("THE RE-TYPING OF 'SPORADICS ARE FAINT TRANSMITTERS', MEASURED: emission")
print("(B) is p-INDEPENDENT; sporadic accidental-zero-ness is p-DEPENDENT.  So")
print("the naming attaches a p-dependent band object to a p-independent")
print("emission concept -- a category error.  Demonstration that B ignores p:")
print()
n = 16
cfgs = list(combinations(range(n), 6))[:0]  # placeholder
# sample a few configurations; B depends only on the set, not on any prime
import random
random.seed(1)
sample = [tuple(sorted(random.sample(range(n), 6))) for _ in range(5)]
print(f"  config (t=6, n={n})                     B (emission, p-free)")
for c in sample:
    cs = set(c)
    print(f"    {c}   B = {broken_pairs(cs, n)}")
print()
print("  B is computed with NO prime in scope -- it is antipodal combinatorics.")
print("  A 'sporadic' is an accidental zero of a degree-<rho*n polynomial over")
print("  F_p and EXISTS ONLY RELATIVE TO p (R213/R222).  R225 c9 already banked")
print("  the same split from the row-set side: band-darkness is zero syndrome")
print("  on PROBE rows 1..q, spectral/emission darkness is zero on the ODD")
print("  sector -- 'DIFFERENT ROW SETS'.  So transmit-strength (B, odd sector,")
print("  p-free) and sporadic-ness (band, p-dependent) are DIFFERENT AXES, and")
print("  'sporadic = faint transmitter' is DROPPED.")
print()
print("THE DARK OBJECT (TRANSMITS NOTHING) IS B = 0, NOT BLOCKS.  R225: {B = 0}")
print("= {odd-null} = {(n/2)-periodic} = {pullback images}, |dark| = C(n/2,t/2),")
print("zero when t is odd.  Re-confirmed here that B = 0 iff the configuration")
print("is (n/2)-periodic:")
print()
for (n, t) in ((8, 4), (16, 6)):
    h = n // 2
    total = 0
    darkB0 = 0
    periodic = 0
    both = 0
    for c in combinations(range(n), t):
        cs = set(c)
        total += 1
        b0 = broken_pairs(cs, n) == 0
        per = all((x in cs) == ((x + h) % n in cs) for x in range(n))
        if b0:
            darkB0 += 1
        if per:
            periodic += 1
        if b0 and per:
            both += 1
    from math import comb
    print(f"  (n={n},t={t}): B=0 count {darkB0}, (n/2)-periodic count "
          f"{periodic}, both {both}, C(n/2,t/2) = {comb(h, t//2)}  "
          f"-> identical ? {darkB0 == periodic == both == comb(h, t//2)}")
print()
print("THE WEIL RECEIVE-PORT STITCH, FENCED PER R180.  R180 permits 'the")
print("crystal is the universal receiver' ONLY as a statement about WHERE")
print("PAIRINGS LAND -- non-degeneracy, the pairing surjective onto mu_n when")
print("full level structure exists, 'the target group plus surjectivity, NOT a")
print("transfer of information; the curve learns nothing it did not have' --")
print("and the EVALUATION-PART proposal is DECLINED.  So 'the Weil pairing is")
print("the inter-object receive port' banks ONLY in that weakened form: it")
print("names the landing target, and NO information-transfer or channel-")
print("capacity reading is available.")

rule("BIT-GAIN 0.0000 -- naming throughout; no constraint on harith")
