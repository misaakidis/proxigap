# THE PRIZE — ROUND 417 (the certificate, run: BLS12-381's scalar field pinned exactly, the Weight-Floor Corollary's unconditional reach computed against the literal modulus instead of the generic `ε*|𝔽|` estimate, and three direct meet-in-the-middle instance certificates at `n = 16, 32, 64` — all **CLEAN**, i.e. `TIV` false, `N_0(p) = 0`, no ternary short vector found): the modulus is confirmed prime, `254.857089413…` bits, `2`-adicity exactly `32` (so every `n ≤ 2^{32}` is an admissible smooth-domain order); the Weight-Floor Corollary (404-D) — `p > (n/4)^{n/4} ⟹ N_0(p) = 0` unconditionally — now closes **every `2`-power `n ≤ 128`** for this named field, with the crossover computed exactly (`n = 128`: threshold `160.0` bits `< 254.857` ✓; `n = 256`: threshold `384.0` bits, a **`129.14`-bit deficit**, sharper than the round-413 estimate which used `ε*|𝔽| ≈ 2^{127}` rather than the real `r`); this closes the ideal-half of the round-413 **DICHOTOMY THEOREM** unconditionally, for this field, at every `n ≤ 128` — modulo the Keystone (§10.1 of `LANDING_DIGITAL.md`), which this round does **not** touch; a side-lesson survives the round too — a first pass mistakenly ran the same primitive-root check at `n = 48` (not a `2`-power) and it reported a weight-`2` "violation" that contradicts the (proved) floor by nineteen orders of magnitude, which is not a counterexample but exactly **R1** (`LANDING_DIGITAL.md` §12) doing its job: the order-verification step used a `2`-power shortcut (`z^{n/2} ≠ 1 ⟹ \mathrm{ord}(z) = n`) that is simply false when `n` is not a `2`-power, so the "root" had order `16`, not `48`, and the "hit" was an artifact of the wrong ring.

**2026-08-20.** Continuation of `LANDING_DIGITAL.md` (round-audit synthesis, 416-A) and the "what's next" item repeated at 413 → 415-audit → HANDOFF: **run the certificate at BLS12-381's scalar field.** No new theorem here — this round instantiates existing ones (404-D's Weight Floor, 413-C's Dichotomy) against a literal, checked field, and adds three independent computational spot-checks. Script: `experiments/bls12_381_tiv_certificate_20260820.py`.

---

## 1. 417-A — the field, pinned exactly

`𝔽_r`, `r` = the BLS12-381 scalar field modulus:

```
r = 52435875175126190479447740508185965837690552500527637822603658699938581184513
  = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
```

Checked (not assumed): `sympy.isprime(r) = True`; `r.bit_length() = 255`, `log2(r) = 254.8570894130472`;
`v_2(r-1) = 32` exactly (odd cofactor `223` bits). So `r ≡ 1 \pmod{2^{32}}`: every `2`-power
`n ≤ 2^{32}` divides `r - 1`, hence is an admissible smooth-domain order for this field — matching
the `254.86`-bit / `2`-adicity-`32` figures already quoted in `SYNTHESIS_SESSION_AUDIT_20260820.md`
§5 and `notes/ethereum_stark_improvements.md`, now with the modulus itself verified rather than
carried by citation.

## 2. 417-B — the Weight-Floor crossover, exact

404-D: for a nonzero ternary `α ∈ 𝔭 ⊂ ℤ[ζ_n]` of Hamming weight `w`, `w ≥ p^{2/d}` (`d = φ(n) = n/2`);
corollary, `p > (n/4)^{n/4} ⟹ N_0(p) = 0` unconditionally. Evaluated against the *real* `r`
(previously this corollary was only illustrated at the generic prize scale `p ≈ 2^{254}` /
`ε^\ast|𝔽| ≈ 2^{127}`, not a named field):

| `n` | `x = n/4` | threshold `x\log_2 x` (bits) | vs `log_2 r = 254.857` | unconditional cleanness |
|---:|---:|---:|---|---|
| 8 | 2 | 2.0 | ✓ | yes |
| 16 | 4 | 8.0 | ✓ | yes |
| 32 | 8 | 24.0 | ✓ | yes |
| 64 | 16 | 64.0 | ✓ | yes |
| **128** | **32** | **160.0** | **✓ (94.9 bits to spare)** | **yes** |
| **256** | **64** | **384.0** | **✗ (129.14-bit deficit)** | **no — floor route saturates here** |
| 512 | 128 | 896.0 | ✗ | no |

