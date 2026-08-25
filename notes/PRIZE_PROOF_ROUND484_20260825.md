# PRIZE ROUND 484 — the parity law, the Sylvester–Habicht stack, and the minimal-carry renormalization `a ↦ ⌈(a+1)/2⌉`

**2026-08-25. Analytical/symbolic; exact symbolic checks only.** Executing the plan's step 3
(write the matrices) by hand at the shallow strata. Results: a global parity law tying rung to
stratum; the odd-size polyphase structure with the resultant formula extended; the identification
of the descended rung system with the **Sylvester–Habicht stack** of `(A,B)`, whose two rank rules
are the automaton's transition calculus; the **minimal-carry renormalization law** (item 57's
"each rung of ascent buys one level of descent", now proved stratum-wise for every rung); and the
concrete rung-3 landscape at `ρ = 1/2`, which derives the chain's `≈2^{60.6}` rung-3 figure
structurally.

---

## 1. The parity law `[P, one line]`

`m = n − n/2^τ − a` and `n − n/2^τ` is even, so

> ### `m ≡ a (mod 2)`, hence `|U_0| ≡ a (mod 2)`: **even rungs live on even carry words, odd rungs on odd ones.**

Odd-size carry words had never been analysed (all previous strata work had `a = 2`). They differ:
for `|U| = u` odd, `D_U = A(X²) + XB(X²)` has **`deg A = deg B = (u−1)/2`** (equal!), and the Pell
identity flips sign: `A² − yB² = −V_{Ū}`.

**The resultant formula is uniform** `[P + M symbolic, |U| = 2,3,4,5,6]`:
> ### `Res(A,B) = ±∏_{u<u'∈U}(u+u')` for **every** `|U| ≥ 2`, even or odd

(same proof via `B(u²) = −D_U(−u)/(2u)`; at `u = 3` it is the classical
`(u_1+u_2)(u_1+u_3)(u_2+u_3) = e_1e_2 − e_3`, verified). So B81's valuation law
`v(Res) = Σ2^{v_2(Δ)}` and its non-vanishing (pair-freeness) hold at odd sizes verbatim.

## 2. The descended rung system is the Sylvester–Habicht stack `[P]`

From `V_T = V(X²)D_U(X)`: `[X^d]V_T = Σ_ρ V_ρ\,b_{(d−1)/2−ρ}` for `d` odd (a **B-shift row**) and
`Σ_ρ V_ρ\,a_{d/2−ρ}` for `d` even (an **A-shift row**). The rung-`a` system (conditions at
`d_0, …, d_0−a+2`, certificate at `d_0−a+1`) is therefore the `a`-row **band stack of alternating
`B`- and `A`-shifts** — the Sylvester–Habicht matrix family of `(A,B)` — acting on the level-down
window `(V_r)`. Two rules run everything:

> **(i) effective codimension** of the stratum `=` rank of the condition rows;
> **(ii) total collapse** (certificate constant on the stratum) `⟺` the certificate row `∈` span of
> the condition rows.

Rank data of band stacks of a polynomial pair is classical: **subresultants**, computed by the
Euclidean remainder sequence, i.e. by the **continued fraction of `A/B`**. So, with B81/R468:

> ### Within a level, the rung ladder is the continued fraction of `A/B` (partial quotients); across levels, the tower is the continued fraction with partial numerators `V_{Ū_b}` (det of the transfer). **Two axes, one Euclidean scheme.**

And the first minors are explicit and **never vanish**: at `u = 3` the 2×2 condition minor is
`±(e_1e_2 − e_3) = ∓∏(u_i+u_j) = ±Res(A,B) ≠ 0` by pair-freeness. *At these ranks rigidity has no
exceptional locus at all*; exceptions can enter only at deeper subresultants (Sylvester double
sums — their root formulas are the next objects to write).

## 3. The minimal-carry renormalization law `[P]`

Apply §2's rules at the two shallowest strata. For `u = 1` (`A, B` both constants) the odd- and
even-`d` rows at consecutive `d` hit the **same** `V`-index, so condition rows **merge in parity
pairs**; for `u = 2` (`B` constant) every second `B`-row is a multiple of the `A,B`-combination
above it (**dependent**); for `u = 0` the odd-`d` rows vanish (**automatic**). Counting surviving
independent conditions and reading the certificate row:

