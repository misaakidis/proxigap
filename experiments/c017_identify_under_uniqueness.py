#!/usr/bin/env python3
"""C017 -- ASSUMING HARITH (vacuum uniqueness) PROVED: identify the prime.

The assumption changes the problem's logic, not just its mood.  Under vacuum
uniqueness the map v -> (physical constants) is INJECTIVE, so ONE determination
suffices -- and the two objections that dominated C004 and C013/C015 dissolve.
What is left is two theory questions C014 flagged as answerable without data.
Both are settled here.

  A. WHAT THE ASSUMPTION BUYS -- and which objections it kills.
  B. SETTLE R3: WHICH HORIZON.  A one-line argument, then the arithmetic.
  C. SETTLE R4: THE OFFSET.  Why an interior observer cannot have k = 0.
  D. THE IDENTIFICATION.
  E. THE PRICE OF THE ASSUMPTION, stated so it is not hidden.

Reproduce:  python3 experiments/c017_identify_under_uniqueness.py
"""
import hashlib
import math

LED = []
def head(t):
    print(); print("=" * 78); print(t); print("=" * 78)
def led(k, v): LED.append((k, v))

c    = 299792458.0
h    = 6.62607015e-34
hbar = h / (2 * math.pi)
G    = 6.67430e-11
H0, H0_u = 67.66, 0.42
OL, OL_u = 0.6889, 0.0056
Mpc  = 3.0856775814913673e22
lP2  = hbar * G / c ** 3
H0_SI = H0 * 1000.0 / Mpc


# =============================================================== A
def cell_A():
    head("A. WHAT THE ASSUMPTION BUYS")
    print("""  HARITH ASSUMED PROVED means the vacuum is unique: over a given p there is
  exactly one ground state, hence exactly one set of Layer-1 constants.  So the
  map

        v  -->  (the physical constants)

  is INJECTIVE.  That single word retires the two objections this track spent
  the most effort on:

   * C013/C015's 'ONE CHANNEL'.  One channel is a problem only if the map might
     be many-to-one, so that a single observable could not pin the input.  An
     injective map needs exactly one probe.  The objection was really an
     objection to the landscape, and the assumption removes the landscape.

   * C004's '17 PRIMES FIT S_dS EQUALLY WELL'.  Those seventeen fit the
     FRACTIONAL PART under the field-size model.  Under uniqueness at most one of
     them can be the actual vacuum, so 'seventeen fit' stops being seventeen
     answers and becomes seventeen candidates of which sixteen are excluded by a
     fact we have assumed.

  WHAT THE ASSUMPTION DOES NOT TOUCH, and this is the honest half: the
  DEGENERACY C014 found.  k = 0, 1, 2 give 407, 408, 409 at identical fit, and
  that is not a landscape question -- it is a question about the crystal's own
  bookkeeping.  Uniqueness of the vacuum says nothing about which horizon is the
  crystal's or how many folds an observer is behind.  So the assumption leaves
  exactly C014's R3 and R4, and both are answerable from theory.""")
    led("A", "uniqueness makes v -> constants INJECTIVE, so one channel suffices and "
             "C004's 17 candidates collapse; it does NOT touch C014's R3/R4 degeneracy, "
             "which is crystal bookkeeping, not landscape")


