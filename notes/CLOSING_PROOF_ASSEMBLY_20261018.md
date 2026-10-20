# The closing proof, assembled from the repository — what is proved, what is left, and where each piece lives

*2026-10-18. Assembled from the repository up to the corpus horizon (2026-10-04, `corpus/`, read through its graph and
`HINTS_FOR_THE_PROVER.md`) and from the framework note `RADIX2_DFT_FRAMEWORK_20261009.md` after it (§§1–395). Principal sources:
`notes/THE_PROOF_CHAIN_20260920.md` ("the chain"), `notes/MASTER_PLAN_20260927.md`, `notes/lanes/LANE_G_GEOMETRY.md` (G1.2, G3_Ω, §5
"the exact residue of step 0"), `notes/lanes/drafts/REFL4_WHAT_TO_PROVE_20261004.md`, framework §§318, 351, 357, 360, 368, 372, 385,
389–395, O026 (`notes/PRIZE_PROOF_O026_20260902.md`) §§115–157, NS1001/NS1003. Tags as in `AGENTS.md`; field tags `⟨any⟩` (every field
containing `μ_n`), `⟨0⟩` (characteristic zero), `⟨r⟩` (the named prime). No new mathematics except the banking of a finished
computation (§2.3). **The prize is not proved.***

## 0. Verdict in five lines

1. **The attack half is a theorem at BLS12-381**: rung `8192` is attacked, so `δ*_C ≤ 1/2 − 8193/2^{20}` (§2). Its last input, (★′), was
   computed on 2026-09-24 and is banked here (`experiments/o026tx_star_prime_certificate.py`).
2. **The safety half reduces, by proved links, to one statement (RB)** about the bad parameters that are *not* clique certificates:
   at most `2^{126.62}` of them on any line over `F_r` at rung `8193` (§3).
3. **(RB) is open.** Its known lower bound is `≈ 1.94·C_1 = 2^{124.1}` (the twisted layer of the π-pencil), so the room is about `2.5`
   bits, and the whole safety margin at the answer point is about `1.74` bits (π-pencil `3.97·C_1 = 2^{125.09}` against `2^{126.857}`).
4. (RB) splits into three lemmas (§4): a structure lemma over any field (non-clique-rich lines are carrier lines), a census lemma in
   characteristic zero (Step B), and a field lemma at the named prime ((K) / Conjecture IV / (SR)). The repository proves each of
   them on sub-classes and none in general.
5. **The repository does not contain a closing proof.** It contains the complete attack half, a complete reduction of the safety half to
   (RB), and partial results on every piece of (RB).

## 1. The theorem to prove

[ABF26] p. 5, per code (framework §393.1): for `C = RS[F_r, μ_n, N]`, `n = 2^{20}`, `N = 2^{19}` (rate `½`), `r` the BLS12-381 scalar field
order (`|F| = 2^{254.86}`), `ε* = 2^{−128}`, determine the largest `δ*_C` with `ε_mca(C, δ*_C) ≤ ε*`, and prove `ε_mca(C, δ) > ε*` for every
`δ > δ*_C`. The repository's answer: **`δ*_C = 1 − ½ − 8193/n = 0.4921865`** (`M.answer_point_corrected`, O026 §115; `M.capacity_minus_symmetry`:
`δ* = (1 − ρ) − 1/[G : H*] − 1/n` with `H* = μ_{8192}`). In rungs (`a` = agreement minus `N`): safety at `a* = 8193`, attack at `8192`.
Notation of the chain §0: hole period `M_h = 8192`, folded polygon `n' = 128`, `k' = 64`, census unit `C_1 = \binom{127}{62} = 2^{123.13}`,
budget `B = ε*|F| = 2^{126.857} = 13.28·C_1`.

## 2. The attack half — complete at BLS12-381