**So for BLS12-381's scalar field, the Weight-Floor Corollary alone gives unconditional cleanness
at every `2`-power `n` up to and including `128`, and stops at `256`.** The `129.14`-bit deficit at
`n = 256` matches the "`128`-bit deficit" language of 404-F / the audit synthesis (§5: "the norm
route is saturated at a factor 2 — the `128`-bit deficit is structural"), now computed to four
significant figures against the literal modulus rather than the generic estimate. This is *not* a
new theorem — the saturation was already established and is not being reopened here (the audit
explicitly closed that avenue) — it is the same theorem read off at a specific number.

## 3. 417-C — three direct instance certificates, `n = 16, 32, 64`

Independent of §2 (no reliance on the Weight-Floor argument), a direct meet-in-the-middle search
for a nonzero `ε ∈ \{0,±1\}^{n/2}`, `\mathrm{wt}(ε) ≤ n/4`, with `\sum_i ε_i ζ^i ≡ 0 \pmod r` for a
genuine primitive `n`-th root `ζ` of unity mod `r` (found by `a^{(r-1)/n}` with an order check, then
verified `ζ^n ≡ 1` and `ζ^{n/2} ≡ -1 \pmod r`). Split the `n/2` cells into two halves of `n/4`; build
the left half's `\{sum \mapsto \text{min weight}\}` table (`3^{n/4}` ternary combinations, deduplicated on
sum); scan the right half's `3^{n/4}` combinations for a match. This is the same method 404-E used
against small illustrative primes (`97`, `113`, `193`); here it runs against the literal target
field for the first time.

| `n` | `d=n/2` | weight cap `n/4` | combos/half (`3^{n/4}`) | wall time | result |
|---:|---:|---:|---:|---:|---|
| 16 | 8 | 4 | 81 | <0.01s | **CLEAN** (`N_0(r)=0`) |
| 32 | 16 | 8 | 6,561 | <0.01s | **CLEAN** (`N_0(r)=0`) |
| 64 | 32 | 16 | 43,046,721 | 139s (87s build + 26s + 26s search), 10.7 GB peak | **CLEAN** (`N_0(r)=0`) |

`n = 128` (half `= 3^{32} ≈ 1.85\times10^{15}`) is out of MITM reach in this environment — already
covered unconditionally by §2, so nothing is lost. All three results agree with the (already-proved)
floor; they are confirmatory instance certificates, not new coverage.

## 4. 417-D — the near-miss at `n = 48`, and why it is not a counterexample

Before restricting to `2`-powers, the same script was run once at `n = 48` (an oversight — `48` is
not a `2`-power) and returned a weight-`2` "hit": `ζ^i ≡ ∓ζ^j \pmod r` for some `i, j`. Weight `2`
against the floor's demand `w ≥ p^{2/d} = r^{1/12} ≈ 2^{21.2}` at `d = 24` is a contradiction — of the
(proved) theorem, not of arithmetic — so this is a bug, and finding it is itself informative.
Diagnosis: `find_primitive_root`'s order check rejects only `z^{n/2} ≡ 1`; for `n` a `2`-power this
suffices (the only proper divisors of `n` that need excluding are powers of two below `n/2`, all
caught by one halving), but `48 = 16 \times 3` has divisors (`16`) not adjacent to `n/2 = 24` in the
`2`-adic sense, so a `z` of true order `16` slipped through (`\mathrm{ord}(z) \mid 48`, `z^{24} = z^8
\ne 1`, check passes, order is `16` not `48`) — the search then ran inside the wrong cyclotomic
ring entirely. This is `LANDING_DIGITAL.md` §12 **R1** ("non-2-power orders are not miniature
versions of this problem; they are different problems") catching a real implementation mistake
before it became a false claim, one round after the rule was written down.

## 5. 417-E — what this changes, and what it does not

* **Sharpens, does not extend.** 413-C's Dichotomy Theorem said "the field appears only as the
  owner of one NP witness that may or may not exist." For BLS12-381 that witness is now proved
  *absent* — unconditionally — for every `2`-power `n ≤ 128` (§2), independently spot-checked at
  three of those orders by direct search (§3). **This is the first time the ideal-half of the
  Dichotomy has been closed for a real, named, checked field rather than asserted generically.**
* **Does not reach the prize's own scale.** The prize-relevant range is `n` up to the crystal wall
  (`≈ 262`, `LANDING_DIGITAL.md` §11) — `256` sits just past it. The floor route provably cannot
  reach `256` here (§2; the deficit is structural, not a missing estimate) and direct search cannot
  either (§3; `3^{64}` is astronomically out of reach). Closing `n = 256` for this field — or any
  field — needs either the Keystone itself (§10.1: a domain-only argument that would settle
  cleanness-independent safety) or a genuinely new idea for the ideal side, not a bigger computer.
* **Does not touch the Keystone.** §10.1's two missing inequalities (K1, K2) are domain-only and
  prime-free; nothing here bears on them. **The prize is not proved.**

---

## Fences

§1 is a checked fact (`sympy.isprime`, direct arithmetic on the literal published modulus — cross-
check the hex/decimal forms independently before trusting this note for anything downstream). §2 is
arithmetic applied to an already-proved theorem (404-D); no new inequality is claimed. §3's results
are exact modular computations, not samples — a MITM search over the full ternary-weight-`≤n/4`
space is exhaustive, so "CLEAN" at `n=16,32,64` is a certificate, not a heuristic, *for those three
`n` and this one `r`*. §4 is a bug report, kept in because the corpus's own rule (R5: "write the step
out, or compute the small case") caught it, and burying a caught mistake would waste the one
concrete demonstration this round produced that the recently-written rules actually bind.
