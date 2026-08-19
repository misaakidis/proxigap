# THE PRIZE — ROUND 357 (analytic, framing): **FRI in the current language — and the finding that FRI's soundness is a *first-round* problem** — (357-A) **an FRI round *is* the MCA pencil**: `\mathrm{fold}_β(f) = f_e + β f_o`, so the folded word is literally the point `β` of the line `\{f_e + γ f_o\}`, and 331-A1 applies verbatim per round — **each agreement set certifies at most one bad `β`**; (357-B, the finding) **after one fold there is no arithmetic seam and no structured attack**: 337-B proves the level-`64` relation lattice is ternary-free for *every* admissible `p`, and the availability law drops the antipodal family from `2^{124.15}` to `2^{60.6}` — so **rounds `≥ 2` are safe unconditionally with `≈66` bits of slack, and every conditional statement in the campaign lives in round 1**; (357-C) **folding actively destroys structure**: the free address coordinate is torsion-valued, folding halves its home `μ_n → μ_{n/2}` while the challenge multiplies it (`λ ↦ λβ`), so a covariant attack keeps its discount with probability `≈ n/2p = 2^{-248}` — R148's law 2, now priced; (357-D) **T4 *is* the line-decoding object** ([ABF26] Thm 4.22 / [CGHLL26] App. A): a pencil sweeps one address row affinely in `γ`, so "the realized addresses on the swept line" and "the decoding map is affine" are the same question in two coordinate systems; and (357-E, a trap worth flagging) **[ABF26] Table 5's `δ^* = 0.492` is not our `126/256`** — it belongs to the §6.4 deployed instance (`\|𝔽\| ≈ 2^{186}`, `n = 2^{18}`–`2^{21}`), and the numerical near-coincidence is an artifact of both sitting just under `1-ρ = 1/2`; by the ray (R347) deployed FRI is `~11{,}000` rungs from the knife edge that defines the prize

**2026-08-19.** Analytic; no computation run. Instruction: explore FRI with our framing. Updates
`GEOMETRIC_PRIZE.md` §6 (R148–R154's three laws), which predates the address mechanism (R334), the
rank strata (R331), the Merkle collapse (R337) and the ray (R347). Tags: **[cited]** proved
elsewhere; **[fresh]** this round's reading, elementary but unaudited.

---

## 1. 357-A — an FRI round is the pencil

Write `f(x) = f_e(x^2) + x f_o(x^2)`. The FRI fold at challenge `β` is
`\mathrm{fold}_β(f)(y) = f_e(y) + β f_o(y)` on `μ_{n/2}`. So:

> ### The folded word **is** the point `γ = β` of the line `\{f_e + γ f_o\}_{γ∈𝔽}` — the very
> family `ε_{\rm mca}` quantifies over. That is *why* MCA and not CA is FRI's notion (Remark 6.7),
> and it means the session's per-line results are per-round results.

Consequences, transported verbatim **[cited: 331-A1, 331-A]**:

- **Each agreement set certifies at most one bad `β`.** Two distinct challenges agreeing with
  codewords on the same set force the *pair* `(f_e, f_o)` to agree there — which is exactly the
  correlated case the mutual clause deletes. R148's law 1 ("bad challenges lie on the arc", one
  `β` per collapsing pair) is the `n = 16` shadow of this.
- **The round's error is the rank-exactly-1 stratum** of the round's window matrix; the rank-0
  stratum is the list term of Lemma 6.6, and the query term is the third. **FRI's soundness is a
  sum, over rounds, of one matrix's strata.** **[fresh, as a statement]**

## 2. 357-B — the difficulty is entirely in round 1

Two independent facts, one arithmetic and one combinatorial, both proved this session:

| after one fold | statement | slack |
|---|---|---|
| **arithmetic** | the level-`64` relation lattice contains **no nonzero ternary vector**, for every admissible `p` (AM–GM floor `p^{2/64} = 245.1 > 64`) — the seam simply does not exist below the root **[cited: 337-B]** | unconditional |
| **combinatorial** | the antipodal family drops `2^{124.15} \to 2^{60.6}` (availability law: the crystal at depth `j` is `≈ 2^{n_j/2}/\sqrt{πn_j/4}`) **[cited: THE_REDUCTION §2, GRAPH_PRIZE §3]** | `66.4` bits under `ε^*\|𝔽\|` |

> ### **357-B.** For `𝒞 = RS[𝔽_p, μ_{256}, 128]` with `p ≈ 2^{255}`: **every FRI round after the
> first is safe with `≈66` bits of margin from the structured side and carries no arithmetic seam
> at all.** All of the campaign's conditionality — `(H)`, 287-B, cleanliness, T3/T4/T5 — lives in
> **round 1**. The Merkle collapse (337-C, `θ_{128} = 1 + ξ_{128}`) is the same sentence in the
> lattice: *the tower authenticates every level below the top for free.* **[fresh, as an
> assembly of two cited results]**

Corollary for how to read the protocol: FRI's `r`-round soundness analysis need not be uniform.
Round 1 needs the full machinery; rounds `2\ldots r` need only the char-0 classification (281-A,
unconditional) plus a `66`-bit-slack count. **The recursion is not the hard part; the entrance is.**

## 3. 357-C — folding destroys the discount, and the price is exact