| step | statement | tag | source |
|---|---|---|---|
| 2.1 | **Monotonicity**: a bad parameter at rung `a` is bad at `a − 1`; `ε_mca` is non-decreasing in `δ` | `[P]⟨any⟩` | chain §0; `K.coding.one_rung_suffices` |
| 2.2 | **Exact identity**: `ε_mca(C, 1 − ρ − a/n) = \max_ℓ |\mathrm{Cert}_a(ℓ)|/|F|` | `[P]⟨any⟩` | `M.E0_mca_is_the_certificate_census` (NS1001) |
| 2.3 | **The two-term line** `(e_0, e_{4096})` at rung `8192` has the ternary certificates (unions of diameters of the `256`-gon), `γ = e_1(Y)`; the restricted family has `3^{82} = 2^{129.96}` members; no correlated agreement (degree count) | `[P]⟨any⟩` | chain T2b; O026 §§115–116, 157; `M.ca_fails_by_degree_count` |
| 2.4 | **(★′)**: the `3^{82}` certificates are pairwise distinct mod `r` (no non-zero vector of the rank-`84` lattice in the box) | `[T]⟨r⟩` | exact enumeration 2026-09-20→24, COMPLETE, 0 leaves (`notes/o026_scripts/star/RESULT_bkz60_20260924.md`, harness o026tx); independently NS1003's enumeration for the odd-complement family (`K.lattice.the_lower_half_is_proved_at_the_named_prime`, margin `2^{127.55}`) |

Hence `ε_mca(C, 1/2 − 8192/n) ≥ 2^{129.96}/2^{254.86} > 2^{−128}`, and by 2.1 every `δ > δ*_C` fails. **This half was listed as open
(PRIZE_GRAPH O4 / "rests on (★′)", the chain §5 item 4, the corpus's `Q.star_prime_ternary_lattice`) after the run had finished; it is
closed at BLS12-381.** Caveat: the enumerator's cuts are floating-point with margin `10^{-6}`; leaves are exact; no cross-check run.
*At BN254* the same statement needs its own (★′) run (same code, the BN254 lattice); §351's distinctness theorem (`p > 2^{249}`, all but
`2^{−4}` of free-row pencils) is about the rung-`8193` census, not this family.

## 3. The safety half — the proved reduction to one statement

| step | statement | tag | source |
|---|---|---|---|
| 3.1 | 2.1 and 2.2: safety at `8193` means `\#\mathrm{Bad}_{8193}(ℓ) ≤ B` for **every** line `ℓ` over `F_r` | `[P]⟨any⟩` | as above |
| 3.2 | **The clique layer is counted, for every line**: the parameters with a certificate "`k' + 1` full cliques of `μ_{8192}` and a hole" number at most `\binom{n'}{m} = \binom{128}{63} = 2^{124.15}` | `[P]⟨any⟩` | Lane G G1.2 (§5); the same count in framework §357 (comb-type bound) and §392.2 (`C(n/m, k/m + 1)`) |
| 3.3 | **What remains is (RB)** — the non-clique bad parameters of every line: `\#(\mathrm{Bad}_{8193}(ℓ) ∖ \mathrm{Bad}_{\rm cl}(ℓ)) ≤ B − 2^{124.15} = 2^{126.62}` | `[C]⟨r⟩` | Lane G §5 items (0-i), (0-ii) |

Two remarks that make (RB) concrete.
- *The margin is thin.* The known extremal line is the π-pencil, census `C_0(1 + λ_2 + …) = 3.97·C_1 = 2^{125.09}` with free base layer
  `C_0 = 2.03·C_1` (`M.answer_point_margin_pi_pencil`, orthocentre §225.10); its non-clique (twisted) layer is `≈ 1.94·C_1 = 2^{124.1}`.
  So (RB) has about `2.5` bits of room and the answer point about `1.74`; a factor `3.35` more census would refute safety at `8193`
  (`K.coding.the_live_risk_is_that_safety_at_8193_may_be_false`). The framework's "margin `≤ 3.6` bits" (§318, §372) predates this figure
  and should be read with it.
- *(RB) is a statement over `F_r` for every line*, so it must hold for lines with no structured lift (`K.coding.the_safety_half_must_be_field_free`).
  The exact-plus-accident decomposition of framework §318 applies to integer pencils only.

## 4. (RB) as three lemmas, with what the repository proves of each

### 4.1 (L1) Structure over any field — "a line rich in non-clique parameters is a carrier line" `[C]⟨any⟩`

