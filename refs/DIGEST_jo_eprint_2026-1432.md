# DIGEST — S. Jo, *Reed–Solomon Mutual Correlated Agreement Beyond the Johnson Radius*,
# Cryptology ePrint **2026/1432**

Local: `refs/jo_eprint_2026-1432.pdf` (18 pp., July 2026, Georgia Institute of Technology).
Read in full, all 18 pages. Numbering below is the paper's. **This is the first published
deterministic MCA bound strictly *beyond* the exact Johnson boundary**, and its §5.4 states the
open problem the program's coset-agreement route is aimed at.

---

> **Complete list of numbered items** (checked against the PDF): §1 **Theorem 1.1** (informal),
> eqs (1)–(2); §2 eqs (3)–(5), **Definition 2.1**, **Lemma 2.2**, eqs (6)–(9), **Theorem 2.3**;
> §3 eq (10), **Lemma 3.1**, **Theorem 3.2** + eqs (11)–(12), eq (13), **Corollary 3.3** +
> eqs (14)–(15), **Theorem 3.4** + eqs (16)–(20), **Remark 3.5**; §4 eq (21), **Lemma 4.1**,
> **Theorem 4.2** + eqs (22)–(25), eqs (26)–(28), **Theorem 4.3** + eqs (29)–(30),
> **Proposition 4.4**, **Corollary 4.5** + eq (31), eq (32); §5 eq (33), **Theorem 5.1** +
> eqs (34)–(36) + **Table 1**, **Theorem 5.2** + eq (37) + **Table 2**, **Proposition 5.3**,
> §5.4; **Appendix A Corollary A.1** + eqs (38)–(39); **Appendix B** + **Table 3** + eqs (40)–(41).
> Every one is covered below.

## 1. What it proves

**Theorem 1.1 / Theorem 3.4 (main).** Fix `r ≥ 2`, `h ≥ 1`. For all large `K`, any `L ⊆ 𝔽` of size
`n = rK`, `C = RS_{<K}(𝔽,L)`, and the `h`th integer budget strictly above exact Johnson
`E_{r,h} := ⌊E_J(n,K)⌋ + h`:

> **`B_C(E_{r,h}) ≤ A_{r,h}·K⁶`**, hence `ε_mca(C,E) = O_{r,h}(K⁶/q)`.

Uniform over the field **and the evaluation set** — arbitrary `L`, not just smooth. The
relative-radius gain is `O(1/n)`.

Two independent engines, for different regimes:

**(a) Agreement-set shortening (§3) — the near-Johnson engine.**
- `E_J(n,K) := n − √(n(K−1))` (eq 4), `T := n − E`, `δ_J := 1 − √((K−1)/n)` (eq 3). Note this is
  the **exact** MDS Johnson boundary, *not* the asymptotic `1−√ρ`; at small `K` they differ a lot.
- **Lemma 2.2 (direction criterion).** If `u_z|_A ∈ C|_A` then `(u₀,u₁)|_A ∉ (C|_A)²` ⟺
  `u₁|_A ∉ C|_A`; and for MDS every bad witness has `|A| ≥ K+1`.
- The shortening map (eq 10): `Q_S(w)(x) := (w(x) − I_S(w)(x))/P_S(x)` for `x ∈ L∖S`, `P_S` the
  vanishing polynomial of `S`, `I_S` the degree-`<t` interpolant. Linear; sends `RS_{<K}` to
  `RS_{<K−t}`. **The punctured domain need not remain smooth** — Theorem 2.3 holds for arbitrary
  evaluation sets, which is why that costs nothing.
- **Lemma 3.1 (badness is preserved).** If `z` is bad witnessed by `A`, and `S ⊆ A` with
  `|S| = t < K` and `t ≤ T`, then `z` is bad at the same `E` for `C_S = RS_{<K−t}(𝔽, L∖S)` on the
  shortened line `Q_S(u₀) + zQ_S(u₁)`.