# =============================================================== B
def cell_B():
    head("B. SETTLE R3 -- which horizon is the crystal's")
    print("""  THE ARGUMENT, and it is one line:

      v is a 2-adic valuation of p - 1.  It is a FIXED PROPERTY OF THE FIELD.
      It cannot change with cosmic time.
      Therefore the observable identified with 2^(v-1) must be TIME-INDEPENDENT.

  That is decisive, because of the three candidate horizons exactly one is.
""")
    # asymptotic de Sitter: H_inf = H0 sqrt(Omega_L), CONSTANT
    H_inf = H0_SI * math.sqrt(OL)
    S_dS = math.pi * (c / H_inf) ** 2 / lP2
    # apparent horizon today: r = c/H(t), H(t) -> H_inf, so this GROWS
    S_app = math.pi * (c / H0_SI) ** 2 / lP2
    # particle horizon: proper radius today ~14.19 Gpc, GROWS without bound
    r_ph = 14.19e3 * Mpc
    S_ph = math.pi * r_ph ** 2 / lP2
    rows = [
        ("asymptotic de Sitter", S_dS, "CONSTANT -- Lambda is constant, so 3pi/(Lambda l_P^2) never changes"),
        ("apparent horizon c/H(t)", S_app, "GROWS -- H(t) falls toward H_inf, so this rises to S_dS"),
        ("particle horizon", S_ph, "GROWS without bound -- it is an integral over past time"),
    ]
    print(f"  {'horizon':26s} {'S':>12s} {'log2 S':>9s} {'v = log2 S + 1':>15s} {'time-dep?'}")
    for n, S, note in rows:
        print(f"  {n:26s} {S:12.4e} {math.log2(S):9.4f} {math.log2(S)+1:15.4f}"
              f"  {note.split(' --')[0]}")
    print()
    for n, S, note in rows:
        print(f"    {n}: {note}")
    print()
    print("  SO THE APPARENT AND PARTICLE HORIZONS ARE DISQUALIFIED NOT BY FIT BUT")
    print("  BY TYPE.  Both grow; a valuation does not.  Identifying either with")
    print("  2^(v-1) would make the field's 2-adic depth a function of cosmic time,")
    print("  which is incoherent.  Only the asymptotic de Sitter entropy is a")
    print("  constant of the spacetime, and it is also the VACUUM's horizon --")
    print("  matching the corpus's identification of the crystal with the vacuum")
    print("  (the zero-energy ground state), not with the matter-filled present.")
    print()
    print(f"  R3 IS SETTLED: the horizon is the asymptotic de Sitter one, and")
    print(f"  log2 S_dS = {math.log2(S_dS):.4f}.")
    led("B", f"R3 SETTLED by TYPE, not fit: v is a valuation and cannot be "
             f"time-dependent; only the asymptotic de Sitter entropy is constant "
             f"(apparent and particle horizons both grow), giving log2 S = "
             f"{math.log2(S_dS):.4f}")
    return S_dS


# =============================================================== C
def cell_C():
    head("C. SETTLE R4 -- the observer's offset")
    print("""  THE QUESTION: does an interior observer read 2^v (k = 0) or 2^(v-1) (k = 1)?

  k = 0 REQUIRES A MEASUREMENT THAT DOES NOT FOLD.  There is no such thing in
  this model, and the reason is structural rather than a preference:

    * the fold is the ONLY dynamics.  T*T = 2 P_even, and there is no unitary
      clock alongside it -- that is the corpus's dissolution of the measurement
      problem (I3: 'Collapse IS the dynamics; there is no second evolution to
      conflict with'), and R142's identification of the fold AS the decoherence
      channel.
    * an observer INSIDE the crystal must interact to observe.
    * every interaction is a fold.
    Therefore k >= 1.  There is no way to read the state without paying a fold.

  AND C006 CAPS IT AT EXACTLY 1.  S*S = P_even is idempotent, so a second
  fold-unfold cycle leaves the state where the first put it: the deficit
  saturates and never accumulates.  Hence k <= 1.

      k >= 1  and  k <= 1   =>   k = 1.

  R4 IS SETTLED, conditional on one banked reading -- 'measurement = the fold'
  (I3 / R142) -- which is theorem-backed for the measurement problem and is not
  an assumption introduced here.  Note the asymmetry that makes this safe: k = 0
  is not merely unmotivated, it is IMPOSSIBLE in a model with a single
  dissipative dynamics.  The burden sits on anyone claiming a fold-free
  measurement, and this model has no operator to build one from.""")
    led("C", "R4 SETTLED: an interior observer must interact, every interaction is a "
             "fold (the only dynamics), so k >= 1; C006's idempotency gives k <= 1; "
             "hence k = 1 exactly")


