# PRIZE ROUND 563 — the auxiliary set computed, the cascade closes at the model scale, and **`j = 3` IS CLOSED AT CONDUCTOR 32, ALL MASSES** — the first full-conductor closure of an odd cell

**2026-08-27. The two requested computations, run exactly.** Three results: the terminal
group-theoretic screen (four Moore-free primes), the complete model-scale ambiguity census (the
auxiliary world is 100% 3-supported — so the machine's mod-3 collapse annihilates it), and a
finite certificate that closes `e_3` at conductor 32 for **every** mass. Scripts: scratchpad
`r563_auxset.py`, `r563_part2.py`, `r563_part3.py`, `r563_auxcheck.py`.

---

## 1. The terminal screen (sheet conductor 128) `[P — exact group theory]`

Auxiliary primes `p ≤ 64`, `p ≠ 3`: the 3-covered (Moore-free) ones are exactly

> ### `\{11, 19, 43, 59\}` — the `±3^t` residues mod 128. Every other `p ≤ 64` is non-3-covered (joint orbit `⟨3,p⟩` of size 64) and faces the full Moore-rank argument. By B156(a) each auxiliary prime needs sheet mass `≥ p`, so **light sheets (mass ≤ 10) face only `\{5, 7\}` — and only modulo Moore-rank checks that §2 empirically confirms.**

## 2. The complete ambiguity census at conductor 16 `[exhaustive; 6560 encodings]`

All ternary encodings tested for σ₃-ambiguity (ratio integral both ways — exact):

> ### 1248 ambiguous = **1088 circular** (2-power norms — the Prouhet family, present at every weight) + **160 auxiliary — every single one with odd norm part exactly `3⁴`** (32 of weight 3, 128 of weight 6). **The only auxiliary prime realized is 3.** `p = 5, 7` — allowed by the mass bound and non-3-covered — never occur: the Moore-rank claim is empirically confirmed where it can be checked exhaustively.

Combined with R562's mod-3 collapse (residue sheets are 3-clean):

> ### **the cascade closes at the model scale — residue sheets are forced circular.** The auxiliary world = the tower's own prime, and the machine's own cofactor forbids it.

## 3. THEOREM — `e_3(U) ≠ 0` for every pair-free `U ⊂ μ_{32}`, every mass `[P + finite certificate]`

Assembling the banked kills with today's finite check:

| masses | kill |
|---|---|
| `m ≡ 3 (4)` | Lucas — `e_3` a unit `[P]` |
| `m ≡ 0 (4)` | R550's sieve `[P]` |
| `m` odd | R551's norm-difference parity `[P]` |
| `m = 6` | B148's syzygy certificate |
| `m = 10, 14` | **this round**: pure branch dies on capacity (`m > 8 = ` pair-free capacity of `μ_{16}`); small sheets dead (B153(v)); mixed branch: **both sheets σ₃-ambiguous** (R551 `[P]`) ⟹ both lie in §2's exhaustive census ⟹ **356,352 ambiguous sheet pairs tested against `E_3 = O_3 = 0`: zero solutions.** |

> ### The first complete closure of an odd cell at a full conductor: `j = 3` has no vanishing at `n = 32`, unconditionally. The certificate is small (a 1248-element census + a 356K pair sweep, 3 seconds) **because the machine did the work**: ambiguity + small-sheet kills reduced 8.2M configurations to 356K structured pairs.

## 4. What this template gives at the next conductors

The same finite procedure decides `j = 3` at `n = 64` (sheet census at conductor 32: ternary
length 16 — `3^{16} ≈ 43M` encodings, feasible with the ambiguity pre-filters) and the pattern
for the terminal conductor: the only obstructions to running it at 256 are the census size and
the four Moore-free primes of §1 — each of which requires very heavy sheets (mass ≥ 11, 19, 43,
59) and is a single per-prime min-weight question. **The conjecture the data now supports: the
auxiliary world is always `{3}`-supported, and hence always dead on the residue** — proving that
(the "3-only law") would close the cascade at every conductor at once.

## 5. Fences

§1 exact; §2 exhaustive at conductor 16 (the model for the terminal 128 — the 3-only law is
*measured* there, not yet proved in general); §3's theorem is unconditional as stated (every
ingredient `[P]` or exhaustive). The `n = 64` and terminal instances are procedure-ready, not
run. **The prize is not proved.**

## 6. Next

**(a)** The 3-only law: prove the auxiliary odd support is always `\{3\}` — the natural route is
the Moore argument for non-3-covered primes (rank certificates) plus a direct treatment of the
four `±3^t` primes (heavy-sheet min-weight); **(b)** run the `n = 64` instance of §3's template;
**(c)** the assembly write-up.
