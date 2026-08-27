# PRIZE ROUND 608 — THE CARRY FORM OF THE TRANSFER LEMMA, from pure address arithmetic: sums are computed by a THREE-INPUT ADDER (finite carry state `{0,1,2}`); twins = identical output prefix + opposite top bit; FRI is the register halving, AIR is the carry-transition constraint — the lemma is a SOUNDNESS STATEMENT ABOUT AN ADDER STARK; and THE CARRY DICHOTOMY: every matched pair is either ALIGNED (equal carries ⟹ identical column streams below the top ⟹ a pure WORD-SECTOR pair) or CARRY-CHEATING — the lemma reduces to "perfect pairings cannot balance their cheats"

**2026-08-27. Symbolic round: the transfer lemma's carry form derived from `out = 2·in +
selector` (R607) and nothing else, with FRI and AIR identified inside the derivation.** Every
step is elementary binary arithmetic; the dichotomy at the end re-derives the campaign's
two-phase structure *per matched pair* — the sharpest localization of the phases so far.

---

## 1. Twins and pair-freeness recurse through one bit `[P]`

Two integers are twins (`differ by h mod 2h`) iff they agree on bits `0..k−2` and differ at bit
`k−1`. Peeling bit 0 via `out = 2·in + s`:

> ### `y` twins `ỹ` ⟺ same selector **and** the child addresses twin one level down. Applied to points: parent pair-freeness ⟺ both children pair-free — the merge biconditional (R586 §1), re-proved in one line of address arithmetic. Applied to sums: `σ(T)` twins `σ(T̃)` ⟺ `b(T) ≡ b(T̃) (mod 2)` **and** the carry-corrected child sums `σ'+⌊b/2⌋` twin one level down.

## 2. The adder, FRI, and AIR `[P]`

A triple's sum is computed bit-serially: at level `d`, the column count `b_d(T) ∈ \{0..3\}` (how
many of the three addresses have bit `d` set) enters, the output bit is `(b_d + c_d) mod 2`, and
the carry updates by `c_{d+1} = ⌊(b_d + c_d)/2⌋` — a finite-state machine with carry state
`\{0, 1, 2\}` (state space of size `j` for `j`-fold sums). In this machine:

> ### **FRI is the register halving** (emit the bit, keep the rest), **AIR is the carry-transition constraint** (`c_{out} = (b + c_{in} − \text{bit})/2`, one local degree-2 relation per level), and **the transfer lemma is a soundness statement about a three-input adder STARK**: no pairing of execution traces can produce perfectly twinned outputs (identical prefixes, opposite top bits) from twin-free inputs.

## 3. THE CARRY DICHOTOMY `[P]`

Let `T, T̃` be a matched pair in a would-be death pairing. Output-bit equality at level `d`
gives `b_d ≡ b̃_d (mod 2)`; if moreover the carries agree at `d` and `d+1`, then (since values
in `\{0,2\}` or `\{1,3\}` with equal carry-out force equality) `b_d = b̃_d` **exactly**. Hence:

> ### every matched pair is either **ALIGNED** — carries equal at every level, hence **identical column streams below the top**: the sums differ only through the top-bit (word) columns, `σ − σ̃ = h·(b_{k−1} − b̃_{k−1})` with odd difference — a **pure word-sector pair** (same support statistics, different word weight); or **CARRY-CHEATING** — some level's carries differ, and the discrepancy stream must be exactly compensated at later levels to keep the output bits equal.

The two phases of the campaign reappear **per pair**: aligned pairs are sign-phase objects (at
the horizon, R583's odd class is precisely an aligned-class parity obstruction), cheating pairs
are support-phase objects. And the carry form of the lemma:

> ### **aligned-only pairings reduce by level-induction; the transfer lemma reduces to: no perfect pairing can balance its carry-cheats.** A cheat is a local carry discrepancy whose compensation is a global constraint on later columns — the adder's AIR makes every cheat propagate, and the lemma says the books can never close.

## 4. Fences

§1–§3 are proved as stated (binary arithmetic; the exactness step in §3 — equal parity + equal
carry-out ⟹ equal column count — was checked on all values). The reduction in §3's last display
is proved in the stated direction (aligned pairings descend); the residual statement — cheats
cannot balance — is the transfer lemma and remains **open**. The STARK reading is exact
terminology, not analogy, but no soundness theorem is imported by it. No experiments were run.
Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 5. Next

**(a)** The cheat calculus: a single cheat at level `d` (carry discrepancy `±1` or `±2`) forces
a specific compensating column-difference pattern at levels `> d` — derive the complete list of
minimal balanced cheat patterns (finite: carry state is ternary) and their address-space
solvability under pair-freeness; **(b)** the aligned sector alone: pairings by word-columns with
identical support statistics — at interior mass this is exactly the sign phase on `𝔅`, now as a
statement about word-column parities on fixed support statistics; confront with R590's `[LIN]`;
**(c)** the adder-STARK framing suggests importing the *proof style* of AIR soundness (local
constraints ⟹ global trace rigidity): formalize which local-to-global principle would close the
cheat calculus, as the target lemma.
