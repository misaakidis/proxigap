# SYNTHESIS — THE BOOLEAN LANE (O001–O006): the mixed-member kill written out completely in the depth chart — two rungs, a derived ceiling, and both bits reduced to `P₀` parities — with the novelty ledger run *first* and two prior items superseded

> **SUBORDINATE TO `THE_BOOLEAN_CHART.md`** — the O lane's canonical document,
> current through O018. Where this note and the chart disagree, **the chart wins**.
> This note is kept as the running statement for its own arc.


> **SUPERSEDED (`notes/SYNTHESIS_THE_SESSION_20260901.md`):** written before O007's
> audit. Its §2 novelty ledger **overstates what is new** — the ε and Depth
> certificates are `SAFETY.md` §5 and the packet/cocycle equivalence is §4's
> Gaussian spine (S001). The mathematics stands; the attribution does not.
**2026-09-01, O lane.** Consolidates the whole lane and **supersedes the running
notes where they overreached**. Written in response to the user's charge
*"you are going back and forth with notes and corrections… first understand
fully then bank note"* — which is a fair reading of O003→O005: the audit was run
late (O003), two identities were banked wrong and corrected (O004), a research
item was banked and killed one round later (O004 item 1 → O005 §1), and a
headline was banked that turns out to specialise banked content (O005 §2).
**This note is the single statement; the running notes are subordinate to it.**

Operative documents unchanged: `SAFETY.md` (normative), `SAFETY_CHAIN.md`,
`SAFETY_2ADIC.md`, `THE_BOOLEAN_CHART.md` (the lane's own).
Harness: `experiments/o006_two_bit_kill.py` (plus `o001`–`o005`).

---

## 1. THE RESULT — the mixed-member kill, complete

`SAFETY.md` §5's criterion is (MK): *safety(3) ⟺ no **mixed-parity** member is
ever dark.* In the depth chart that statement closes to **two explicit bits**.

**(a) The ladder is made of genuine certificates `[T]`.** For `j < d_S`, where
`d_S := \min_{u∈S} v(Ψ(e_u))`, the depth coordinate `[Z^j]` annihilates
`Ψ(𝔽₂^S)` — verified as an **identity on the generators**, so each `[Z^j]` is an
explicit instance of `SAFETY.md` S117's criterion (*some `λ` with
`(Ψ^Tλ)|_S = 0`*).

> **Fence, load-bearing.** `SAFETY_2ADIC` §2½ records S117's retraction:
> *"leading-depth emptiness is not annihilation — image elements carry tails at
> pivot-free depths, so coefficient functionals are not certificates."* **This
> construction does not use that route.** Annihilation here is an identity
> (`[Z^1]Ψ(f) = (\binom{m}{2}+1)f_1 + (n_0n_1+n_1)f_0` for **every** `f`,
> 1200/1200), not an inference from an empty leading depth. The retraction stands
> and is not contradicted.

**(b) The ceiling `[T]`.** `[Z^2]Ψ(e_u) = (u \bmod 2) + a_2 + b_2` at
`m ≡ 2 \bmod 4`, `n_1` even (1952/1952). The `(u \bmod 2)` term is not constant
on a mixed support, so

> ### **every mixed phase member has `d_S = 2` exactly.**

Exhaustively confirmed (`h=8`: 4/4 mixed at 2; `h=16`: all 32 mixed at 2; the only
`d_S = 4` members are the 8 mono-parity ones). **The ladder is two rungs high on
the whole open case**, and deep only where it is not needed — mono-parity
descends for free (`SAFETY.md` §5).

**(c) The two bits `[T]`.** With the digit lemma
`E_s ≡ \binom{M_s}{2} + \binom{M_{s+h}}{2}` and `|P_1| = (m{-}4)P_{22}` exactly
over `ℤ` (and its odd-sum analogue even under the even-split law):

> ### `[Z^0]\,(γ{+}Q) = |P_0| \bmod 2` · `[Z^1]\,(γ{+}Q) = |P_0^{\mathrm{odd}}| \bmod 2`
> `P_0` = disjoint equal-sum triple pairs; `P_0^{\mathrm{odd}}` = those with odd common sum.
> *(Both verified on the entire exhaustive census.)*

**Therefore:**

> ### On a mixed phase member, darkness requires `|P_0^{\mathrm{even}}|` and `|P_0^{\mathrm{odd}}|` **both even** — and by the ceiling the depth chart says nothing further.

**Coverage `[T]`:** the comparison `v(γ{+}Q) < d_S` kills **4/4** at `h=8`,
**32/40** at `h=16`, **64/80** at `h=32` (exhaustive families), and every survivor
is a **packet** (`v(ē₁) = h/2`). For scale: `SAFETY_2ADIC` S120 measured *single
class functionals* covering ~25%; the depth functionals are a single family
covering ~80%.

