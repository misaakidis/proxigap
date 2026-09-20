# HANDOFF — 2026-09-20, fourth part (orthocentre note §225–§240: the contradiction argument, (Match), and (Rank-core) ↔ (K))

*Supersedes `notes/HANDOFF_20260920_LANES.md` for everything after §224 (that file still indexes §205–§224, the lanes and the
(★′) run; read it second). All committed locally; **nothing pushed**. Tags as in `AGENTS.md`; field tags `⟨any⟩ ⟨0⟩ ⟨r⟩`.*

**The prize is not proved.** Open: **(Rank-core)** (one relation short, in one branch), **(D′₂-dom′)**, the **(Inv) residue**
(165 pairings), **(K)** — now named — and **(★′)** (running).

## 0. Read first

1. **§236** — the proof by contradiction end to end: seven steps, five proved, and the exact sentence where it halts.
2. **§235** — the elementary picture (exponents in binary; the fold peels the top bit; agreement comes in orbit-sized quanta plus
   holes; hence `a^* = \lvert H^*\rvert + 1`). **§237** (the tiling *is* the rigidity; where the places touch), **§239** (the whole
   is divided only by `2`; larger primes act as symmetry, threshold, arity), **§234** (`δ^* ≤ (1−ρ) − 3/n` for every budget).
3. **§240** — (Rank-core) and (K) factored; **§238** — the minor criterion `[X]`, the Fitting gap, the relation count.
4. **§232–§233** — (Match) and its `[T]` verification; the rigidity and the duality named.
5. The lane files `notes/lanes/*.md` (state blocks first) and `notes/lanes/README.md` (the gate, the round log).

## 1. The state of the argument (§236's steps)

| step | status |
|---|---|
| 1–4: one certificate per parameter; the periodic layer is `≤ \binom{n'}{k'+1}` **for every line**; contraction and padding are lossless; what a core must satisfy | **`[P]`**, no hypothesis on the line |
| 5: **(Rank-core)** | **`[C]`** — deficiency *measured*: at the first period the family has **4** free dimensions modulo the global rotation, **4** relations kill it, §224.4 guarantees **3** in general and **6** when pair-free. `[T]` **the pair-free branch does NOT close by counting** (`experiments/ns1009_pairfree_branch.py`, exact): the `490` relation vectors fall into `200` projective classes in the `4`-dimensional quotient, and **one hyperplane — normal `(1,−3,1,−3)` — carries `55` of them**, so six relations need not span. *Independence, not counting, is the obstruction — as Lane I warned.* The `p_a = 1` branch is short by exactly one relation |
| 6: (D′₂-dom′) | `e^* ≥ 4` closes with the direction lemma; `e^* = 2` is the hub count, **now a theorem**; the bridge is `[C]` |
| 7: Step B → (Step B-2) → **(Inv)** | (Inv) is a finite conductor-free matching; `[T]`: of `10395` pairings, `10011` cheap and `6690` of maximal rank, **residue 165** |

**Conditional, and it must be said:** O026 §170 marks its own `ℂ`-rigidity step *"stated, not proved here"* and records `≥4`-incidence
accidents — **which is exactly (Inv)**, so the conditional changes species rather than disappearing.

## 2. The keystone, and its measured fence

**(Match)** (§232): `N` points, a **fixed conductor-free** integer matrix `A`, signs `ε`; `Σ_kε_kζ^{⟨A_k,b⟩} = 0` **iff** a
fixed-point-free involution `π` satisfies `⟨A_k−A_{π(k)},b⟩ ≡ (n/2)[ε_k = ε_{π(k)}]`. Solutions are cosets of `\ker L_π` for fixed
`L_π`; Hadamard gives a conductor-free stabilisation threshold, and the rank dichotomy is sporadic (`ρ ≥ N`) versus a family.
Effective **because at `p = 2` there are no non-degenerate vanishing subsums of length `> 2`** — the partition combinatorics of
Laurent's theorem collapses to a matching. *Attribution corrected twice:* the structural statement is **Rédei–de Bruijn–Schoenberg**,
not Lam–Leung (whose Remark 5.3 declines it); `ρ_π ≤ \min(K/2, N)`.
**Fence:** it does not prove the surviving lists are the degenerate ones — a finite rank computation, done for (Inv) only.