The adversary's only free move is the torsion-valued address coordinate (`e_{|T|} ∈ μ_n`, cost `n`
not `p`; 278-C). Under folding two things happen at once **[cited: R148 law 2, R149's bit-drop,
334]**:

> the coordinate's home halves, `μ_n → μ_{n/2}`, while the challenge multiplies the pinned value,
> `λ \mapsto λβ`. So the folded attack keeps its discount **iff `λβ ∈ μ_{n/2}`**, which for uniform
> `β` happens with probability
> ### `\;\dfrac{n/2}{p-1} \;≈\; \dfrac{n}{2p} \;=\; 2^{-248}\quad\text{at the prize's parameters.}`
> Otherwise the address costs a full field element and the family collapses to background.

**This prices R148's law 2.** A covariant attack "survives every challenge" as a *family* — but it
survives *as a discounted family* only with probability `2^{-248}`. At `n = 16, p = 97` the same
formula gives `8/96 = 8.3\%`, which is the order of R148's measured `40/97` survivals — small-`p`
artefact, exactly as the campaign's other small-`p` corrections predicted. **[fresh: the
identification of the survival probability with `n/2p`; the measurement is R148's]**

## 4. 357-D — T4 is the line-decoding problem

[ABF26] Thm 4.22 ([GG25]): `(δ,α,\tfrac{n+1}{|𝔽|})`-line-decodability implies
`ε_{\rm mca} ≤ α`; the paper names line decoding as a route into the grand MCA challenge, and
[CGHLL26] App. A states conjectures about it. In our coordinates **[fresh]**:

> a pencil sweeps **one address row affinely in `γ`** (334 §1, R331); a bad `γ` is a *realized*
> address on that swept line; and line-decodability says the map `γ \mapsto` (the decoded
> codeword) is affine with high probability. **So "count the realized addresses on the swept
> line" (T4) and "the decoding map is affine" (line decoding) are one question in two coordinate
> systems** — with T4 the counting form and line decoding the structural form.

That is a genuine point of contact with the literature's own named route: any progress on either
side is progress on the other, and the campaign's antipodal-pencil extremal (`2^{124.15}`,
`1.85`–`3.85` bits under the allowance) is the concrete extremal that a line-decoding statement
would have to accommodate.

## 5. 357-E — a numerical trap, flagged

[ABF26] Table 5 reports `δ^* = 0.492` (with `t = 131`) as the smallest distance at which
[KKH26]'s antipodal bound proves soundness error `≥ 2^{-128}`. **That is not our `126/256 =
0.4921875`.** It belongs to §6.4's deployed instance — `𝔽` a sextic extension of KoalaBear
(`\|𝔽\| ≈ 2^{186}`), `k = 2^{20}`, `n\cdot s = 2^{21}` — and the near-coincidence is an artefact of
both numbers sitting just under `1-ρ = 1/2` at rate `1/2` (`t = 131` follows from `δ` alone, which
is why the query counts also agree). By the ray (R347), the deployed instance's Elias window is
`≈ 11{,}000` rungs wide against our `1.004`:

> ### the knife edge that defines the prize is a property of the ray `n ≈ \log_2|𝔽|`, **not** of
> deployed FRI. At `n = 2^{21}` over a `186`-bit field the rung structure has enormous slack, and
> the operative bottlenecks are the Johnson-radius restriction and the query term `(1-δ)^t`.

## 6. What this changes

```
FRI round      = the MCA pencil; 331-A1 gives one bad beta per witness set          [357-A]
round >= 2     unconditionally safe: no seam (337-B) + 66 bits of slack (availability) [357-B]
               => ALL conditionality is in round 1; the recursion is not the hard part
folding        destroys the torsion discount with probability 1 - n/2p = 1 - 2^-248   [357-C]
T4             = the line-decoding object, in counting coordinates                    [357-D]
deployed FRI   is ~11,000 rungs off the prize's knife edge; Table 5's 0.492 is a
               different instance -- do not read it as our answer                     [357-E]
unchanged      the open items: (H)/287-B, T3, T4, T5, PrizeFieldInhabited
```

## Fences

357-A's identification of the fold with the pencil is the definition of `\mathrm{fold}_β` plus
Def 4.3, displayed; the transported consequences are 331-A1 and 331-A, proved. 357-B is an
**assembly of two cited results** — 337-B (proved, ternary-only, with its named height-2 residual
stratum) and the availability law's family sizes (heuristic Gaussian normalisation, as always) —
and its scope is the structured/crystal side plus the ternary seam; it does **not** claim that
rounds `≥ 2` need no all-words argument, only that they carry no arithmetic seam and `66` bits of
structured slack. 357-C's probability is elementary counting on `λβ ∈ μ_{n/2}` for uniform `β`; the
`n = 16` comparison is order-of-magnitude against R148's measurement, not a fit. 357-D is a
correspondence of *objects*, not a theorem that T4 and line-decodability are equivalent — the
implication proved in the literature runs line-decoding `⟹` MCA, and the converse is not claimed.
357-E's reading of Table 5 is from the source PDF (R332's read) and the ray arithmetic is R347's.
No computation was run; nothing here bears on the open items.

**The prize is not proved.** But FRI now has a sharp shape in our language: the protocol is a
sequence of pencils down the torsion tower, **only the first of which is hard** — below it the
lattice is provably clean and the adversary's discount has already evaporated — and the one
question that remains is the same one, asked of the entrance.
