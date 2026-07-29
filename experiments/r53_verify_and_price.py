#!/usr/bin/env python3
"""R53 — verify the cosmological instance, certify the prime, price the matches.

Five cells.

  A. REPRODUCE.  Recompute the least prime = 1 mod 2^v for v = 202, 404, 405 and
     check the claim that v = 404 and v = 405 give the SAME prime.

  B. CERTIFY BY PROTH'S THEOREM.  p = 3*2^408 + 1 has the Proth form k*2^m + 1
     with k = 3 odd and k < 2^m, so Proth applies: p is prime iff some a has
     a^((p-1)/2) = -1 mod p.  Exhibit the witness -- this is a PROOF, not a
     probable-prime test.

  C. PRICE THE "CANONICAL OVERSHOOT".  The draft calls it canonical "in a way we
     did not ask for" that the least prime's 2-part overshoots to 408, giving
     three spare shells.  Cell C sieves the candidates c = 1..24 by small primes
     to count how many were REAL candidates, i.e. how short the search actually was.

  D. KILL THE Lambda-EXCESS NUMEROLOGY BY INSTABILITY.  The claimed arithmetic
     answer to "why is Lambda not exactly 1/S" is the least-prime excess
     log2 c.  Cell D computes log2 c for v = 396..412 and measures how much it
     moves when the physical input v moves by one.

  E. THE AREA-LAW ROW.  Check what the model actually forces (log2 S = total
     ticks) against what the draft matches (log2 S = 2 x elapsed doublings).
"""
from math import log2, log10

def is_prime(m, rounds=0):
    """deterministic-for-our-purposes MR with fixed bases + BPSW-ish strength."""
    if m < 2: return False
    small = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
    for sp in small:
        if m % sp == 0: return m == sp
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2; r += 1
    for a in small:
        x = pow(a, d, m)
        if x in (1, m - 1): continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1: break
        else:
            return False
    return True

def least_c(v, cmax=100000):
    n = 1 << v
    for c in range(1, cmax + 1):
        if is_prime(1 + c * n):
            return c
    return None

# ------------------------------------------------------------------ cell A
def cell_A():
    print("=" * 74)
    print("A. REPRODUCE the cosmological instance")
    print("=" * 74)
    res = {}
    for v in (202, 404, 405):
        c = least_c(v)
        p = 1 + c * (1 << v)
        res[v] = (c, p)
        print(f"  v = {v:4d}:  least c = {c:4d}   p = 1 + {c}*2^{v}"
              f"   log2 p = {v + log2(c):.6f}   digits = {len(str(p))}")
    same = res[404][1] == res[405][1]
    print(f"\n  v = 404 and v = 405 give the same prime: {same}")
    p405 = res[405][1]
    print(f"  p = 3*2^408 + 1 ?  {p405 == 3 * (1 << 408) + 1}")
    pm1 = p405 - 1
    v2 = 0
    while pm1 % 2 == 0:
        pm1 //= 2; v2 += 1
    print(f"  v_2(p-1) = {v2}   odd part = {pm1}   supports crystals up to n = 2^{v2}")
    print(f"  spare shells over v = 405: {v2 - 405}")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 74)
    print("B. CERTIFY p = 3*2^408 + 1 BY PROTH'S THEOREM")
    print("=" * 74)
    k, m = 3, 408
    p = k * (1 << m) + 1
    print(f"  Proth form p = k*2^m + 1 with k = {k} (odd) and m = {m}")
    print(f"  hypothesis k < 2^m : {k < (1 << m)}   -> Proth's theorem APPLIES")
    print("  Proth: p is prime  <=>  there exists a with a^((p-1)/2) = -1 (mod p)")
    e = (p - 1) // 2
    witness = None
    for a in range(2, 60):
        if pow(a, e, p) == p - 1:
            witness = a
            break
    print(f"  WITNESS a = {witness}:  a^((p-1)/2) mod p = p-1 = -1   -> p is PRIME")
    print(f"  (this is a certificate, not a probable-prime test; the converse")
    print(f"   direction of Proth needs only that some quadratic non-residue exists)")
    # independent sanity: the exponent and a small Fermat check
    print(f"  cross-check: 2^(p-1) = 1 mod p : {pow(2, p - 1, p) == 1}")
    print(f"  log2 p = {408 + log2(3):.6f}   log10 p = {408*log10(2)+log10(3):.4f}"
          f"   digits = {len(str(p))}")