*Statement.* There is `T_1 ≤ 2^{126.6}` such that every line over `F_r` with more than `T_1` non-clique bad parameters at rung `8193` is a
carrier line `u = c(X)U(X^{M_h})`, `w = c(X)W(X^{M_h})` (a pull-back of a horizon pencil). This is Lane G's (0-i) and the master plan's
Conjecture III ("rich lines are pull-backs").
*Proved.* G3_Ω, G4, G5 `[P]⟨any⟩` (Lane G §§1–4): many **clique** certificates force rank one, i.e. a general carrier line with an arbitrary
horizon pencil (threshold `\binom{ν}{m} − \binom{ν−2}{m}`, about `0.744` of all `m`-subsets on the full label set). Rich pencils are folds:
a degree-`M` rational function with `k` full polygon fibres has `k ≤ 14(1 − |Γ|/M)` (chain T3(e), `M.theorem_R_rich_pencils_are_folds`)
`[P]⟨0⟩`. Forced-twist results G6.6, G15.1–3, G16, G18.1 `[P]⟨any⟩`. Theorem C (one missing clique carries no new parameter) and the
spread inequality and Theorem E_k `[P]⟨any⟩` (orthocentre §§204–206).
*Missing.* The same conclusion from many **twisted** (non-clique) certificates.

### 4.2 (L2) The census in characteristic zero — Step B `[C]⟨0⟩`

*Statement.* For carrier lines defined over a number field, the non-clique parameters with an exact (characteristic-zero) certificate
number at most `(K_L − 2.03)·C_1` with `K_L·C_1 + E_F ≤ B` (chain §3, Step B and (★)/(F)).
*Proved.* (F) with equality for contracted two-term lines at every rung `M < a ≤ 2M − 1`, **including `8193`** (chain Theorem A,
`[P]⟨0⟩`); the window theorem T1; the monomial (one-class) pencils completely at rung `8193`: their strata (framework §392: levels `64`
and `128` counted, level `256` at rung three, two minors), their exact half silent below the pair threshold (framework §§383, 389, 391,
395 — in the conductor-`32` model at every window start, `u = 5` empty to conductor `128`); the inverse theorem reduced to the rank
theorem (proved for pair-free sets, §316) and a finite first-turn count per pencil (§317); (Core₂) at level `4` reduced to one step
(the block law, `REFL4_WHAT_TO_PROVE` §5–6), proved for `n_1 = 5`, and in the theorems lane's backtrack (`DRAFT_refl4_theorems_20261004.md`
Θ115, 2026-10-06) closed on infinite classes — relation-free, loose-pair and uncharged types, five points, pure hole sums — with the rest one
statement seen three ways: (α) no symmetric face resonates at an admissible configuration, (β) some `2`-adic digit is nonzero uniformly,
(γ) the `2`-adic square condition fails.
*Missing.* The census bound for general carrier lines, uniformly in the horizon pencil; known extremal `1.94·C_1` (twisted layer of the
π-pencil) against an allowance of about `11.2·C_1`.
*Conic peeling (framework §398, o026tz).* With §397's form (pierced ⟺ the pencil contains a functional supported on `S`), removing one
point projects the evaluations onto a conic: at most two `S`-dependent completions per base, over every field, accidents included
`[P]`; this bounds the twisted layer by `14.36·C_1` (average weighting) against `11.2·C_1`, and the **chord lemma** — on average at most one
polygon point on the projected line — would give `7.18·C_1`. On this layer the field half is a factor-two statement.
*Steering allowed (framework §400, o026ub; §401 parallel session; joint note `PEEL_TO_PENCIL_FREE_20261018.md`).* Peeling to 58-bases makes the induced system a degree-3 map; a pointed base carries its census on the free orbits of one involution with the record point fixed, a fibration base at most a few fibres, so the twist-weighted census through a base is a pencil-free cap and the **linear-type twisted layer is at most `9.69·C_1` (rigorous DP; Monte Carlo `8.60`) for every pencil**, census `≤ 2^{126.68}` against `2^{126.857}` at BLS12-381 `[P]+[T]`, every finite check at `r` done (framework §402: the extended fibration run at `L = 256` finds no census fibre on a rich line, non-polygon `τ`-fibres have at most `7` classes against the `20` used, all identical at a 61-bit prime). Not covered: quadratic-type layer-2 incidences (ideal nets `≈ 0.59·C_1`, the seven-lines check; charge nets `≤ 0.0074·C_1` at `r`, §402), layers `≥ 3`, (L1), (SR). At BN254 the bare-evaluation pencil alone gives `5.90·C_1 > 5.54·C_1`: the answer point there is open both ways.
*Where the twisted layer lives.* It is O026's layer 2: a pair part pierced at layer 1 with rank two, plus a reflection twist
`{x, κ/x, x', κ/x'}` of four singles — at level `256`, about `60`–`62` antipodal pairs and `2`–`4` singles (framework §389's reflection
quadruples), not the pair-poor bulk that carries the one-class field half. Its sharpest target is O026 §164's (β″):
`Σ_{S pierced at layer 1, rank 2} #{twists on R_S compatible with S} ≤ room`, with §164's Halász-type moment inequality as the proved start.
Units: `C_1 = \binom{127}{62}`, `C_0 = \binom{128}{63} = 2.0317·C_1` (the clique layer), O026's `\binom{128}{62} = 1.939·C_1`.

