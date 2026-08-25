# The Lean side of `THE_PROOF.md` — §5, §7, §8 landed

*2026-08-25.  `THE_PROOF.md` (assembled R517, audited R522–R527) is now the
proof core, and its §11 ledger lists, among the remaining work, "**Lean (~8
elementary lemmas)**".  This note maps that ask onto `terminal-lean` and records
the four that landed today: the **full-rank transfer** (§5), the **corner
theorem** and **overshoot-emptiness** (§7), and the **row/window laws** (§8).
Three new modules — `Chain/Gate`, `Chain/Corner`, `Chain/Transfer`.  `lake
build`: **3034 jobs, 0 sorries, 0 warnings**, every theorem `#print
axioms`-clean.*

## 1 · THE_PROOF § ↦ Lean, as of today

| THE_PROOF | statement | Lean | status |
|---|---|---|---|
| §3 chart | `e_j(T) ≡ C(m,j)` mod `𝔮` — Pascal is the leading theory | `Chain/Digital.digital_congruence` | **P** |
| §3 chart | which `j` survive: bits, and `m = 2^r−2` ⟹ even `j` die | `Chain/Lucas` (`odd_choose_iff`, `even_family_empty`) | **P** |
| §3 antichain | `Res(A_U,B_U) = ±∏(u_i+u_j) ≠ 0` for pair-free `U` | `Chain/Polyphase.two_mul_oddHalf_eval`, `oddHalf_eval_ne_zero` (root-by-root) | **P** |
| §4 | a lie is a gapped locator; `cert = ±e_a` | `Chain/Locator` (A9) + `Chain/BinomialLine.binomial_line_witness` | **P** (monomial pair) |
| §4 | the carry tree `V_T = ∏_b D_{U_b}(X^{2^b})` | `Chain/Stratum.gen_carry` | **P** (one level) |
| **§5** | **the fold preserves the gap — full row rank, "two lines"** | **`Chain/Transfer.no_row_dependency`, `polyphase_no_row_dependency`** | **P** *(new)* |
| §5 | the Pell coupling `A² − yB² = ±V_Ū` | `Chain/Polyphase.pell_gen` | **P** |
| §6 | pin or pay: the step theorem's rank/dimension clauses | — | absent |
| **§7** | **corner: `V = X^a + c`, a `μ_a`-coset** | **`Chain/Corner.locator_corner`, `corner_coset`** | **P** *(new)* |
| **§7** | **overshoot ⟹ empty** | **`Chain/Corner.overshoot_empty`** | **P** *(new)* |
| §7 | the slack law `σ′ = σ/2 − u` and termination | — | absent |
| **§8** | **row law: alive runs have length exactly `2^{v₂(m)}`** | **`Chain/Gate.alive_run`, `le_two_pow_of_run`, `run_law`** | **P** *(new)* |
| **§8** | **window law: a rung-`a` window is alive iff `2^{⌈log₂a⌉} ∣ m`** | **`Chain/Gate.window_law`** | **P** *(new)* |
| §8 | sign law (`C(m−2,d−1)` forces `d` odd); corner-carry law | — | absent |
| §9 | `δ^* = 1 − ρ − a^*/n` **is** the grid point at threshold `κ + a^*` | `Chain/PartA.gridThreshold_answer_point` | **P** |
| §2¾ | the bridge `Bad(L) = image(S ↦ γ_S)` | `Basic.badGamma_unique`, `Filtration.certifiedSet_dichotomy`, `Chain/Budget.mem_badImage_iff` | **P** for binomial lines; the **general-pair** rank form is absent |

## 2 · What landed today, and why each is short

**§5, the transfer** (`Chain/Transfer`).  THE_PROOF says the full-rank claim is
two lines, and it is: from `p·B + q·A = 0` we get `A ∣ p·B`; relative primality
gives `A ∣ p`; the degree bound `deg p < deg A` then forces `p = 0`, and `A ≠ 0`
forces `q = 0`.  The coprimality it consumes is
`Chain/Polyphase.isRelPrime_polyphase_gen` — pair-freeness makes the Pell form
squarefree, so the halves share no factor.  **The lemma never mentions the rung**,
which is exactly THE_PROOF's "all rungs are rigid because the same resultant is
nonzero at every rung".

**§7, the corner** (`Chain/Corner`).  Vieta plus the gap: at `|T| = a` the gap
kills every middle coefficient, leaving `V_T = X^a + (−1)^a e_a(T)`; and any two
roots of `X^a + c` satisfy `(x/y)^a = 1`, which is the coset.  *A hypothesis the
prose omits:* the statement is **false at `a = 0`** (`vanish ∅ = 1`, not `2`), so
`0 < a` is carried explicitly.  Overshoot is the same reading one step further —
a gap longer than the mass reaches `e_m(T) = ∏_{x∈T}x`, and a vanishing product
on a domain that omits `0` is a contradiction.

**§8, the gate** (`Chain/Gate`).  With `m = 2^v·q`, `q` odd, `m − 1` has bits
`0…v−1` set and **bit `v` clear**.  Alive indices are the submasks of `m−1`
(`Chain/Lucas.odd_choose_iff`), so the free low bits give a run of length `2^v`;
and no run is longer because `(d + 2^v)/2^v = d/2^v + 1` has the *opposite*
parity, so one of `d`, `d+2^v` has bit `v` set.  That single clear bit is the
gate.  The window law then reads `a ≤ 2^{v₂(m)} ⟺ 2^{⌈log₂a⌉} ∣ m` through
`Nat.clog`.

## 3 · Verification outside the kernel

* Row law: longest alive run `= 2^{v₂(m)}` for **all `m < 300`** (299/299).
* Window law: "a run of length `a` exists ⟺ `2^{⌈log₂a⌉} ∣ m`" for all `m < 300`
  and all `a ≤ 32` (299/299).
* Corner theorem, both directions over `𝔽₉₇`: every coset `t·μ_a` has the maximal
  gap (30/30), and every gapped `a`-set is a coset (209/209).
* (Earlier, same session: Kummer 14400/14400; the subcube 37820/37820; the
  pairwise-sum evaluation 3000/3000; the graded witness/certificate law
  brute-forced end to end at `(97,16,4)`, 1185/1185.)

## 4 · What the Lean ask still contains

Of THE_PROOF §11's `[P]` list, four items remain unformalized, and none of them
is deep — they are bookkeeping the prose does in a line:

1. **§6's step theorem** — the rank/dimension clauses (`F = max(0,(u−a)/2)`,
   pinned vs free).
2. **§7's slack law** — `σ′ = σ/2 − u` and the `⌈log₂σ₀⌉` termination count.
3. **§8's sign law** — live masses even, `C(m−2,d−1)` forcing `d` odd; and the
   corner-carry law (`m = a` carry-free iff `a = 2^k`).
4. **§2¾'s bridge in general-pair form** — the `2×a` incidence matrix, its rank
   trichotomy, and `Bad(L) = image(S ↦ γ_S)` for *every* pair.  The library has
   this for the monomial family and has the uniqueness half (`badGamma_unique`)
   in general; what is missing is the GRS-dual packaging.

Item 4 is the one with content for the paper: it is what makes "the census **is**
the error" a theorem about arbitrary lines rather than about the family the rest
of the chain computes with.