## 3. (Rank-core) ↔ (K), settled as a map (§240)

- **Factorisation:** (Rank-core)`_r ⟺` (Rank-core)`_0` on the stratum **and** no alias cores. **(Rank-core) is rigidity in `ℤ[ζ]`;
  (K) is its survival at one prime.** The seam is (Match): the alias term is literally the **second summand of (Match)`_r`**.
- **Why nothing transfers:** at `r ≡ 1 \bmod n`, `X^n−1` splits completely, the relation corank falls from `n/2` to `1`, and
  **(Match) has no content over `𝔽_r`**. Ring-theoretically: `2` is totally ramified and **its ramification filtration is the fold
  tower** (this is what "depth `=` fold" proves), while at `r` the uniformiser is a **unit** — no valuation to induct on.
  **Rigidity versus threshold is Galois versus height**, and the condition causing it, `n ∣ r−1`, **is the smoothness condition**.
- **(K) has a name `[S]`:** *"a **uniform effective Tate–Voloch** bound for `𝔾_m^N` over the family of certificate schemes"* —
  torsion points lie **on** the variety (Manin–Mumford, i.e. (Rank-core)) or are `p`-adically **far** from it (Tate–Voloch, a
  **theorem for tori**, but **ineffective**; Scanlon for semi-abelian). Missing: effectivity at a named prime, uniformity over the
  family — the same quantifier gap as NS1001 §9's ineffective `P_0`, reached geometrically.
- **(K) is a dimension statement, not a counting one:** a finite fibre of degree `D` gives `≤ D` points over `𝔽_r` uniformly by
  Bézout; positive dimension gives `≈ r^d` by Lang–Weil; **no intermediate regime**. So (GR_r) should read *"no vertical component
  of positive dimension"*, and (K) is a **switch**, not a correction.
- **The gate, adjudicated:** `\lvert N(α)\rvert ≤ μ(α)^{φ(h)/2}`, so a non-zero `α ∈ 𝔓` needs `μ ≥ q^{2\lvert J\rvert/φ(h)}`. The
  triangle-inequality form `K^{φ(h)}` is a **square too weak**. *(Instantiation: a twelve-term relation at conductor `2n'`
  transfers with `≈ 25` bits to spare; twenty terms fails by `≈ 22`.)*
- **The gate table, redone** (Lane A, A18; its earlier table was the triangle-inequality form and is `[X]`): critical mass
  `μ^*(h) = r^{2/φ(h)}` — *(instantiation: `15.80` at `h = 256`, `249.3` at `128`, `1.0007` at `h = n`, so nothing transfers at
  the bottom of the tower)*. **(Inv)** (`μ = 12`) transfers with `25.4` bits spare; the **`e_4` half of the two-hub question**
  (`μ = 10`) transfers with `42.2`; the `e_2` half (`μ = 20`) fails by `21.7`; hub multiplicity fails by `59`; (Rank₂-flat), at
  conductor `n`, fails hugely. **Two consequences:** *(i)* since (Inv) transfers, **Lane G's layer-2 residue is
  characteristic-zero after all** and the `≥4`-incidence accident term is *not* automatically (K); *(ii)* the two-hub question
  **splits**, so the move is to run the hub argument on **`e_4` alone** — if `e_4(F') = e_4(F)` by itself forces degeneracy, the
  whole question transfers. The gate is also **not tight**: it permits `μ ≥ 2` at conductor `n`, while length-two aliases are
  impossible because `N(ζ^a − ζ^b)` is a power of `2` and never divisible by odd `r`.