- **Theorem 3.2 (transfer)** eqs (11)–(12): `B_C(u₀,u₁;E)·C(T,t) ≤ Σ_{|S|=t} B_{C_S}(E)`, hence
  > **`B_C(E) ≤ [C(n,t)/C(T,t)]·max_{|S|=t} B_{C_S}(E)`.**
  > *Jo's gloss:* "The factor `C(n,t)/C(T,t)` is the price of not knowing which coordinates occur
  > in a bad witness. When `t` is fixed and `T` is a constant fraction of `n`, this factor is
  > bounded independently of the block length."
- **Eq (13) — the load-bearing identity.** `T_t² − N d_t = T² − nd + t(n + d − 2T)`.
  *"The fact that this expression is linear in `t` is what makes a fixed amount of shortening
  useful."* Beyond Johnson `n + d − 2T > 0`, so each shortened coordinate buys surplus linearly.
- **Corollary 3.3.** If `0 ≤ t ≤ min{T, K−2}` and `(T−t)² > (n−t)(K−1−t)`, then
  `B_C(E) ≤ [C(n,t)/C(T,t)]·J(n−t, K−1−t, E)`.
- **Theorem 2.3 (input, = BCHKS Thm 4.6 for a line).** For `C = RS_{<d+1}(𝔽_q,L)` of length `N`,
  if `(N−E)² > Nd` then `B_C(E) ≤ J(N,d,E)` with (eqs 6–7)
  `m_B = max(⌈√ρ/η⌉, 3)`, `x_B = m_B + ½`, `ρ = d/N`, `γ = E/N`, `η = 1−√ρ−γ`, and
  `J = ((2x_B⁵ + 3x_Bγρ)/(3ρ^{3/2}))N + x_B/√ρ = O(Nη^{−5})`.
- **Theorem 3.4** sets `t_{r,h} := ⌊2h√r/(√r−1)²⌋ + 1` (eq 16) and shows `η_t = Ω_{r,h}(K^{−1})`
  (eq 20), giving `J = O_{r,h}(K⁶)` with `C(n,t)/C(T,t) = O_{r,h}(1)`.
- **Remark 3.5.** Sufficient shortening lengths for the first budget at rates `1/2, 1/4, 1/8, 1/16`
  are **17, 5, 2, 1**; larger fixed `t` improves constants while preserving the `K⁶` exponent.

**(b) MDS circuit incidences (§4) — the small-agreement / endpoint engine.**
- **Lemma 4.1 (rejecting-test abundance), sharp.** For `[m,K]` MDS `C|_S` and `w ∉ C|_S`, every
  `a ∈ [K+1, m]` has `|𝓡_a(w;S)| ≥ C(m−1, a−1)` rejecting `a`-subsets. Proof by strong induction
  on `m`; sharpness from `w = c + e_x`.
- **Theorem 4.2 (circuit-incidence bound)** eq (22): with `T_eff := max{T, K+1}`,
  `B_C(E) ≤ min_{K+1≤a≤T_eff} ⌊C(n,a)/C(T_eff−1, a−1)⌋`; in particular `B_C(E) ≤ ⌊M/C(T_eff−1,K)⌋ ≤ M`
  with `M := C(n,K+1)` (eq 23). Key ownership fact: *a fixed `A` is charged to at most one
  parameter.*
- **Theorem 4.3 (exact at the endpoint).** For `T ≤ K+1`: `⌈Mq/(q+M−1)⌉ ≤ B_C(E) ≤ min{M,q}`, and
  **if `q > C(M,2)` then `B_C(E) = M` exactly and `ε_mca = M/q`** — matching construction from
  divided differences `λ_R` (eqs 26–28) with the RS monomial direction `g = (α^K)`.
  **Proposition 4.4** extends exactness to any MDS code over large fields.
- **Corollary 4.5 (adjacent-budget threshold).** With `U := ⌊M/(K+1)⌋`, if `q > C(M,2)` and
  `2^λ U ≤ q < 2^λ M`, then `ε_mca ≤ 2^{−λ} ⟺ E ≤ n−K−2`; so `E*_λ = n−K−2`,
  `sup{δ : ε_mca ≤ 2^{−λ}} = (n−K−1)/n`, **and the real endpoint is not attained**.