### 4.3 (L3) The field lemma at the named prime `[C]⟨r⟩`

*Statement.* For carrier lines over `F_r` (arbitrary horizon pencil), the non-clique bad parameters that are not exact certificates of a
characteristic-zero lift, plus all non-clique parameters of lines with no structured lift, stay within what (L2) leaves of `2^{126.62}`.
This is the chain's (K), the master plan's Conjecture IV, and framework §394's (SR) for one-class lines.
*Proved.* The norm bound and its multi-place form — no reading of coefficient norm below `r^{1/φ}` (resp. `r^{K/φ}` in `K` conjugate
places) vanishes modulo a prime above `r` (framework §368, §385; earlier `M.transfer_mass_floor`, chain (K)'s gates `249.7` on the
`128`-gon); elementary defects are units; characteristic-zero proofs transfer to all `p > P_0` with `P_0` ineffective
(`K.complexity.the_safety_half_transfers_from_characteristic_zero_but_ineffectively`); the coordinate line safe at every 256-bit prime
from rung `39 282` (BN254) / `39 088` (BLS12-381) (§385). For one-class lines the field half is exactly (SR) at levels `N ≥ 256`, one
square root per level (§394).
*Measured (framework §396, harness o026tw, 2026-10-18, conductor-`32` model of level `256`, pair-poor `13`-subsets, `20M` samples at primes of `20`–`31`
bits):* every non-zero fibre of the first window minor is below `0.06·√|Z|`, so (SR) holds there with room; the zero fibre at window
starts `s ≡ 2 mod 4` is `41·√|Z|` at every prime — an *exact* family (virtual pairing, framework §391; at the prize about `2^{243}`
configurations, density `2^{−8.8}`) that the second minor kills exactly (§395). So (SR) must be read **off the exact zero set**:
at level `256` the field content is (a) accidents of the second minor on that exact family — one equation on `≈ 2^{243}` sets, where
(SR) needs `c ≤ 4.4` — and (b) common accidents of both minors off it, `2^{−260}` in the random model.
*Correction (2026-10-20).* The one-class horizon statement above, and (H) in its §65 form, are written on the horizon **model**
minor `e₂e₃ − e₁e₄` (126-subsets of `μ_{256}`). The prize's true horizon minor is `D_n = e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}`
(framework §389 `[X]`, fold-clock §81), and at the deployed rung the statement is rung three at level 256 — two window minors on
125-subsets (`K.coding.the_deployed_answer_rung_is_rung_three_at_level_256`). The averaged theorem (§12) transfers verbatim to any
2×2 minor in the `e_j` of a 126-set (same height bound), with `Z₀` replaced by the true minor's exact-zero set; the per-prime (L3)
must be stated and counted on the true minor. The prize is not proved.
*Missing.* Any per-prime statement for general horizon pencils above the height horizon. Closed routes that must not be retried:
sign-layer anti-concentration (§394.5), moment methods beyond the square root (§394.5, `K.coding.moment_method_closed_with_an_exact_criterion`),
Fourier on the moment cube (§296), metric/SDP (§268, `K.coding.combinatorial_packing_route_is_dead`), symmetry alone (§§371, 386).

## 5. What can be closed now, by computation or bookkeeping

1. **BN254's (★′)** — the attack half at BN254 by the same enumerator on the BN254 lattice (the BLS run took about four days at five
   threads; the Hölder cut and a BKZ-60 basis brought the estimated tree from `2^{54}` to `2^{39}` nodes, `2^{41.3}` actual).
2. **O3 / TIV at BLS12-381** — "no ternary vector of weight `≤ 64` in `(r, ζ_{256} − g)`", estimated at `2^{84}` nodes on a BKZ-40 basis
   (PRIZE_GRAPH O3); the Hölder cut and a BKZ-60 basis cut (★′)'s estimate by about `2^{15}`, and the same tools have not been tried on O3.
