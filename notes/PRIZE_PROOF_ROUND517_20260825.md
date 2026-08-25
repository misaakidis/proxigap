# PRIZE ROUND 517 — the gate is Lucas: alive readouts come in runs of length `2^{v₂(m)}`, a rung-`a` window forces `⌈log₂a⌉` clean folds, and **the staircase is Pascal's triangle mod 2**

**2026-08-25. Analytical; one 2-second arithmetic verification (seven laws, all exact).** This
round discharges B117(v) — the one `[mechanical]` clause of the step theorem — by mechanism, not
bookkeeping. The Kummer bookkeeping on the gap's consecutive binomials turns out to be **three
lines of trailing-ones arithmetic**, and it *derives* the staircase modulus `2^{⌈log₂a⌉}` that
B118 obtained from the Bellman evaluation. The two mechanisms (Lucas runs per level, carry-free
renormalization) are the same statement in two charts. Every measured anchor of the last twenty
rounds falls out as a corollary.

---

## 0. The mechanism in one sentence

> Seen 2-adically, every point of a smooth domain is `1 + (small)` — so the leading arithmetic of
> **all** its symmetric functions is Pascal's triangle mod 2; a gap is a run of consecutive alive
> readouts; alive readouts come in runs of length **exactly** `2^{v₂(mass)}`; hence a rung-`a`
> witness must have `2^{⌈log₂a⌉} ∣ mass` — **it must fold cleanly `⌈log₂a⌉` times** — and the
> census at rung `a` is the free census of the `⌈log₂a⌉`-times-folded domain: the staircase.

## 1. The row law `[P — three lines]`

The alive bit of readout `d` at mass `m` is `β_cell = \binom{m−1}{d} \bmod 2` (proved, R491; it is
the row of the unitriangular binomial transform `X = 1+u`, R498). By Lucas, `β = 1 ⟺ d ⊆ m−1`
(bitwise submask).

**(i) Trailing ones = the mass's 2-adic valuation.** `m−1` ends in exactly `z` ones
`⟺ m−1 ≡ 2^z−1 \pmod{2^{z+1}} ⟺ m ≡ 2^z \pmod{2^{z+1}} ⟺ v₂(m) = z`. *(Checked m ≤ 4097.)*

**(ii) Runs.** A submask `d ⊆ m−1` has its low `z` bits free (those bits of `m−1` are 1) and bit
`z` forced to 0; incrementing `d` stays a submask exactly while no carry crosses bit `z`. So

> ### the alive readouts form arithmetic runs of length **exactly** `2^{v₂(m)}`. *(Checked all m < 600: every maximal run, no exceptions.)*

## 2. The window law `[P — one line from §1]`

The witness window is the top-`a` coefficients of `V_T` (A9): conditions `e_1 = ⋯ = e_{a−1} = 0`
plus the certificate `e_a` — readouts `[X^{m−j}]`, `j = 1..a`, with alive bits
`\binom{m−1}{m−j} = \binom{m−1}{j−1}`. All `a` alive ⟺ every bit position `< ⌈log₂a⌉` is set in
`m−1` (the union of bits of `{0,…,a−1}`) ⟺

> ### `v₂(m) ≥ ⌈\log_2 a⌉` — **a rung-`a` window is leading-alive iff the mass is divisible by the bracket modulus `2^{⌈\log_2a⌉}`.** *(Checked all m < 600, a ≤ 64: exact equivalence.)*

Special cases, each a known anchor: `a = 1` — always alive (`\binom{m−1}0 = 1`): *hyperplanes are
always met*, R408's attack line. `a = 2` — alive ⟺ `m` even. `e_1` is alive at every mass (the
window's top slot never dies).

## 3. The two charts agree: Lucas runs = carry-free folds `[P — identification]`

In the carry chart, `v₂(m) ≥ s` says exactly `u_b = 0` for `b < s`: the configuration is fully
paired for `s` consecutive levels — **`s` clean folds**. So the window law *is* the minimal-carry
chain of the Bellman evaluation, and Kummer's theorem ("`v₂\binom{m}{j}` = number of carries in
`j + (m−j)`") is the dictionary: **delays = carries; live = carry-free; a broken run is a carry is
paid slack** (`σ′ = σ/2 − u`). B118's staircase modulus `2^{⌈\log_2a⌉}` — obtained there from
union-domination — is *derived* here from the row law: the gap's Lucas digits force `⌈\log_2a⌉`
clean folds, and the census is the free census of the folded domain:

> ### `β(a,n) = β_{free}\big(n/2^{⌈\log_2a⌉}\big) + \text{(entry dust)}` — **the staircase is Lucas**: each pinned mass-digit halves the census; brackets `(2^{s−1}, 2^s]` share one modulus; edges are where a new digit gets pinned.

## 4. The sign law and the `d`-parity `[P — one line]`