- **Eq (32)** combines both bounds as a min.

## 2. The concrete certificates (§5) — all banked

**Theorem 5.1 + Table 1.** Common field `Q := (2^128−255)2^128 + 1 = 2^256 − 255·2^128 + 1`
(eq 33), `Q < 2^256`, `v₂(Q−1) = 128`, Proth-certified. `K = 2^18` fixed, `n = rK`, `L = H_n`
smooth. First integer budget beyond exact Johnson meets `ε_mca < 2^{−128}` **at all four prize
rates**, and the second budget also at rate 1/8:

| rate | budget | `n` | `E` | `t` | `log₂B_C(E) <` | `s_C(E) >` |
|---|---|---|---|---|---|---|
| 1/2 | first | 2^19 | 153,562 | 29 | 127.950275 | 128.049725 |
| 1/4 | first | 2^20 | 524,290 | 11 | 124.377940 | 131.622060 |
| 1/8 | first | 2^21 | 1,355,699 | 6 | 124.091663 | 131.908337 |
| 1/8 | second | 2^21 | 1,355,700 | 8 | 126.631006 | 129.368994 |
| 1/16 | first | 2^22 | 3,145,731 | 5 | 126.367700 | 129.632300 |

**Theorem 5.2 + Table 2 (exact length-64 crossings).** Four Proth primes; `ε_mca ≤ 2^{−128} ⟺
0 ≤ δ < E_bad/64`, with `E_safe` the largest safe integer budget and `E_bad = E_safe+1` unsafe:

| rate | `K` | `q_K` bits | `E_J^in` | `E_safe` | `E_bad` | steps beyond Johnson | security safe/bad |
|---|---|---|---|---|---|---|---|
| 1/2 | 32 | 186 | 19 | 30 | 31 | 11 | 130.420 / 125.376 |
| 1/4 | 16 | 177 | 33 | 46 | 47 | 13 | 130.795 / 126.707 |
| 1/8 | 8 | 161 | 42 | 54 | 55 | 12 | 129.489 / 126.319 |
| 1/16 | 4 | 150 | 50 | 58 | 59 | 8 | 129.460 / 127.138 |

These use the **circuit** bound plus the matching RS endpoint construction (a *finite-`n`* effect —
11–13 integer steps past Johnson at `n = 64`, **not** a constant-width asymptotic).

**Proposition 5.3 + §5.4 — a caveat aimed at the Challenge itself.** Since
`ε_mca(C,E) ≤ C(n,K+1)/q` always, if `C(n,K+1) ≤ q2^{−λ}` then *every* radius is trivially safe:
for `Q` as above, `n = 128`, `K ∈ {64,32,16,8}`, `ε_mca < 2^{−128}` for **every** `δ ∈ [0,1]`.
> *"A challenge instance intended to have a nontrivial threshold must rule out this regime, or
> otherwise constrain the relation among `n`, `K`, and `log q`."*

Also §5.4: *"MCA is only one term in proof-system soundness. Interleaved list size, sampling
error, alphabet size, and commitment costs remain separate. The statements here are
coding-theoretic certificates, not complete protocol parameter sets."*

**Appendix A, Corollary A.1.** Rate 1/4 optimized fixed shortening: `|L| = 4m`, first budget
`E = 2m+2`, eq (39) `(T−t)² − (4m−t)(m−1−t) = (t−4)m + 3t + 4`, so `η_t = (t−4)/(16m) + O(m^{−2})`
and `m_B = 8m/(t−4) + O(1)`; leading constant `(2^{t+21}/(3(t−4)⁵) + o(1))m⁶`, whose consecutive
ratio `2((t−4)/(t−3))⁵` crosses 1 between `t = 10` and `t = 11` — **`t = 11` uniquely minimizes**.

**Appendix B + Table 3.** Proth witnesses (`w = 3,5,11,3,3`); eq (40) certifies `m_B` by integer
inequalities; eq (41) rationalizes `J`. Source package `verify_mca_certificates.py` (stdlib only).

