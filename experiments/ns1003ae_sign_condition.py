#!/usr/bin/env python3
"""
NS1003 section 61(a) -- the sign condition of O026 section 115 costs the injective subfamily a factor 2, not 2^8.

A ternary signature v on an index set I (|I| = 82) with z zero coordinates in total is realised by
binom(z, b) coset sets Y with |Y| = 126, where b = (z-2)/2 of the zero coordinates are "both"; a
"both" pair contributes 2a_i + 128 (always even) to the exponent sum Sigma Y.  The sign condition
Sigma Y = s_0 mod 256 therefore holds for some realisation of v iff (1) the support's label sum has
the parity of s_0 (a factor 2 on the family) and (2) the required even residue is a b-subset sum of
{2a_i + 128 : v_i = 0} mod 256.  This harness asserts (2) in full -- all 128 even residues reached --
for random I of size 82 and every admissible z, and checks the resulting family size against the
budget 2^126.857.  Validation only; the argument is in the note.
"""
import random, math

def reachable(zero_labels, b):
    reach = {0: {0}}
    for a in zero_labels:
        val = (2*a + 128) % 256; new = {}
        for c, S in reach.items():
            new.setdefault(c, set()).update(S)
            if c + 1 <= b: new.setdefault(c + 1, set()).update((s + val) % 256 for s in S)
        reach = new
    return reach.get(b, set())

def main():
    rng = random.Random(20260908); w = 82; trials = 0
    for _ in range(20):
        I = sorted(rng.sample(range(128), w)); out = [i for i in range(128) if i not in I]
        for z_in in (0, 2, 4, 6):                        # zeros inside I; total zeros even (d = 2)
            zeros = out + sorted(rng.sample(I, z_in)); z = len(zeros); b = (z - 2)//2
            R = reachable(zeros, b)
            assert R == set(range(0, 256, 2)), f"coverage failed: I={I} z={z} b={b} reached {len(R)}"
            trials += 1
    fam = math.log2((3**w + 1)/4); fam81 = math.log2((3**81 - 1)/4)
    print(f"{trials} (I, z) cases at |I| = {w}: b-subset sums reach exactly the 128 even residues every time")
    print(f"admissible family on {w} coordinates: 2^{fam:.3f} (need 2^126.857); on 81: 2^{fam81:.3f} (fails)")
    assert fam >= 126.857 and fam81 < 126.857
    print("PASS")

if __name__ == "__main__":
    main()
