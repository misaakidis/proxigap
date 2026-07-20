# Draft expert letter — connected cross-orthogonality of a twisted quadratic-sum family

*Round 6 job 2. Audience: the Katz–Kowalski–Michel–Fresán circle. Target length ~1.5 pages,
self-contained. Poses the one open input (`connected_lag_parseval.md §5`). Draft for review
before sending; all "banked" claims carry corpus citations for our internal record (to be
trimmed to references in the sent version).*

---

**Subject:** A summed square-root-cancellation question for the connected 6-point correlations
of a Kummer-twisted quadratic-phase family over 𝔽_p

Dear Professors Katz, Kowalski, Michel, and Fresán,

We are working on a proximity/list-decoding question for Reed–Solomon codes on the 2-power
multiplicative domain μ_n ⊂ 𝔽_p^× (n = 2^v ≈ √p), which reduces to a sharp sixth-moment
("quadratic Vinogradov") estimate. After decomposing everything into complete twisted sums we
are left with a single analytic input that we cannot find packaged in the literature, and that
your Convolution-and-Equidistribution / sums-of-products machinery seems exactly built to
address. We would be grateful for your view on whether it is within reach.

**The family.** For a fixed generator ρ of the character group of 𝔽_p^× and k ∈ ℤ/(p−1), let
  S_k(t,u) = Σ_{a∈𝔽_p^×} ρ^k(a) e_p(t a + u a²),   (t,u) ∈ 𝔽_p².
As a function of t (with u a nonzero parameter), S_k is the trace function of the middle-extension
sheaf 𝓕_k = FT_ψ([2]_* (L_{ρ^k} ⊗ L_ψ)) on the t-line: rank 2, tame at 0, Swan_∞ = 1 (break ½),
pure of weight 1. These are the type-(2,1) hypergeometric-adjacent sheaves whose geometric
monodromy you have determined.

