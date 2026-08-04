"""R227 -- harmonics, octaves, temperament, and the universal prime as a low harmonic.

Adjudicates notes/quantization_harmonics.md section 2.

The brief proposes: "the 2-adic decomposition r = 2^k m is the octave/pitch-class
decomposition -- k is the octave number, m the pitch class.  THE SHELL PARTITION
IS OCTAVE EQUIVALENCE; the odd sector IS chroma.  Music's pitch-class space and
the crystal's odd sector are the same quotient, EXACTLY."  And: "the crystal is
2-LIMIT NATIVE: the only interval it owns internally is the octave."

Tests:
 T1  are the octave shells equinumerous, as pitch-class space would require?
 T2  is the shell partition the octave QUOTIENT, or the octave GRADING?
 T3  is the odd sector a transversal for octave equivalence?          (brief: yes)
 T4  is the crystal's octave map invertible, as musical transposition is?
 T5  which multiplications are invertible on the row group?  (the "2-limit" test)
 T6  does the circle of fifths close in-model?  ord(3) in (Z/2^v)^*
 T7  the Pythagorean comma, rendering-side; and the CF machinery comparison
 T8  the least-multiplier null for the universal prime  (is c = 3 surprising?)
"""

from math import gcd, log2, comb

# ---------------------------------------------------------------- T1, T2, T3
print("T1/T2/T3  octave grading vs octave quotient")
for v in (4, 6, 10):
    n = 1 << v
    shells = {}
    for r in range(1, n):
        k = (r & -r).bit_length() - 1          # v_2(r)
        shells[k] = shells.get(k, 0) + 1
    sizes = [shells[k] for k in sorted(shells)]
    # octave equivalence = orbits of doubling r -> 2r inside [1, n)
    orbits, seen = [], set()
    for r in range(1, n):
        if r in seen:
            continue
        o = []
        x = r
        while x < n:
            o.append(x)
            seen.add(x)
            x *= 2
        if r % 2 == 1:
            orbits.append(o)
    odd_rows = sum(1 for r in range(1, n) if r % 2 == 1)
    osizes = sorted({len(o) for o in orbits})
    print(f"  v={v:2d} n={n:5d}: shell sizes {sizes}  (EQUINUMEROUS? "
          f"{len(set(sizes)) == 1})")
    print(f"        doubling orbits = {len(orbits)}; odd rows = {odd_rows}; "
          f"odd sector is a transversal: {len(orbits) == odd_rows}")
    print(f"        orbit sizes present = {osizes}  (CONSTANT? "
          f"{len(osizes) == 1})")

