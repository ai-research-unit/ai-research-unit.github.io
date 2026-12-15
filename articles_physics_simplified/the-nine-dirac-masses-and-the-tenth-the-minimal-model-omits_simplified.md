# __The Nine Dirac Masses and the Tenth the Minimal Model Omits (simplified)__

----> <a href="../articles_physics/the-nine-dirac-masses-and-the-tenth-the-minimal-model-omits.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Nine pieces of the list are mass terms, one per massive species, and the tenth candidate is excluded by a condition that is not the one usually quoted:

$$
\mathcal{L}_{\mathrm{mass},f}=-\sum_{f=1}^{9}m_f\bar{\tilde\Xi}_f\tilde\Xi_f,\qquad m_f=\frac{y_fv}{\sqrt2},
$$

nine mass pieces, and the tenth has no dimension-four ancestor.

Why the reason matters: the usual sentence is "the neutrino mass is dimension five and therefore forbidden", which is true of the *ancestor* and false of the broken-phase term — $\tfrac12m_\nu\bar\nu_{L,c}\nu_L$ has dimension three and is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, so a list built on residual symmetry alone would contain it; what excludes it is descent.

**The block.** These nine rows are the mass half of $\mathcal L_{1/2\otimes0}$ in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html); the other nine are the $h\bar ff$ pieces.

## The Load-Bearing Ideas

### 1. The nine pieces, one per species

| Species | Mass piece | Coupling |
|---|---|---|
| $u,t$ | $-m_u\bar uu-m_c\bar cc-m_t\bar tt$ | $m_f=y_fv/\sqrt2$ |
| $d,s,b$ | the same for the down type | the same |
| $e,\mu,\tau$ | the same for the charged leptons | the same |

They come from the Yukawa terms $-\bar QHY_dd-\bar Q\tilde HY_uu-\bar LHY_ee+\mathrm{h.c.}$, which become at $H=(0,v/\sqrt2)$

$$
-\bar d_L\frac{vY_d}{\sqrt2}d_R-\bar u_L\frac{vY_u}{\sqrt2}u_R-\bar e_L\frac{vY_e}{\sqrt2}e_R+\mathrm{h.c.},
$$

with $Y_d,Y_u,Y_e$ the Yukawa matrices and $v$ the vacuum value; a bi-unitary rotation of each pair of chiral fields brings each matrix to a diagonal with real non-negative entries, and the entries are the nine masses.

Nine and not eighteen because each matrix is diagonalised by two unitary rotations, one on the left-handed field and one on the right-handed one, and the singular values are real: the eighteen real numbers of a complex $3\times3$ matrix become nine masses plus rotation angles, and the angles are absorbed into the definition of the mass-basis fields — what survives as physical mixing is the mismatch between the up-type and down-type rotations. The masses are positive because a singular value is non-negative by construction, and a negative sign can be removed by a chiral rotation of the field, which is one of the rotations already spent — so there is no physical sign.

### 2. The tenth candidate: two terms, two different failures

The Dirac term $y_\nu\bar L\tilde H\nu_R$ requires a right-handed neutrino and the content has none, so the term is not written — an exclusion by content, and a modelling choice in the minimal model. The Majorana term $\tfrac12m_\nu\bar\nu_{L,c}\nu_L$ requires no new field, carries zero colour and zero electric charge, and has dimension three: it passes every test of the residual criterion.

| Test | Dirac candidate | Majorana candidate |
|---|---|---|
| residual invariance | passes, if $\nu_R$ exists | passes |
| dimension at most four | passes | passes |
| built from the content | fails, no $\nu_R$ | passes |
| descent from a dimension-four invariant | fails | fails |

The test that excludes the Majorana term is descent, and its only ancestor is the Weinberg operator

$$
\frac{c_{ab}}{\Lambda}\bigl(L_{L,a}^Ti\tau_2H\bigr)\bigl(L_{L,b}^Ti\tau_2H\bigr),
$$

whose field content has dimension five — two lepton doublets and two scalars give $2\times\tfrac32+2\times1=5$, and one power of a scale $\Lambda$ makes the operator dimension four. There is no dimension-four invariant of the unbroken group that produces a neutrino mass, so the broken list has no such row.

What the exclusion does not say: that neutrinos are massless. It says the minimal renormalisable content has no operator for the mass, and the measured mass is evidence for content or operators beyond it.

### 3. What the tenth would cost: three routes, three prices

A right-handed neutrino per generation: three kinetic pieces, three Dirac mass pieces and three Higgs–fermion pieces, plus a leptonic mixing matrix with its own parameters — the piece count rises by nine and the parameter count by thirteen or more. The Weinberg operator alone: no new piece in the broken list, one new mass matrix, and a non-renormalisable ancestor — the piece count is unchanged and the theory is no longer renormalisable. A triplet scalar: new scalar pieces, a new gauge multiplet's worth of couplings, and a tree-level contribution to the $\rho$ parameter.

Why the price is quoted here and not paid: the category is the list of the minimal model, and the minimal model is the one whose pieces number forty-seven — a category that quietly added a right-handed neutrino would have a different count under the same name.

## Five-Sentence Summary

1. Nine mass pieces, one per massive species, carry $m_f=y_fv/\sqrt2$ from the Yukawa terms evaluated at the vacuum and diagonalised by bi-unitary rotations.
2. Nine and not eighteen because the singular values of each complex $3\times3$ matrix are nine real non-negative numbers, the angles being absorbed into the mass basis.
3. The Dirac neutrino mass fails by content, since there is no right-handed neutrino, while the Majorana mass passes residual invariance, dimension and content.
4. What kills the Majorana term is descent: its only ancestor is the dimension-five Weinberg operator, whose content gives $2\times\tfrac32+2\times1=5$.
5. The exclusion does not say neutrinos are massless — it says the minimal content has no operator for the mass, and each of the three extensions has a stated price.

## One-Sentence Version

Nine masses arise as the singular values of the three Yukawa matrices at the vacuum, and the tenth is absent not because a dimension-three Majorana term breaks residual symmetry but because it has no dimension-four ancestor.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, and the cross-references to the Yukawa-sector, broken-phase-content, anomaly and see-saw articles.

Kept: the claim with both boxed displays; the correction of the usual dimension-five sentence; the standing; the three-row species table; the Yukawa expansion at the vacuum in full; the bi-unitary diagonalisation; the nine-not-eighteen argument with the eighteen real numbers; the positivity argument; both tenth-candidate terms with their separate failures; the full four-row test table; the Weinberg operator display; the $2\times\tfrac32+2\times1=5$ count and the $\Lambda$ power; the no-ancestor conclusion; the not-massless caution with the evidence reading; all three extension routes with their prices including the nine pieces and thirteen parameters, the non-renormalisable ancestor and the $\rho$ contribution; and the reason the price is quoted rather than paid.
