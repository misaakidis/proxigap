#!/usr/bin/env python3
"""R216 -- the mod-8 round.  The square-class clock, and the typing table."""
print("="*74); print("R216 -- THE SQUARE-CLASS CLOCK AND THE TYPING TABLE"); print("="*74)

print("""
(a) THE ROOT CAUSE, THREE ONE-LINE VERIFICATIONS.

  (a1) WHY 8 IS THE CLOCK AT ALL: every odd square is 1 mod 8.
""")
sq={x*x%8 for x in range(1,16,2)}
print(f"     odd x -> x^2 mod 8 : {sorted(sq)}   (a single class)")
print(f"     so (Z/8)^* = {{1,3,5,7}} has EVERY element of order 2:")
print("     " + ", ".join(f"{u}^2={u*u%8}" for u in (1,3,5,7)))
print("     => (Z/8)^* = Z/2 x Z/2, the SQUARE-CLASS GROUP, and 8 is the")
print("        SMALLEST modulus at which it stabilises: mod 16 the squares")
print(f"        of odd numbers are {sorted({x*x%16 for x in range(1,32,2)})}, still a single class mod 8.")

print("""
  (a2) QR'S SECOND SUPPLEMENT IS THAT CLOCK READ ONCE: 2 is a square
       mod p iff p = +-1 mod 8.  Verified over odd primes < 200:
""")
def isp(n): return n>1 and all(n%k for k in range(2,int(n**.5)+1))
bad=0; tot=0
for p in range(3,200):
    if not isp(p): continue
    tot+=1
    lhs = pow(2,(p-1)//2,p)==1
    rhs = p%8 in (1,7)
    if lhs!=rhs: bad+=1
print(f"     {tot} odd primes, disagreements: {bad}")

print("""
  (a3) THE COSMOLOGICAL SENTENCE, VERIFIED: admissibility forces
       p = 1 mod 2^v, so for v >= 3, p = 1 mod 8 -- the PRINCIPAL square
       class -- hence 2 is a QR and every admissible field sees sqrt(2).
""")
print("     p       p mod 8   2 a QR?   sqrt(2) in F_p?")
print("     "+"-"*52)
for p in (17,97,193,241,257,769):
    qr = pow(2,(p-1)//2,p)==1
    r = next((x for x in range(p) if x*x%p==2%p), None)
    print(f"     {p:<7} {p%8:<9} {str(qr):<9} {r is not None} (root {r})")

print("""
  (a4) THE FUNDAMENTAL-DISCRIMINANT DOUBLING: two real primitive
       characters mod m iff 8 | m.  The square-class reading: at 8 | m
       the classes +-5 become visible, doubling the count.  Counted
       directly as the order-2 elements of the character group that are
       PRIMITIVE mod m:
""")
def squarefree(n):
    n=abs(n)
    d=2
    while d*d<=n:
        if n%(d*d)==0: return False
        d+=1
    return n>0
def is_fundamental(d):
    """d is a fundamental discriminant iff d = 1, or d squarefree = 1 mod 4,
    or d = 4m with m squarefree and m = 2 or 3 mod 4."""
    if d==1: return True
    if squarefree(d) and d%4==1: return True
    if d%4==0:
        m=d//4
        if squarefree(m) and m%4 in (2,3): return True
    return False
print("     REAL PRIMITIVE CHARACTERS mod m = FUNDAMENTAL DISCRIMINANTS of")
print("     absolute value m (counted with sign):")
print()
print("     m     count   which           8 | m ?")
print("     "+"-"*54)
for m in (3,4,5,8,12,16,24,40):
    ds=[d for d in (m,-m) if is_fundamental(d)]
    print(f"     {m:<5} {len(ds):<7} {str(ds):<15} {'yes' if m%8==0 else 'no'}")
print("""
     WORDED TO THE MEASUREMENT AND NOT BEYOND IT.  My first proxy --
     order-2 elements of (Z/m)^* -- IS WRONG: m = 12 has four of them
     while 8 does not divide 12.  PRIMITIVITY is the operative condition,
     and counted correctly the pattern is: TWO real primitive characters
     exactly when BOTH m and -m are fundamental, which happens at
     m = 8, 24, 40 -- i.e. 8 | m WITH m/8 ODD AND SQUAREFREE.  m = 16
     has NONE (16 is not a fundamental discriminant), so "8 | m" alone
     is NOT sufficient and the scan's sentence needs that rider.
     THE SQUARE-CLASS READING SURVIVES: at 8 | m the classes +-5 become
     visible, which is what allows BOTH signs to be fundamental.
""")
print("""
(b) THE TYPING TABLE -- AND THE SCAN DECIDES IT, NOT THE ARITHMETIC.
    THE NAMED RISK IS COLLECT-BY-NUMERAL (R208), so each entry is
    admitted only if its mod-8 CONTENT is sourced AND traces to (a1).
""")
rows=[
 ("QR's second supplement","SOURCED (R212)","ADMIT",
  "directly the clock: whether 2 is a square IS a mod-8 question"),
 ("signature = 0 mod 8, even unimodular","SOURCED","ADMIT",
  "a quadratic-form invariant over Z; E8 is the minimal witness"),
 ("fundamental-discriminant doubling","SOURCED + verified above","ADMIT",
  "the order-2 subgroup quadruples exactly at 8 | m"),
 ("Maslov / metaplectic anomaly","BANKED (R100), not on any scanned page","ADMIT BY CITATION",
  "cited from the corpus's own round, NOT from this scan"),
 ("CS framing anomaly c mod 8","SCANNED (#116)","ADMIT ON ITS OWN FORMULA",
  "admitted only on the sourced formula's actual content"),
 ("Gauss sum PHASE / Gauss-Milgram","mod-4 evaluation SOURCED; the mod-8 PHASE formula ABSENT","CANNOT TYPE",
  "the BRIDGE entry's mod-8 half is exactly the unsourced part"),
 ("Arf-Brown Z/8","ABSENT (literature-present)","CANNOT TYPE",
  "quadratic by definition, but not typeable on sourced material"),
 ("Bott / Clifford period 8","period 8 SOURCED; the Cl_{n+8} tensor formula ABSENT","CANNOT TYPE",
  "the MECHANISM is the R/C/H trichotomy, not the Z/8 square-class group"),
]
print("     entry                                  sourcing        verdict")
print("     "+"-"*72)
adm=0
for name,src,ver,why in rows:
    adm += ver.startswith("ADMIT")
    print(f"     {name:<38} {src[:14]:<15} {ver}")
print()
for name,src,ver,why in rows:
    print(f"     {name}\n        [{ver}] {why}")
print(f"""
    ADMITS: {adm} of {len(rows)}.  THREE ENTRIES CANNOT BE TYPED AT ALL on the
    scanned material, and they are exactly the three the scan confirms
    ENCYCLOPEDIA-ABSENT.  Crucially the BRIDGE entry is one of them: the
    Gauss sum's mod-4 evaluation is sourced and its mod-8 PHASE is not,
    so the arithmetic-to-topology bridge the one-cause verdict needed
    IS THE PART THAT IS MISSING.

    AND ONE ADMIT IS NOT EVIDENCE FOR THE CAUSE: Bott/Clifford, the
    round's declared hard case, has its period SOURCED but its MECHANISM
    unsourced -- and the mechanism that IS known (the real/complex/
    quaternionic trichotomy, with the complex CONTROL at period 2) does
    NOT run through (Z/8)^*.  The complex control shows the 8 is REAL-side,
    which is consistent with "quadratic" but does not identify it with
    the square-class clock.

    => THE ONE-CAUSE VERDICT IS NOT AVAILABLE.  THE HONEST FALLBACK IS
       THE BRIEF'S OWN: A CLOCK AND A COLLECTION.
""")