## 2. WHAT THIS LANE ADDS, AND WHAT IT DUPLICATES — the ledger, run first

**New, as far as the audit reaches:**
- the **certificate ceiling** (§1b) — a derived upper bound on `d_S`, mixed case;
- the **depth-comparison framing** and its coverage counts (§1a, §1c);
- **`|P_1| = (m{-}4)P_{22}` exactly over `ℤ`** — a ℤ-refinement of S145's mod-2
  ring identity `P_1 = m·P_{22} + c(m) + N^{odd}`;
- **coset-evenness** `v(ē₁(S)) ≥ h/4` `[M]` (O003) — the *mass-uniform*
  strengthening of `SAFETY.md` §1's clustering bound
  (`v(ē₁) ≥ 2^{κ−⌊\log_2(m−1)⌋}`, which is `h/4` at mass 6 and decays above);
- the **complement identity** and the exhaustive `h=32` mass-26/30 censuses;
- the negative: **`\dim\ker Ψ = κ + \log_2 V` is phase-only**, refuted as a general
  operator fact — so Ore/skew rank theory cannot supply it.

**Duplicates, owned:**
- the mechanism half (Ψ deepens; the four-term gain formula with its tie caveat;
  the ruler law `v(τ^d{-}1) = 2^{v_2(d)}`) is **`SAFETY.md` §3, S038–S039**, stated
  better there;
- `\operatorname{im}A = Ψ(𝔽₂^S)` is §1½'s *"columns = `Ψ` elementarily"*;
- **O005's headline** — *"the depth-0 certificate is `|P_0| \bmod 2`"* — is a
  **total-parity specialisation** of `SAFETY_2ADIC` §510–526's *"the kill digit of
  `j = 3` is `P₀`"*. What is new there is only the **exact ℤ-identity** for `P_1`
  and the *pair* of bits with the ceiling that closes the list.

**Superseded:**
- **O004 item 1** (*"find a lower bound on `d_S` past 2"*) — **retracted**: §1b
  shows `d_S = 2` exactly on every mixed member, so the item was unreachable on
  the case that matters.
- **O005 §2's framing** — rescoped per the ledger above.

## 3. WHAT IS ACTUALLY OPEN, RANKED

1. **`|P_0^{even}|`, `|P_0^{odd}|` — the two parities.** The whole mixed kill is
   these two bits. A parity of a count of configurations is what an **involution
   proof** computes: *is there an involution on the disjoint equal-sum triple
   pairs of a pair-free set whose fixed points are countable?*
2. **Coset-evenness above mass 6** — `[M]`; the ladder's lower half (`d_S ≥ 2`)
   rests on it, so §1's counts are measurements, not a theorem.
3. **The packet residue.** Survivors are exactly the packets, where S099/S100 and
   S125's packet surgery already live.
4. **The `h=32` middle masses** — unsettled (`0/120{,}000` proves nothing against
   `\binom{32}{14} = 471`M).

## 4. TRANSFERS, FINAL GRADING

- **Involution / parity arguments** — now the top import, because §1c reduced the
  whole kill to two parities of configuration counts. More elementary than
  anything in the chain.
- **Coset weight distributions (Delsarte, MacWilliams for cosets)** — the tool for
  bounding `v(γ{+}Q)`; the dual `\ker Ψ^T` is computed.
- **Bogolyubov's lemma** in `𝔽₂^n` (energy ⟹ coset) — aimed at item 2, with
  O001's ultrametric energy `Δ(S)` as the energy.
- **Brown's ℤ₈ invariant** — additive under orthogonal sum, matching S123's block
  surgery.
- **Not transferring:** Ore/skew rank theory (killed, §2); cellular automata (a
  renaming of the polynomial algebra already in use).

## 5. STATUS AND FENCES

**`[T]`** — the `[Z^1]` general law (1200/1200); the `[Z^2]` identity and the
ceiling (1952/1952); the digit lemma; `|P_1| = (m{-}4)P_{22}` over `ℤ`; both bits
against their `P₀` reductions on the exhaustive census; the coverage counts.
**`[M]`** — coset-evenness above mass 6, on which `d_S ≥ 2` depends.
**`[X]`** — the kernel formula's generality; the record-parametric floor.

**Fences.** Clearing both bits is **necessary** for darkness, never sufficient —
nothing here constructs a dark member or rules one out. §1b's ceiling is an upper
bound and needs nothing; §1a's lower half is the `[M]` even-split law. The S117
retraction is respected by construction (§1a) and must stay respected by anything
built on this. The `h=32` middle masses are unsettled.

**Safety(3) is not proved; the prize is not proved.**