| stratum | mechanism | rung `a` ↦ level-down rung |
|---|---|---|
| `u = 0` (even `a`) | odd rows automatic | `a/2` — **item 57 recovered**; at `a = 2`: rung 1 = the free/attack stratum (the crystal image) |
| `u = 1` (odd `a`) | rows merge in pairs | `⌈(a+1)/2⌉` — at `a = 3`: rung 2 |
| `u = 2` (even `a`) | every second `B`-row dependent | `⌈(a+1)/2⌉` — at `a = 2`: rung 2 (**B63**); at `a = 4`: rung 3 |

> ### **Minimal-carry renormalization:** the shallowest stratum of rung `a` is the level-down problem at rung `⌈a/2⌉` (`u = 0`) or `⌈(a+1)/2⌉` (`u = 1, 2`) — *"each rung of ascent buys one level of descent", proved stratum-wise for every rung, from row calculus alone.*

(Also real, but **interior-only**: at `u = 2` a consecutive-*triple* system whose top row is a
`B`-row has its certificate row in the span of its condition rows — total collapse, `cert ≡ 0` on
the stratum. By §1's parity law this shape never occurs at top level; it occurs inside **banded
descendants**, which do not obey the global parity relation. Recorded as a collapse rule for the
automaton's interior states.)

## 4. The rung-3 landscape at `ρ = 1/2` `[P by Lucas + §3]`

At `a = 3`: `m = n/2 − 3` (odd), strata `u = 1, 3, 5, …`, conditions `e_j = e_{j+1} = 0`,
certificate `e_{j+2}`.

- **Alive pencils** (double Lucas): both `C(m,j)` and `C(m,j+1)` even. At `n = 32` (`m = 13`):
  `j ∈ \{2, 6, 10\}`.
- **`u = 1` is the self-copy, and it is a *rung-2* copy:** by §3 it is the rung-2 problem at order
  `n/2`, pencil `j_1`. So
  > `|Bad_{a=3}(n)| ⊇ \text{Bad}_{a=2}(n/2)` — and at the prize band the dominant term is the
  > rung-2 census at `n = 128`: crystal `C(64,31) ≈ 2^{60.9}` — **the chain's `≈2^{60.6}` rung-3
  > figure, derived structurally** (it is the one-octave-down rung-2 census, drift included).
- **The open kernel at `a^* = 3`, localized:** the `u ≥ 3` strata. At `u = 3`: multiplicity
  `≈ C(h,3)·2³` carry words; per word, the two condition rows are **independent with determinant
  `±∏(u_i+u_j) ≠ 0`** (§2 — no exceptional locus), so the family is a rank-2 slice of the
  level-down window variety and the certificate is a third, independent (by the same stack) affine
  functional on it. *The a* = 3 safety bound is: the number of values of one explicit functional on
  one rank-2 slice, summed over `≈2^{21.6}` carry words, plus the recursed `u = 1` term.*

## 5. What this adds to the plan

Step 3's automaton is no longer abstract: its **states** are (window, #independent conditions,
which shifts) — Sylvester–Habicht data; its **transition rules** are §2(i)–(ii) plus §3's table;
its **first entries** are computed (the minimal-carry row of every `M_d`, and the `u = 3`
independence with explicit determinant). The remaining entries are the deeper subresultant ranks
and the per-state image factors — the two named kernels, unchanged but now with their matrix rows
written.

## Fences

§1–§3 are proved (row calculus on verified coefficient formulas; symbolic checks for the odd-size
polyphase identities at `|U| = 3, 5`). §4's landscape statements are Lucas evaluations plus §3;
the containment `Bad_{a=3} ⊇ Bad_{a=2}(n/2)` is exact, the `2^{60.9}` reading of the chain's old
figure is a consistency observation, not a theorem about equality. The `u ≥ 3` image bound remains
**open** — it is the safety kernel, restated concretely. **The prize is not proved.**