On the live lattice the mass is even (`s ≥ 1`). The sign bit is `\binom{m−2}{d−1}` (R491): `m`
even ⟹ bit₀`(m−2) = 0` ⟹ bit₀`(d−1) = 0` ⟹ **`d` odd**. *(Checked all even m < 600: no even-`d`
alive sign readout exists.)* So R512's measured "live pencils have odd `d`" is a one-line Lucas
consequence, and **R508's even-`d` obstruction lies off the live set** — exactly as B117(v)
asserted from the computed pattern. The odd-`d` elimination (gap propagates onto the shared
locator, appending degenerates) is the *only* elimination the live set ever presents.

## 5. Corners and forced carries: why the measured record looks the way it does `[P]`

**(i) Corner dichotomy.** At a corner `m = a`: fully alive ⟺ `v₂(a) ≥ ⌈\log_2a⌉` ⟺ **`a` is a
power of two** *(checked a < 600)*. Two-power rungs have carry-free corners; all other corners
are delayed.

**(ii) Forced carries.** The parity law `u ≡ a \pmod 2` forces `u ≥ 1` at every odd rung, so the
minimal ladder is `a ↦ ⌈a/2⌉` and its forced-carry count `c(a)` satisfies: `c(2^k) = 0`;
`c(2^{s−1}+1) = s−1` (the orbit `2^{s−1−j}+1` stays odd until it reaches 3 → 2); bracket `(4,8]`
profile `c(5..8) = (2,1,1,0)` *(checked)*. **Bracket-entry rungs — which are odd, `2^{s−1}+1` —
pay the most forced carries in their bracket; the 2-power edge pays none.**

**(iii) The measured record, derived.**

| measured anchor | derived from |
|---|---|
| rung 4 census exact, zero exceptions (R504) | `a = 4 = 2²`: carry-free corner, window fully alive |
| rung 3 dust ×≈3 (R504/R513) | `a = 3` odd: one forced carry at level 0 — a corner-sized factor |
| `u = 6` empty at rung 4 | overshoot `σ′ < 0` (B116) — unchanged |
| `u = 3` absorbed, `u = 5` leaks at rung 3 (R512) | `u ≤ a` pinned vs `F = 1` free — unchanged, now on the live set only |
| live pencils have odd `d` (R512) | §4, one line |
| mass-6 readouts dead at `d = 2,3`, alive at `4,5` (R491) | row 5 alive set `{0,1,4,5}` — runs of `2^{v₂(6)} = 2` *(reproduced exactly)* |
| the answer rung is a bracket entry `a^* = 2^{s^*−1}+1` (B118) | the entry rung is its bracket's thinnest: newest pinned digit + most forced carries |

## 6. The gate theorem (B117(v) discharged)

> **Theorem (the gate).** On every level, the window's alive pattern is the parity of one Pascal
> row; alive runs have length exactly `2^{v₂(m)}`; a rung-`a` window is leading-alive iff
> `2^{⌈\log_2a⌉} ∣ m`, i.e. iff the configuration folds cleanly `⌈\log_2a⌉` times. Off-lattice
> masses break the run: at least one condition falls to the Pascal column (delay = carry count,
> by Kummer; never silent, `t^* ≤ m−d`), lands deeper, and by the slack law lands corner-early —
> corner-sized dust, present only at bracket-entry rungs. On the live lattice the mass is even
> and the sign bit forces `d` odd: the live eliminations are exactly the odd-`d` ones.
> **Union-domination is general: the census is carried by the `v₂`-lattice, and the staircase is
> Lucas.** `[P as marked: §§1–5 proved/checked; "delayed ⟹ corner-sized" rides B116's slack law
> plus the measured entry factors]`

What this changes in the chain's statuses: B117(v) `[computed; general mechanical]` →
**`[P as marked]`**; B118's union-domination clause now has a proof by mechanism; the staircase's
modulus, previously read off the Bellman evaluation, is now *derived* from the domain's leading
arithmetic. The one soft joint left in the gate is the *size* of the entry dust (corner-sized —
structural by B116, measured ×≈3 at rung 3); its exact constant is part of the base-pinning item,
not a mechanism.

## 7. What remains after the gate

1. **The base constant `c ∈ [0.82, H]`** — absolute staircase placement only (decides the
   `ρ = ½` menu edge `a^* ∈ {4097, 8193}`); the bracket and the geometry are `c`-free.
2. Write-outs: banded words, base-`2^τ` rates, the list side, (★), Lean, the paper — whose proof
   core is now `THE_PROOF.md` (written this round).

## Fences

§§1–2, 4, 5(i)–(ii) are proved outright (trailing-ones arithmetic; one-line Lucas reductions) and
verified exhaustively in the stated ranges (`experiments/prize_round517_gate_lucas.py`: seven
laws, zero failures). §3's identification (runs = clean folds = minimal-carry chain) is exact as
arithmetic; its splice into the census formula is B118's evaluation, whose free-step/dust clause
rides B116 — statuses inherited, not hidden. §5(iii)'s table states coherences, not new claims.
**The prize is not proved** — the distance is the base constant and writing.