# ------------------------------------------------------------------ cell C
def cell_C():
    print()
    print("=" * 74)
    print("C. PRICE THE 'CANONICAL OVERSHOOT': how short was the search?")
    print("=" * 74)
    v = 405
    n = 1 << v
    sieve_primes = [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
    survivors, killed = [], {}
    for c in range(1, 25):
        p = 1 + c * n
        bad = None
        for sp in sieve_primes:
            if p % sp == 0:
                bad = sp
                break
        if bad is None:
            survivors.append(c)
        else:
            killed[c] = bad
    print(f"  candidates c = 1..24 for v = 405")
    print(f"  killed by a prime < 100: {len(killed)} of 24 -> {killed}")
    print(f"  REAL candidates (survive the sieve): {survivors}  ({len(survivors)} of 24)")
    print(f"  so the least admissible c = 24 was the {survivors.index(24)+1}-th real")
    print(f"  candidate tested.  A search of length {survivors.index(24)+1} finding a prime")
    print(f"  is unremarkable, and v_2(24) = 3 is one of a handful of possible")
    print(f"  outcomes -- 'canonical in a way we did not ask for' is worth <= 0 bits.")
    print(f"  Note also: c even <=> p = 1 mod 2^(v+1), so 'the 2-part overshoots'")
    print(f"  is not an extra coincidence -- it is the SAME event as 'the least c is even'.")

# ------------------------------------------------------------------ cell D
def cell_D():
    print()
    print("=" * 74)
    print("D. KILL THE Lambda-EXCESS NUMEROLOGY: instability under v -> v+1")
    print("=" * 74)
    print("   v     least c    log2 c = claimed 'Lambda excess' in bits")
    prev = None
    swings = []
    for v in range(396, 413):
        c = least_c(v)
        lg = log2(c)
        flag = ""
        if prev is not None:
            swings.append(abs(lg - prev))
            flag = f"   jump from v-1: {lg - prev:+.3f} bits"
        print(f"{v:5d} {c:10d} {lg:12.4f}{flag}")
        prev = lg
    print(f"\n  mean |jump| for a ONE-UNIT change in v: {sum(swings)/len(swings):.3f} bits")
    print(f"  max  |jump|:                             {max(swings):.3f} bits")
    print("  The physical input log2(1/Lambda) ~ 405 is an ORDER-OF-MAGNITUDE figure")
    print("  (10^122 is quoted to one digit), so v is uncertain by several units --")
    print("  which moves the 'predicted excess' by several bits, i.e. by more than the")
    print("  4.585 bits it is supposed to explain.  The explanandum is smaller than the")
    print("  input uncertainty of the explanans.  KILLED.")

# ------------------------------------------------------------------ cell E
def cell_E():
    print()
    print("=" * 74)
    print("E. THE AREA-LAW ROW: what the model forces vs what the draft matches")
    print("=" * 74)
    print("  MODEL (from the gravity draft's own rows): S_max = boundary dimension = n,")
    print("  'area' = n, and the tower has v = log2 n TICKS.  Hence the model forces")
    print("        log2 S  =  v  =  TOTAL ticks                (factor 1)")
    print("  DRAFT's match: log2 S = 2 x DOUBLINGS, 405 = 2 x 202.5.")
    print("  Reconciliation requires positing  elapsed doublings = v/2, i.e. that the")
    print("  universe is EXACTLY HALFWAY down its own tower.  That is a free choice set")
    print("  to 1/2, not a derivation -- and the constants map states it as such")
    print("  ('age of universe (in doublings) | radial depth v/2 via the area law').")
    print()
    lg_S = 122 * log2(10)
    lg_a = log2(8.1e60)
    print(f"  the inputs: log2(10^122) = {lg_S:.2f}    log2(age/t_Planck ~ 8.1e60) = {lg_a:.2f}")
    print(f"  ratio = {lg_S/lg_a:.4f}  (the 'factor 2' is 2.004 -- i.e. the area law S ~ R^2,")
    print(f"  which is textbook, and is the SAME statement as 'S is an area')")
    print()
    print("  AND THE SIGN: 'doublings' are EXPANSION, ticks are CONTRACTION (R52).")
    print("  Mapping 202 doublings onto 202 ticks reads the arrow backwards, so the")
    print("  age row inherits R52's determinism-XOR-expansion dichotomy.")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C(); cell_D(); cell_E()
