"""o026sa -- binary digits at the prime: the 2-power subgroup of F_p is a numeral system only when a small integer generates it.  Among the
integers below 2000: Goldilocks has 8 of order 64 and nothing deeper (six octaves of 32); KoalaBear has 958 generating its whole 2^24
subgroup and BabyBear 137 generating its whole 2^27; BLS12-381 r, the prize's named field, has no integer below 2000 in its 2^32 subgroup at
all, consistent with O026 section 107(c) (no integer below 2^191 has order 256); the Fermat prime 65537 has 3 generating everything.  Even
where a small generator g exists, the numerals sum eps_a g^a stay below p only for a < log_g p, three digits for the 31-bit fields, so the
binary structure of the subgroup wraps after a few octaves (framework section 240).

Claims.
  (1) [T] the table above (orders are exact 2-powers, computed by repeated squaring).
  (2) [D] digits at p reach the first log_g p powers of a small generator and the structured configurations; they do not reach the generic
          bulk at a 256-bit prime, where no small element of the subgroup exists.
Runtime: about 1 s.
"""
import time

FIELDS = {
    "Goldilocks": 2 ** 64 - 2 ** 32 + 1,
    "KoalaBear": 2 ** 31 - 2 ** 24 + 1,
    "BabyBear": 2 ** 31 - 2 ** 27 + 1,
    "BLS12-381 r": 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001,
    "F4": 65537,
}


def table(bound=2000):
    out = {}
    for name, p in FIELDS.items():
        v = ((p - 1) & -(p - 1)).bit_length() - 1
        small = []
        for g in range(2, bound):
            if pow(g, 2 ** v, p) == 1:
                o, x = 1, g % p
                while x != 1:
                    x, o = x * x % p, 2 * o
                small.append((g, o))
        best = max(small, key=lambda t: t[1]) if small else None
        out[name] = (v, len(small), best)
    return out


if __name__ == "__main__":
    t0 = time.time()
    t = table()
    assert t["Goldilocks"] == (32, 3, (8, 64)) and t["KoalaBear"][0] == 24 and t["KoalaBear"][2][1] == 2 ** 24
    assert t["BabyBear"][2][1] == 2 ** 27 and t["BLS12-381 r"] == (32, 0, None) and t["F4"][2] == (3, 65536)
    print(f"(1) (v2(p-1), small elements of the 2-power subgroup below 2000, deepest): {t}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
