# Yuan-Zhu rank reduction as a candidate sixth source: it re-derives the block dichotomy, and dies on the residue for the ROOT reason

*2026-07-21. Charge: test the sixth-source candidate (Yuan-Zhu, arXiv 2605.07595v2, syndrome space + rank reduction + local-profile theorem) and extract the minimal property of the evaluation set it consumes. Read at source from the extracted PDF (`scratchpad/yz.txt`, 45pp). Companions: `yuan_zhu_syndrome_space.md` (Corrections 20/21), `THE_ROOT.md` (the rank collapse), `heights_and_the_window.md` §8 (the [THM]), `exponent_race.md` (the programme question). Experiments: `experiments/yuan_zhu_local_profile_check2.py`, `experiments/yuan_zhu_collective_rank_toy.py`.*

*Headline: the local-profile theorem consumes **general position** of the evaluation set; `mu_n` provably violates it, and the violating objects are **exactly the blocks**. So the whole route collapses onto the residue the campaign already isolated. But the rank-reduction step is the first genuinely **collective** mechanism examined that also **passes F2** — worth keeping as the template the programme question asks for, with a now-precise reason it has no fuel on the block-free stratum.*

---

## 1. What the paper actually does (verified at source)

Four ingredients: (i) syndrome-space reformulation `d(y,C)<=E iff Hy in H_E`; (ii) a **witness matrix** `X=[x_1|...|x_K]`, columns = low-weight (`<=E`) preimages of `K` points on a syndrome line `L={s_0+alpha s_1}`; (iii) a **deterministic rank-reduction** (Thm 3.5/3.7): if `rank(X)=t>=3` one passes to a `gamma`-fraction of columns dropping rank by 1, because `X = a u^T + b v^T + sum_l c_l w_l^T` forces the `c_l` to be **codewords** (weight `>=d`), and each low-weight column must vanish on a `>=(d-E)/d` fraction of `supp(c_t)` — pigeonhole gives a shared zero coordinate, killing one rank. Iterating to rank 2 puts all survivors on **one affine line** in `F_q^n`; then `K gamma^{t-2} <= B_{E,E+}` (a Johnson-type cap). (iv) The last step rules out high-rank witnesses. For random **linear** codes: union bound over the random parity-check `H` (Lemma B.1: `q^{-r(s+3)}`). For random **RS**: `H` is structured, so the union bound is replaced by the **local-profile theorem of [LMS25]**.

**The transfer to us is exact and linear.** A fibre difference `u = 1_M - 1_{M'}` with `E_w(M)=E_w(M')` satisfies `sum_i u_i alpha_i^j = 0`, `j=1..w` — i.e. `u` lies in the `F_p`-kernel `C_w = {u : V u = 0}` of the `wxn` Vandermonde `V=[alpha_i^j]`, an `[n,n-w]` dual-RS **MDS** code. Yuan-Zhu witness matrices are precisely low-weight families in `C_w`; the naive transfer gives `L <= 2^{n-w}` (weaker than determinism `2^{n-d0}`), all gain from randomness — **confirming the handoff's Correction-20 arithmetic from the deterministic side.**

## 2. (a) The property P(L) the local-profile theorem consumes — quantifiers exact

**Lemma 6.3 (= Thm 3.10 [LMS25]), verbatim.** `C = RS_q((alpha_1,...,alpha_n);k)`, `alpha_i` **iid uniform** in `F_q`, `k=Rn`. Let `V=(V_1,...,V_n)` be a `b`-local profile (each `V_i <= F_q^b`), `0 != U <= F_q^b`. **If** `q>kb`, `eta n >= 2b(b+1)`, and `R <= R_{V,U} - eta` (with `R_{V,U} = max_{W subsetneq U}(1 - (sum_i dim(V_i cap U) - dim(V_i cap W))/(n(dim U - dim W)))`), **then** `Pr[C contains (V,U)] <= (2b-1)((4b)^{4b} k/(eta q))^{eta n/(2b)}`. Here *"C contains (V,U)"* = there is `A in F_q^{nxb}` with each **column** a codeword, each **row** `A_{i,*} in V_i`, and `Row(A)=U`.

- **Probability space:** the iid uniform evaluation tuple `(alpha_1,...,alpha_n)`. The profile `(V,U)` is FIXED; the union over profiles is Prop 6.5.
- **Deterministic property a fixed set must have** (Prop 6.5, read deterministically): for `R`, `1<=b<T`, `T rho < theta < b(1-R)`, `E=floor(rho n)` — there is **no** triple `(t,U,X)` with `b+1<=t<=T`, `dim U=b`, `X in F_q^{nxt}` full rank `t`, all columns of weight `<=E`, and `X.U subset C`. Equivalently: **no `b`-dim subcode of `RS(L;k)` lies in the span of `<=T` low-weight vectors.**