- **`[S]`/`[D]` The one literature item that would supersede all of this**: Dvornicich–Zannier, *Archiv der Math.* **79** (2002),
  the Conway–Jones inequality modulo a prime. Conway–Jones reads `Σ_{p∣N}(p−2) ≤ k−2`, vacuous at `N = 2^m`; modulo `ℓ` the new
  minimal relation is `ℓ·ζ ≡ 0`, of length `ℓ`, so the natural modular form adjoins `ℓ` to the prime divisors and gives **`k ≥ ℓ`
  at `N = 2^m`**. If that is the statement, **no vanishing sum of fewer than `r` `2`-power roots of unity is `≡ 0 mod 𝔓`, every
  bounded-length (Match) instance transfers, and the mass gate is unnecessary.** It passes two consistency checks. The precise
  question is whether the inequality is length-versus-`\{p ∣ N\} ∪ \{ℓ\}` (decisive) or length-versus-`\{p ∣ N\}` only (vacuous).
  **Paywalled; not obtained.** A MathSciNet review or a library copy settles it in one line, and it is the single highest-value
  unresolved item in the safety half.
- **Two lanes closed (Inv) over `𝔽_r`** (parity split halves the conductor, squaring the floor; merges capped at `3`) **subject to
  one normalisation check now with Lane C** — if it stands, that is the **first closed instance of (K)**.

## 4. Retracted this part (all marked at source)

§222.1's degree count (`x·(\deg ≤ 2m−2)`); "R^rel applies to virtual cliques" (they are **partial** fibres); §224.4's "five
unordered relations" (**three**, six if pair-free) and its missing **depth-1** hypothesis; §224.2's missing `n = 2^m`; §224.3's
regime; §221.4's "every conjugate vacuous" and two characteristic-`2` slips; `⟨2⟩` is not a field tag; **§221.3's minor criterion is
unsatisfiable on cores** (every `j×j` minor has `v_u ≥ j−1`; a core has `p ≥ 4`) — the surviving invariant is the **Fitting gap**
`d_p = v_u(D_p) − v_u(D_{p−1})`, needing an **upper** bound on `v_u(D_p)`; the arc law has **no lift** (by aliasing it *is* the
flatness relations); gluing is dead (twist flats are pairwise transverse); the census (**`π`-pencil, not five-set, is extremal**:
`≈ 3.97\,C_1`, margin `3.35×`, and O026 §167(b) is **correctly scoped** — the unscoped line is §164's summary).

## 5. Next moves

1. **The degenerate hyperplane.** `ns1009` has answered the counting question negatively, so the pair-free branch now needs one of: *(a)* a proof that no configuration can have **all** its guaranteed relations inside the `(1,−3,1,−3)` hyperplane (the relations that hold are determined by the configuration, so this is a real further constraint and is **not** settled by the computation); or *(b)* an extra mechanism excluding exactly those `55` classes. Then the `p_a = 1` branch — one relation, sought in Lane A's two untapped
   full-strength sources (the remaining flatness identities; §224.2 at non-zero lag).
2. **The Fitting gap**: an upper bound on `v_u(D_p)`.
3. **The (Inv) residue**: classify the 165 pairings by hand.
4. **(D′₂-dom′)**: the `e^* = 2` half through the **window** rather than hubs (a coarse comb line has `e₂ ≤ 4`, with `e₂ = 2` iff
   the carrier sits in one half-window — where the window condition bites hardest).
5. On request: an **effective Tate–Voloch for tori** (Lane I is looking); the (★′) cross-check when the run completes.

## 6. Agents and machinery

Six standing agents, reused via `SendMessage`, never respawned; each writes only to its lane file and never commits. The **gate**
(scout's fold test twice → reviewer → commit) is in `notes/lanes/README.md` with the header contract. Harnesses:
`experiments/ns1007_match_inv.py` (the (Inv) exhaustion, `[T]`), `experiments/ns1008_relation_count.py`,
`experiments/ns1009_pairfree_branch.py`. The **(★′) enumeration** runs in `notes/o026_scripts/star/` (resume with `star_run.sh`;
stop with `pkill -TERM -x star_count`); at this checkpoint ~423 of 145534 jobs, **no vector has reached a leaf**.