# =============================================================== D
def cell_D(S_dS):
    head("D. THE IDENTIFICATION")
    L = math.log2(S_dS)
    rel = math.hypot(2 * H0_u / H0, OL_u / OL)
    sig = rel / math.log(2)
    v = L + 1
    print(f"  horizon (B)  : asymptotic de Sitter, log2 S_dS = {L:.4f} +- {sig:.4f}")
    print(f"  offset  (C)  : k = 1, exactly")
    print(f"  depth        : v = {v:.4f} +- {sig:.4f}\n")
    print(f"  {'candidate':>12s} {'sigma':>9s}  verdict")
    for cand in (406, 407, 408, 409, 410):
        n = abs(cand - v) / sig
        print(f"  {cand:12d} {n:9.2f}  {'SELECTED' if n <= 2 else 'excluded'}")
    V = 408
    P = 3 * (1 << V) + 1
    e = (P - 1) // 2
    w = next(a for a in range(2, 60) if pow(a, e, P) == P - 1)
    s = str(P)
    print()
    print("  " + "=" * 74)
    print("      v = 408      p* = 3 * 2^408 + 1")
    print("  " + "=" * 74)
    for i in range(0, len(s), 62):
        print("      " + s[i:i + 62])
    print()
    print(f"      410 bits, {len(s)} digits, v_2(p*-1) = 408 exactly, odd part 3")
    print(f"      multiplier FORCED: 408 = 8*51, 51 odd, so 257 | 2^408+1 kills c=1")
    print(f"      Proth witness a = {w}, verified: {pow(w, e, P) == P - 1}")
    print(f"      sha256(decimal) {hashlib.sha256(s.encode()).hexdigest()}")
    print()
    print("  WHAT REMAINS.  With R3 and R4 settled and uniqueness assumed, the only")
    print(f"  residual is MEASUREMENT PRECISION: the fit is {abs(408-v)/sig:.2f} sigma and C014's")
    print("  schedule stands -- a 3.5x improvement puts it at 3 sigma if the central")
    print("  value holds still, and a 2-3x improvement is the realistic decade.")
    print("  That is now the ONLY way the identification can fail.")
    led("D", f"with R3 and R4 settled and uniqueness assumed: v = {v:.4f} +- {sig:.4f} "
             f"-> v = 408, p* = 3*2^408+1; the sole residual is measurement precision")


# =============================================================== E
def cell_E():
    head("E. THE PRICE OF THE ASSUMPTION -- stated so it is not hidden")
    print("""  Uniqueness is a very strong thing to assume, and the honest way to show how
  strong is to count what it obliges the interface contract to deliver.

  Under uniqueness every measured constant is a function of v alone.  So the
  total information in the constants must be compressible to the information in
  v:""")
    consts = [
        ("alpha^-1", 1.53e-10), ("m_p/m_e", 1.74e-11), ("m_H/m_u", 8.93e-11),
        ("m_p/m_n", 4.01e-10), ("m_u/m_e", 2.91e-11), ("sin^2 theta_W", 1.73e-4),
        ("G", 2.25e-5), ("Omega_L", 8.13e-3), ("Omega_b", 1.0e-2),
        ("eta_B", 6.2e-3), ("T_CMB", 2.2e-4), ("n_s", 4.3e-3),
        ("m_mu/m_e", 2.2e-8), ("m_tau/m_e", 6.8e-5), ("m_W/m_Z", 1.5e-4),
    ]
    tot = 0.0
    print(f"\n  {'constant':16s} {'rel unc':>10s} {'bits':>7s}")
    for n, u in consts:
        b = -math.log2(u)
        tot += b
        print(f"  {n:16s} {u:10.2e} {b:7.1f}")
    vbits = math.log2(512)
    print(f"  {'':16s} {'':>10s} {'-'*7}")
    print(f"  {'TOTAL':16s} {'':>10s} {tot:7.1f} bits from {len(consts)} constants")
    print(f"\n      information in v (one of ~512 admissible depths) : {vbits:.0f} bits")
    print(f"      information in the constants above               : {tot:.0f} bits")
    print(f"      COMPRESSION THE INTERFACE CONTRACT MUST ACHIEVE  : {tot/vbits:.0f} : 1")
    print(f"\n  And that is only fifteen constants.  The Standard Model has ~25 free")
    print("  parameters before cosmology is added, so the true demand is larger.")
    print()
    print("""  THIS IS NOT AN OBJECTION -- the assumption was granted, and a theory that
  achieved that compression would be the most successful in the history of
  physics.  It is a specification.  Any proposed interface contract has to carry the ~289
  measured bits above out of ~9 bits of v -- and more once the rest of the
  Standard Model is included -- and that ratio is the standard it must be held
  to.  Stating it up front is also the best defence against the
  failure mode this whole track has been guarding against: a contract that
  'explains' the constants by having enough freedom to fit them.""")
    led("E", f"under uniqueness the interface contract must compress ~{tot:.0f} measured "
             f"bits (15 constants) out of ~{vbits:.0f} bits of v -- a {tot/vbits:.0f}:1 "
             f"demand, and that is the standard any proposed contract must meet")


def main():
    print(__doc__)
    cell_A()
    S = cell_B()
    cell_C()
    cell_D(S)
    cell_E()
    head("LEDGER")
    for k, v in LED:
        print(f"  [{k}] {v}")


if __name__ == "__main__":
    main()