**What we have (banked).**
1. *Monodromy.* G°_geom(𝓕_k) = SL₂ for p > 5 (Katz–Tiep, the F(2,1,χ) family).
2. *Twist-distinctness.* 𝓕_k ≇ 𝓕_{k'} geometrically for k ≢ k' (mod p−1); in particular
   𝓕_{k+m} ≅ 𝓕_k ⊗ L_{ρ^m}, and for m = n/2 this is the quadratic twist 𝓕_k ⊗ L_λ, where
   λ = ρ^{n/2}|_{μ_n} is the order-2 character of μ_n. (We verify the two-point distinctness identity
   Σ_t S_k \overline{S_{k'}} = p·ρ^k(−1)ρ^{k'−k}(−2)·g(ρ^{k−k'}) numerically to 10⁻¹³.)
3. *Per-class bounds (FKM/GKR).* For any 3-vs-3 tensor 𝓖_J = ⊗_{i=1}^3 𝓕_{k_i} that is not
   "paired" (J' not a permutation of J), the complete correlation obeys the square-root bound
   |⟨𝓖_J, 𝓖_{J'}⟩| ≪ p^{κ−1/2} = p^{5/2}, uniformly in the twist orders — the FKM sums-of-products /
   Goursat–Kolchin–Ribet package applied per class pair.
4. *Exact two-point diagonality over the plane.* Summing over both (t,u):
   C(j,j') := (1/p²) Σ_{t,u} S_j \overline{S_{j'}} = (p−1)·δ_{j≡j'}, and (1/p²)Σ S_j S_{j'} = 0.
   So {S_k} is an orthogonal, complex-Gaussian-type system on 𝔽_p²; Wick applies to its moments.
5. *Wick closed forms.* The six-point correlator
   F(K;K') = (1/p²) Σ_{t,u} ∏_{i} S_{k_i} ∏_i \overline{S_{k'_i}}
   decomposes (moment–cumulant) as Wick_6 + Σκ₄κ₂ + κ₆ with κ₄ = −(p−1)δ_{sum}, and the Wick +
   κ₄κ₂ pieces sum *in closed form* to the exact "diagonal polynomial" (for us 42s³−135s²+124s);
   the residual is the connected 6-point cumulant κ₆.

**The object we must bound.** Our sixth moment is
  R₃ := #{a,b ∈ μ_n³ : Σa_i = Σb_i, Σa_i² = Σb_i²} = (1/d^6) Σ_{K,K' ∈ (nℤ)³} F(K;K'),
where d = (p−1)/n and the class indices run over the subgroup nℤ ⊂ ℤ/(p−1) (the characters
trivial on μ_n). The prize needs R₃ ≪ s³ at s = n ≈ √p. By (5) the diagonal (Wick) part is exact;
everything hinges on the connected cumulant. Note F(K;K') = 0 unless ΣK ≡ ΣK' (mod p−1) (scaling
invariance), so ~d⁵ class configurations contribute.

**The precise question.** Is there a *summed* square-root cancellation for the connected cumulant
over the d-scaling class lattice, at fixed "quadratic-twist lag" — i.e., for each nonempty
T ⊆ [6], writing the T-shift by n/2 (the quadratic twist L_λ):

  | Σ_{K,K' ∈ (nℤ)³, ΣK≡ΣK', non-paired}  κ₆( K ; K + (n/2)·1_T ) |  ≪  d⁴ · p^{5/2} ?

This is *one* factor of d below the triangle bound d⁵·p^{5/2} that (3) gives term-by-term. It is a
statement not about a single tensor sheaf but about the **near-orthogonality of the connected
6-point correlations across the whole family {𝓖_J} as the twist parameter ranges over ~d ≈ √p
classes** — the family size scaling with the conductor is exactly what stops us from quoting the
per-class bounds.

**Why we believe it (and why it should be your territory).** Convolution-and-Equidistribution
predicts that distinct Kummer twists 𝓖_J, 𝓖_{J'} of an SL₂-monodromy family are asymptotically
independent, so their connected correlations should carry the full Deligne weight drop; the
quadratic-twist lag L_λ is precisely a Tannakian autoequivalence of the relevant P-category.
Heuristically the connected cumulant is one weight below the diagonal, and summing ~d⁵
weight-(2κ−1) terms with independent phases should gain the missing √(d⁵/d⁴) — the single d.
What is not packaged, to our knowledge, is a large-sieve / almost-orthogonality inequality that is
**uniform as the number of twists grows with the conductor** (≈ √p classes), as opposed to the
fixed-family sums-of-products results.

**What is measured.** Exact enumeration at moderate critical primes (p up to a few hundred,
n = 16) gives: the connected cumulant κ₆ has weight 5 (|κ₆| ≈ p^{5/2}) versus the diagonal Wick
weight 6 (p³) — the predicted one-weight suppression; and the signed lattice sum of κ₆ exhibits
~30× cancellation (|Σκ₆| / Σ|κ₆| ≈ 0.03), i.e. the conjectured one-d gain is numerically present.

**What a positive answer yields.** The displayed bound gives excess(μ_n) := R₃ − (diagonal) ≪ s³,
hence R₃ ≪ s³ at s ≈ √p — the sharp quadratic Vinogradov / sixth-moment estimate on the 2-power
subgroup at critical density, which is open (Mansfield–Mudgal reach s^{4−1/9} only below √p; our
own OSV-based bounds reach only s ≥ p^{2/3}). It would settle the worst-case list-size bound for
Reed–Solomon codes on smooth multiplicative domains in the interior proximity band.

We would be very glad to know whether the summed connected estimate above looks provable by your
methods (or already implied by results we have missed), and of course to share the full reduction
and the numerical data. Thank you for your time.

With appreciation,
[names]

---

*Internal cite map (strip before sending):* 1 → `A0_is_katz_tiep_family.md`; 2 →
`a0_monodromy_family.md` inputs 2,5 + `class_shift_lag.py`; 3 → `theorem_G_tame.md`,
`prove_B2_assemble.md`; 4 → `connected_lag.py` (2-point diag 10⁻¹³); 5 →
`connected_lag_parseval.md §§1,3`; question → `connected_lag_parseval.md §5`; measured →
`connected_lag.py` (weight 5 vs 6; cancel 0.033); yield → `live_routes_B2.md`, `core_object.md`.