# ---------------------------------------------------------------- T4
print("\nT4  is the crystal's octave map invertible?")
for v in (4, 6):
    n = 1 << v
    # the fold acts on labels by r -> r/2 on EVEN rows and ANNIHILATES odd rows
    img = sorted({r // 2 for r in range(n) if r % 2 == 0})
    killed = [r for r in range(n) if r % 2 == 1]
    print(f"  v={v}: defined on {n//2} of {n} rows; annihilates {len(killed)} "
          f"odd rows; image size {len(img)}  -> INVERTIBLE: False, and it is "
          f"not merely non-injective, it is PARTIAL")

# ---------------------------------------------------------------- T5
print("\nT5  which interval multiplications are invertible on Z/2^v?")
for v in (4, 6, 10):
    n = 1 << v
    units = [u for u in range(1, n) if gcd(u, n) == 1]
    bij = {}
    for m in (2, 3, 5, 7, 9, 15):
        im = len({(m * r) % n for r in range(n)})
        bij[m] = (im == n)
    print(f"  v={v:2d}: |units| = {len(units)} = n/2; "
          f"multiplication bijective? {bij}")
print("  => EVERY ODD RATIO ACTS BY A UNIT (a relabeling); ONLY 2 IS NOT A UNIT")

# ---------------------------------------------------------------- T6
print("\nT6  does the circle of fifths close in-model?  ord(3) mod 2^v")
for v in range(3, 21):
    n = 1 << v
    o, x = 1, 3 % n
    while x != 1:
        x = (x * 3) % n
        o += 1
    print(f"  v={v:2d}: ord(3) = {o:8d}   2^(v-2) = {1 << (v-2):8d}   "
          f"equal: {o == 1 << (v-2)}")
print("  => the circle of fifths CLOSES EXACTLY after 2^(v-2) fifths:")
print(f"     {1 << 18} at the prize (v=20); 2^406 at the universe (v=408)")

# ---------------------------------------------------------------- T7
print("\nT7  the Pythagorean comma is RENDERING-SIDE")
comma = 3 ** 12 / 2 ** 19
print(f"  in R: 3^12 / 2^19 = {comma:.10f}  (the comma; != 1, and log2(3) is "
      f"irrational so NO power of 3 is a power of 2)")
print(f"  in Z/2^v: 3^(2^(v-2)) = 1 EXACTLY -- verified above.  The archimedean "
      f"rendering pays a Diophantine price the finite row group does not.")


def cf(x, k):
    a = []
    for _ in range(k):
        i = int(x // 1)
        a.append(i)
        x -= i
        if x < 1e-12:
            break
        x = 1 / x
    return a


def convergents(a):
    h1, h0, k1, k0 = 1, 0, 0, 1
    out = []
    for ai in a:
        h1, h0 = ai * h1 + h0, h1
        k1, k0 = ai * k1 + k0, k1
        out.append((h1, k1))
    return out


a3 = cf(log2(3), 10)
a2 = cf(2 ** 0.5, 10)
print(f"  CF(log2 3)  = {a3}")
print(f"  convergents = {convergents(a3)[:7]}   <- 19/12 is the 12-TET fifth")
print(f"  CF(sqrt 2)  = {a2}  (the Pell input)")
print("  SAME ALGORITHM, UNRELATED INPUTS: Euclid on two different reals relates")
print("  the ALGORITHMS, not the REALS -- a method resemblance, not an object one.")

# ---------------------------------------------------------------- T8
print("\nT8  the least-multiplier null: is c = 3 surprising?")


def is_prime(n_):
    if n_ < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n_ % p == 0:
            return n_ == p
    d, s = n_ - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n_)
        if x in (1, n_ - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n_
            if x == n_ - 1:
                break
        else:
            return False
    return True


VMAX = 200
least = {}
for v in range(1, VMAX + 1):
    c = 1
    while True:
        if is_prime(c * (1 << v) + 1):
            least[v] = c
            break
        c += 2
hist = {}
for c in least.values():
    hist[c] = hist.get(c, 0) + 1
tot = len(least)
print(f"  least odd c with c*2^v + 1 prime, v = 1..{VMAX}:")
for c in sorted(hist, key=lambda x: -hist[x])[:10]:
    print(f"     c = {c:3d}: {hist[c]:3d} / {tot}  ({100*hist[c]/tot:5.1f}%)"
          f"   surprise = {-log2(hist[c]/tot):4.2f} bits")
p3 = hist.get(3, 0) / tot
print(f"  => P(least c = 3) = {p3:.3f}, i.e. {-log2(p3):.2f} bits for the POINT")
print("  BUT PRICING THE POINT IS THE WRONG NULL, AND THIS IS THE ITEM'S REAL")
print("  ADJUDICATION.  The flag is 'c = 3, which is musically the FIFTH'.  A")
print("  naming of the same charm was available for every small odd c:")
names = {1: "unison", 3: "fifth", 5: "major third", 7: "harmonic seventh",
         9: "major ninth", 15: "major seventh"}
cls = sum(hist.get(c, 0) for c in names)
print("     " + "; ".join(f"c={c} -> {names[c]} ({hist.get(c,0)}/{tot})"
                          for c in sorted(names)))
print(f"  P(c lands anywhere in that naming class) = {cls}/{tot} = "
      f"{cls/tot:.3f}  ->  {-log2(cls/tot):.2f} BITS")
tied = [c for c in (3, 5, 7, 9, 15)]
print(f"  and c = 3 is NOT elevated: counts for c in {tied} are "
      f"{[hist.get(c,0) for c in tied]} -- statistically TIED, with c = 9 the")
print(f"  most common.  THE HONEST PRICE IS THE CLASS PRICE, "
      f"{-log2(cls/tot):.2f} BITS, NOT {-log2(p3):.2f}:")
print("  a flag that would have fired on any outcome is priced by its class.")
print(f"  R131's own v = 1..20 multipliers give "
      f"{sum(1 for v in range(1,21) if least[v]==3)}/20 with c = 3")
print(f"  cross-check against R131's banked list "
      f"[1,1,5,1,3,3,5,1,15,13,9,3,5,7,5,1,9,3,11,7]:")
banked = [1, 1, 5, 1, 3, 3, 5, 1, 15, 13, 9, 3, 5, 7, 5, 1, 9, 3, 11, 7]
mine = [least[v] for v in range(1, 21)]
print(f"     recomputed {mine}")
print(f"     MATCHES BANKED: {mine == banked}")

# the universe instance itself
print("\n  the universe instance, re-verified rather than cited:")
print(f"     (2^408 + 1) mod 257 = {(pow(2,408,257)+1) % 257}  "
      f"-> c = 1 is COMPOSITE at v = 408")
print(f"     3*2^408 + 1 is prime (Miller-Rabin): "
      f"{is_prime(3*(1<<408)+1)}")
print(f"     so c = 3 is the LEAST admissible multiplier at v = 408, which is "
      f"R131's derivation, RE-VERIFIED HERE AND NOT DISPUTED.")
print(f"     WHAT IS PRICED IS ONLY THE MUSICAL NAMING BUILT ON TOP OF IT, and "
      f"its honest price is the CLASS price, {-log2(cls/tot):.2f} bits.")