3. **The other rates.** At level `256` the family at rung three is `\binom{256}{131} = 2^{251.6}` at rate `½` but `\binom{256}{67} = 2^{208}` at
   `¼` and `2^{144}` at `⅛`; at `1/16` the answer rung is `4097` (framework §372), rung two at level `256`, `\binom{256}{18} = 2^{91}`, inside the
   budget by counting alone; the corpus's
   `K.coding.problem_collapses_to_one_point` already found rate `½` the only hard rate (margins `2.85 / 25 / 58 / 83` bits). The per-rate
   accounting of §§392–394 has not been redone.
4. **Records.** PRIZE_GRAPH's O4 row and (★′) line, STATE.md, and the corpus (`Q.star_prime_ternary_lattice`) still list (★′) as open.
   Untracked files that banked text relies on: `experiments/o026sy_orbit_bound.py` (cited by framework §305), `experiments/o026sz_subgroup_deficit.py`
   (cited by `INDEPENDENT_FOLD_OMEGA_20261016.md`), `notes/INDEPENDENT_LUCAS_WINDOW_20261016.md`, `notes/INDEPENDENT_EQUAL_WEIGHT_20261016.md`.
   The corpus has read nothing after 2026-10-04 (868 commits); framework §385 re-derives `M.transfer_mass_floor`.
5. **BN254: an attack candidate at rung `8193` (open, not a claim).** The bare-evaluation pencil `(ev_0 + α·ev_∞, ev_y)`, `y` odd in `μ_{256}`, pierces a whole product coset with record point `y` (framework §§397, 400; joint note §4), so a carrier line realising it has census `C_0(1 + λ_2) = 2.906·C_0 = 5.903·C_1 = 2^{125.69}` (base layer free, orthocentre §225.10), above BN254's `B = 2^{125.597}` by `0.09` bits. It becomes "rung `8193` attacked at BN254" (so `δ*_C(BN254) ≤ 1/2 − 8194/n`) once (i) a carrier line realising that horizon pencil is written down, (ii) its `C_0 + λ_2C_0` certificates are shown pairwise distinct modulo `r_{BN254}` (a (★′)-type lattice statement; about `0.08` expected collisions), and (iii) `λ_2` is shown attained (rank two on the whole coset, all reflection twists distinct; checked exactly at conductor `32`). At BLS12-381 nothing changes (`5.90 < 13.28·C_1`).

## 6. Conflicts between documents that a reader of the proof will meet

- *Level and rung.* The corpus's `G.prize` / `Q.n256_decision` ("(256, ½) at rung 2 is the single undecided instance") and framework
  §340.5/§367.1 describe the rung-`8192` bracket; at the deployed rung `8193` the one-class lines descend to rung three at level `256`
  (framework §392). The corpus already flags the conflation (`Q.which_level_does_G_prize_describe`).
- *The residue at `8193`.* `K.coding.census_and_residue_land_on_one_bracket` ("the rung it cannot reach is where the residue is already
  empty") is weakened by framework §385: the one-bracket-up certificate covers the base term only; the coordinate line is certified from
  rung `39 282` (BN254).
- *The list challenge.* R536 ("MCA pays `a − 1`, the list pays `a`") was computed at the old answer point `4097`; the relation (one rung,
  `[CS25]` Thm 2) stands, the numbers need re-reading at `8193`; the interleaved list `C^{≡m}` is O6, open. *[Re-read 2026-10-20, round note §174: the safety direction stands with partner `RS[n/2−1]`; the attack direction is `[X]` at `8193` (counting threshold `4114`, the two-term bracket does not transfer); O6 closes in the prize range by projection.]* *[§175: the attack direction holds after all — product words attack the list through `8191`; R536 stands.]*
- *The formal statement.* `Proxigap/Challenges.lean` quantifies over all sufficiently large fields (field-uniform); [ABF26] states the
  challenge per code.
- *A withdrawn citation.* Framework §390.2 cites [JLR26] among the folded-RS capacity proofs; the corpus records it as withdrawn by its
  authors (`L.jlr26_withdrawn`). The mechanism §390 describes stands on [GG25] and Guruswami–Kopparty.

**The prize is not proved.** The attack half is closed at BLS12-381; the safety half is (RB), whose three lemmas are open in general.