## 3. The open problem — verbatim, §5.4

> *"The main unresolved problem is asymptotic: obtain a positive constant relative improvement
> beyond Johnson for Reed–Solomon codes on a prescribed smooth subgroup while keeping the
> bad-parameter count sufficiently small. Shortening `Θ(n)` coordinates incurs an exponential
> transfer factor in general, whereas fixed shortening moves the relative radius by only `O(1/n)`.
> **Progress therefore requires new structural information about agreement sets on smooth
> domains.**"*

Jo also records (§1.2) that GG25/GGSW26 *"do not apply to a prescribed smooth multiplicative
subgroup"* and that CS25/KKH26 obstruct up-to-capacity statements *"including for smooth
prime-field families."*

## 4. What it does **not** contain

No `char0(M)`, no accident primes, no `δ_comb`, no averaging over the prime `p`, no list-decoding
claim, no end-to-end protocol security. Crucially for the program: **shortening destroys the
subgroup** (`μ_n` minus `t` arbitrary points is not a coset of anything), so as written it cannot
be composed with the fold tower or with norm-rigidity arguments.

## 5. Interfaces to the program

- **Verified against our machinery.** Our implementation of eqs (6)–(7) and Cor 3.3 reproduces
  **all five rows of Table 1**: `log₂B` to `10⁻⁶` and all five `m_B` values exactly
  (427,898 / 299,571 / 268,638 / 252,017 / 226,714). Data:
  `notes/data_jo_table1_check.txt`, script inline. Anything we build on Cor 3.3 rests on
  machinery checked against his certified rational arithmetic.
- **The one modification we make** (`notes/COSET_SHORTENING_THEOREM_20260814.md`): restrict the
  shortening family in Thm 3.2 from *all* `t`-subsets to *unions of `s` blocks* (fibres of
  `μ_n → μ_{n/g}`). The transfer factor becomes `C(c,s)/min_z C(F_z,s)` — **independent of `n`** —
  which is exactly the "in general" that §5.4's barrier assumes away. Eq (13)'s linearity then
  converts `t = Θ(n)` into a constant relative gain. The needed hypothesis is block structure of
  agreement sets: precisely the "new structural information" Jo names.
- **Convention warning for comparisons.** Jo fixes `K = 2^18` and takes `n = rK` (so
  `n = 2^19…2^22`); the program fixes `n = 2^20` and takes `K = n/r`. Both are legal prize
  instances (`K ≤ 2^40`), but Table 1's numbers are **not** directly comparable to ours — our
  "Jo unconditional" rows are his *method* at the program's cell.
- **Exact vs asymptotic Johnson.** Jo is scrupulous that `E_J = n − √(n(K−1))` (MDS-exact); the
  asymptotic `1−√ρ` differs materially at small `K`. This corrects loose usage in our earlier
  notes, where a `k=2, n=16` cell was labelled "beyond Johnson" using `1−√ρ = 0.646` when the
  exact boundary is `1 − √(1/16) = 0.75`.

## 6. References worth chasing (from Jo's bibliography)

- **[Cho26] P. Chojecki, *Universal field-size caps and a two-sided sandwich for mutual correlated
  agreement on smooth Reed–Solomon domains*, working manuscript v12, July 2026** (GitHub link in
  the PDF). **Highest priority for us**: "two-sided sandwich" + "smooth RS domains" is the prize's
  own shape, and Jo credits it (§1.2) with the same fixed-support ownership fact he uses. Not yet
  in `refs/`.
- **[Jo26] ePrint 2026/891**, same author — interleaving stability for MCA; this is the `[Jo26]`
  behind `LANDING.md`'s Theorem 4.7 (interleaving is free for MCA).
- **[GGSW26] arXiv 2607.08516** — already local (`refs/DIGEST_ggsw26_2607.08516.md`).
- **[DMP21]** Davydov–Marcugini–Pambianco, weight distribution of MDS-code cosets — Jo notes
  Lemma 4.1 is related; relevant to the program's type/coset counting.