> **P(L) minimal form:** the evaluation set is in **general position** — no `O(1)` low-weight vectors span a subcode below the threshold rate. It is a subspace-design/genericity condition, delivered *with high probability over the random set*, hence vacuous for any single fixed set unless verified.

## 3. (b),(c) mu_n provably VIOLATES P — a new named exclusion

**[DERIV, unconditional].** For any `mu_{d0}`-coset `G` (`d0>w` a power of two): `sum_{x in G} x^j = g^{aj} sum_{beta in mu_{d0}} beta^j = 0` for all `j` not divisible by `d0`, in particular all `j=1..w`. So each **coset indicator `1_G` is a weight-`d0` {0,1}-codeword of `C_w`**, and the `B=n/d0` disjoint indicators form a **rank-`B` low-weight witness family = a local profile of small total dimension** — exactly the object the LMS25 theorem forbids for random RS. This is `THE_ROOT`: subgroup structure makes sub-coset low power-sums vanish for free.

**[MEASURED, `yuan_zhu_local_profile_check2.py`].** `n=8` full band `p in {41,73,89,97,113}` (`p_min=41`, `p-1>=4n` so random `n`-subsets are genuine), `n=16` band `{97,113,193,241,257}`. (Cautionary `p_min` note recorded: at `n=16,p=17` the group `mu_16 = F_17^*` is the whole field, so v1's random comparison there was vacuous — fixed by requiring `p-1>=4n`.)

| cell | coset ind. in C_w | {0,1}-codewords of C_w, mu_n | random avg | {-1,0,1} control mu_n / rand |
|---|---|---|---|---|
| n=8, w=3, all p | B/B (2/2) | 3 (2 at wt 4, 1 at wt 8) | **0.00** | 3 / ~0.1 |
| n=8, w=2 [degen] | 2/2 | 3 | 0.00-0.08 | 3 / ~1.4 |
| n=16, w=4 | 2/2 | (partial run) | - | - |

The **{-1,0,1} (difference) count matches** mu_n and random up to the structured coset differences — MacWilliams blindness (`THE_ROOT` 4.1) and the campaign's "gas not enriched on mu_n". The discriminant is the **{0,1} SET/condensate** structure.

> **NAMED EXCLUSION — the Local-Profile Genericity barrier.** The randomness-consuming half of Yuan-Zhu (LMS25) is a *general-position* statement; `mu_n` is maximally non-generic (a multiplicative subgroup), and contains the precise low-weight local profiles — the `mu_{d0}`-coset indicators, i.e. the binomial factors `X^{d0}-c` — that the theorem forbids w.h.p. over random sets. Class: alongside MacWilliams blindness and GV=Johnson. Structural reason: `THE_ROOT` (`n|p-1` => trivial Frobenius => sub-coset power-sum vanishing => free low-weight kernel codewords).

## 4. (d) The weaker P' mu_n satisfies buys nothing

Once the blocks are removed, the difference kernel of `mu_n` is generic (the {-1,0,1} control), so `mu_n` satisfies a **restricted** genericity `P'` = "block-free-restricted local-profile absence". Feeding `P'` into the deterministic rank reduction: on the block-free stratum the witness matrices have **no low-rank structure** (§5), so no rank collapse and no improvement past the naive `2^{n-w}`. The local profiles that `mu_n` DOES contain are exactly the blocks, which core-invisibility already discharges. **The Yuan-Zhu route therefore reduces to the same residue (R*): it is an independent coding re-derivation of the block / block-free dichotomy, not a sixth source of inequality.**

## 5. (e) Collectivising rank reduction on top of heights — the right shape, no fuel on the residue

The programme question (`exponent_race.md` §5) asks for a **collective (stratum-level)** argument worth a factor `log n` in the exponent of `p`. Rank reduction is exactly stratum-level: a witness matrix over many list elements, sharing column space, collapsing `K` explanations to a rank-2 object at once. And — importantly — it is a **rank/pigeonhole** argument, **not a moment method**, so it is **NOT barred by the corpus moment-impossibilities** (`THE_ROOT` §5). This is the first collective mechanism the campaign has examined that clears both bars (F2 and the moment wall).

**Toy test [MEASURED, `yuan_zhu_collective_rank_toy.py`, n=16,w=3,m in {6,8}, p_min=17].** For real fibres with `L>=3`:
- **Full difference-span rank = `L-1`, block-free rank = `|bf|-1`, in every fibre** (L up to 7). No rank collapse: block-free members are in **general position** within `C_w`.
- The only rank structure is **exact / coset-exchange** differences (measured `|N|=0`, a `Phi_n` factor) — the `R=0` branch that per-pair heights already exploit. Surviving nonzero pairwise norms sit at 0.46-0.66 of the `(2k)^{n/4}` archimedean budget (echoing `norm_per_rung`'s 82-94%).

**Verdict on collectivisation.** The heights machinery gives per-pair norm budgets `p^{w/2} <= |N(f_D)| <= (2k)^{n/4}`, capped per-pair at exponent `(1/gamma)log n`. Rank-reduction collectivisation would replace `L` independent budgets by a count of large-`p`-adic-norm vectors in a **low-rank** archimedean-bounded family — a height+rank hybrid that could in principle beat per-pair. **But its fuel is a small shared column space, which requires structured low-weight codewords; on the block-free residue those are exactly the removed blocks, and the members are measured full-rank.** So the toy 3-member rank argument gives nothing over 3 independent norm budgets. Collectivisation-via-rank will bite the residue only if a *different* low-rank structure (not the cosets) is found there — for which the sole current hint is the mild percent-scale hyperuniformity of `exponent_race.md` §4.

## 6. (f) Filter

| filter | verdict | reason |
|---|---|---|
| F1 (survives gamma->1/log n) | **FAILS** | strength = abundance of structured low-weight codewords = blocks = Theta(gamma n); vanishes at the low-gamma endpoint |
| F2 (equidistribution route) | **PASSES** | rank/pigeonhole, not character sums; no sqrt-p barrier — the one clear pass, and why the shape is worth keeping |
| F3 (beats Johnson at B=4 for mu_n) | **FAILS** | deterministic rank reduction alone gives `2^{n-w}`; the capacity half needs genericity mu_n lacks |
| ROOT (beyond rank-1 shadow) | **FAILS** | the coset codewords ARE the rank-collapse survivors; nothing recovered on the block-free stratum |

## 7. Net

- **[VERIFIED at source]** Local-profile theorem = Lemma 6.3 = Thm 3.10 [LMS25]; consumes iid-random evaluation set; property = general position; only randomness-consuming ingredient; distinct-evaluation transfer (Lemma 6.8) is w.h.p. and fixed-slack only.
- **[DERIV/MEASURED]** `mu_n` violates P by the explicit coset indicators — a new named exclusion, the Local-Profile Genericity barrier — and the route reduces to the existing residue.
- **[MEASURED]** Block-free members are full-rank / general position: rank-reduction collectivisation has no fuel on the residue.
- **[DERIV, kept]** Rank reduction is the first collective mechanism that passes F2 and dodges the moment wall — the correct template for the programme question; the open sub-question is whether any *non-coset* low-rank structure exists in the block-free stratum.

---

### Ledger

| # | claim | tag | scope / caveat |
|---|---|---|---|
| 1 | Local-profile thm = Lemma 6.3, prob over iid random eval set, only randomness ingredient | [VERIFIED at source] | extracted PDF `scratchpad/yz.txt` |
| 2 | P(L) = general position: no O(1) low-weight vectors span a subcode below threshold rate | [DERIV] | Prop 6.5 read deterministically |
| 3 | fibre differences lie in C_w (dual-RS MDS); naive transfer L<=2^{n-w} | [DERIV, exact] | linear; matches Correction 20 |
| 4 | mu_{d0}-coset indicators are weight-d0 {0,1}-codewords of C_w; B disjoint, rank B | [DERIV, unconditional] | THE_ROOT mechanism |
| 5 | mu_n has 3 {0,1}-codewords of C_w vs random 0.00 (n=8,w=3, full band p_min=41) | [MEASURED] | n<=16; w=2 rows degenerate |
| 6 | {-1,0,1} difference count matches mu_n / random (MacWilliams blindness) | [MEASURED] | discriminant is the {0,1} structure |
| 7 | route reduces to residue R* (blocks = the local profiles = removed) | [DERIV] | not a sixth source |
| 8 | block-free member differences full-rank (general position); no rank collapse | [MEASURED] | n=16,w=3,m in {6,8}, p_min=17; small L |
| 9 | rank reduction is collective + passes F2 + not moment-barred, but fuel-less on residue | [DERIV] | template for programme question |
| 10 | Filter: F1 fail, F2 pass, F3 fail, ROOT fail | [DERIV] | HANDOFF §3b |