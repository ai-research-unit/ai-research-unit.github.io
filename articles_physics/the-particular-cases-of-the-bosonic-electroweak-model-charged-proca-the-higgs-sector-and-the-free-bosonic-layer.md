# __The Particular Cases of the Bosonic Electroweak Model: Charged Proca, the Higgs Sector and the Free Bosonic Layer__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-particular-cases-of-the-bosonic-electroweak-model-charged-proca-the-higgs-sector-and-the-free-bosonic-layer_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The bosonic electroweak model has three particular cases in this corpus: the charged Proca case, which deletes the $Z$, the scalar doublet and the Higgs and keeps $W_{\pm}$ coupled to the photon; the Higgs sector, which keeps one real scalar with no gauge fields; and the free bosonic layer, which keeps free Maxwell, Proca ($W_{\pm},Z$) and Klein–Gordon fields with no interactions. The cases are obtained by deleting rows of the four-parameter bosonic density; they do not add spin-half or colour fields.

**The answer.**

| Case | Fields kept | Fields deleted | Parameters | Complete quantum theory? |
|---|---|---|---|---:|---|
| Bosonic electroweak | $W_{1},W_{2},W_{3},B$; doublet | none | $4$ | yes |
| Charged Proca | $W_{\pm},A$ | $Z$, doublet, Higgs, Goldstones | $2$ | no (cutoff $\Lambda\lesssim M_W$) |
| Higgs sector | one real $h$ | all gauge fields, Goldstones | $2$ | yes |
| Free bosonic layer | Maxwell $A$, Proca $W_{\pm}$ and $Z$, Klein–Gordon $h$ | all interactions | $3$ masses | yes (free) |

The parent bosonic model has $g$, $g_{\mathrm Y}$, $v$ and $m_h$ (or $e$, $\theta_W$, $v$ and $m_h$). The cases delete the corresponding coupling or scalar rows.

## The Charged Proca Case

The charged Proca case keeps the massive charged vector pair $W_{\pm}$ coupled to the electromagnetic field $A$ and deletes the neutral $Z$ and the scalar doublet:

$$
\mathcal L_{\mathrm{Proca}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
+ieA_{\imath}\bigl(W_{+,\jmath} W_{-,\jmath\imath}-W_{-,\jmath} W_{+,\jmath\imath}\bigr)+\cdots
$$

with the $AWW$ and $AAWW$ terms from minimal coupling. It has two parameters, $e$ and $M_W$. The mass term breaks the would-be gauge invariance explicitly, the longitudinal mode has no Goldstone or Higgs partner, and unitarity fails above $M_W$; the case is an effective theory with cutoff $\Lambda\lesssim M_W$. There is no $Z$, no neutral current, no scalar, no colour and no spin-half field.

## The Higgs Sector

The Higgs sector keeps one real scalar and deletes all gauge fields and Goldstones:

$$
\mathcal L_{\mathrm{Higgs}}
=\frac12\partial_{\imath} h\,\partial_{\imath} h
-\frac12m_h^2h^2-\frac{m_h^2}{2v}h^3-\frac{m_h^2}{8v^2}h^4 .
$$

Its parameters are $m_h$ and $v$ (or $m_h$ and $\lambda=m_h^2/(2v^2)$). It is the single real scalar with a quartic potential, renormalisable and stable for $\lambda>0$. There are no gauge connections, no Goldstones, no spin-half fields and no colour.

## The Free Bosonic Layer

The free bosonic layer keeps the free kinetic and mass terms of the three bosonic types:

$$
\mathcal L_{\mathrm{free}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
-\frac14Z_{\imath\jmath}Z_{\imath\jmath}
+\frac12M_Z^2Z_{\imath} Z_{\imath}
+\frac12\partial_{\imath} h\,\partial_{\imath} h-\frac12m_h^2h^2 .
$$

All interactions are deleted: no gauge coupling $e$ or $g$, no triple or quartic gauge vertices, no scalar-gauge couplings, no Higgs cubic or quartic. In the free theory the couplings can be absorbed into field normalisations, leaving three masses, $M_W$, $M_Z$ and $m_h$. The photon is massless; the $W_{\pm}$ and $Z$ are free Proca fields; $h$ is a free real Klein–Gordon field. There are no Goldstones, no colour and no spin-half field.

## The Lattice of Cases

The three cases are obtained by deletion:

- **Bosonic electroweak $\to$ Charged Proca:** delete $Z$ and the scalar doublet (hence Higgs and Goldstones); keep $W_{\pm}$ and photon with minimal coupling; parameters $4\to2$; gauge invariance broken, cutoff required.
- **Bosonic electroweak $\to$ Higgs sector:** delete all gauge connections and Goldstones; keep the real radial scalar; parameters $4\to2$; renormalisable.
- **Bosonic electroweak $\to$ Free bosonic layer:** delete all couplings and interactions; keep free Maxwell, Proca ($W_{\pm},Z$) and Klein–Gordon; parameters reduce to three masses; free theory.
- **Higgs sector $\to$ Free Klein–Gordon:** delete the cubic and quartic self-couplings; one mass $m_h$.
- **Charged Proca $\to$ Free Proca + Maxwell:** delete the minimal-coupling $AWW$ and $AAWW$ vertices; masses only.

Each case is a row-deletion of the same dimension-four density. No case adds a colour field, a spin-half field, a Yukawa coupling or a mixing parameter.

## Deletion as the Organising Principle

The particular cases are obtained by deleting rows from the four-parameter bosonic density. The density contains the gauge kinetic terms, the scalar kinetic term, the potential and the gauge-fixing sector. Deleting a row means removing a field, a coupling or a vertex while keeping the remaining terms in the same normalization. The three cases considered here are the charged Proca case, the Higgs sector and the free bosonic layer. Each case has a different parameter count and a different renormalisability status; none adds a spin-half field, a colour field, a Yukawa coupling or a mixing matrix.

The deletion can be tracked at the level of the field content and the parameter list. The bosonic electroweak model has four fields types (the four connections of $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$) and one complex doublet, with four parameters $g,g_{\mathrm Y},v,m_h$ (or $e,\theta_W,v,m_h$). Deleting the neutral $Z$ and the scalar doublet leaves $W_{\pm}$ and $A$ with $e$ and $M_W$; deleting all gauge connections leaves the real scalar with $m_h$ and $v$; deleting all interactions leaves free Maxwell, Proca and Klein–Gordon fields with the three masses $M_W,M_Z,m_h$. In every case the deleted terms are exactly those that would require the deleted fields or symmetries.

## The Charged Proca Case

The charged Proca case keeps the charged vector pair $W_{\pm}$ and the photon $A$. Its density is

$$
\mathcal L_{\mathrm{Proca}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
+ieA_{\imath}\left(W_{+,\jmath} W_{-,\jmath\imath}-W_{-,\jmath} W_{+,\jmath\imath}\right)
+\frac12e^2A_{\imath} A_{\imath} W_{+,\jmath} W_{-,\jmath}
-\frac12e^2 A_{\imath} A_{\jmath} W_{+,\imath}W_{-,\jmath}+\cdots,
$$

with the contact terms fixed by minimal coupling $D_{\imath} W_{\pm,\jmath}=\partial_{\imath} W_{\pm,\jmath}\mp ieA_{\imath} W_{\pm,\jmath}$. The independent parameters are $e$ and $M_W$; the triple and quartic vertices are fixed by $e$ through the gauge-invariant kinetic and minimal-coupling terms, apart from the mass term which is not gauge invariant. The Proca mass term explicitly breaks the would-be local gauge invariance of the $W$ kinetic term, so the massless-limit Ward identity is spoiled. The longitudinal component of $W_{\pm}$ has no Goldstone or Higgs partner, so the tree-level longitudinal-scattering amplitude grows with energy and violates unitarity at a scale of order $M_W$. The theory requires a cutoff and an infinite tower of higher-dimensional operators; it is therefore an effective theory rather than a complete renormalisable quantum field theory. It contains no $Z$, no neutral current, no scalar, no colour and no spin-half field.

## The Higgs Sector

The Higgs sector keeps one real scalar $h$ with the density

$$
\mathcal L_{\mathrm{Higgs}}
=\frac12\partial_{\imath} h\,\partial_{\imath} h
-\frac12m_h^2h^2
-\frac{m_h^2}{2v}h^3
-\frac{m_h^2}{8v^2}h^4,
$$

with parameters $m_h$ and $v$ (or $m_h$ and $\lambda=m_h^2/(2v^2)$). The potential is bounded below for $\lambda>0$ and has a minimum at $h=0$ in the shifted field; the unshifted field has minima at $\pm v$. There are no gauge connections, no Goldstones and no gauge redundancies; the three Goldstone directions disappear together with the gauge fields that would have eaten them. There are no spin-half fields and no colour. The model is renormalisable with two parameters; its one-loop quartic beta function is the one-real-scalar value $18\lambda^2/(16\pi^2)$, with no gauge or top-Yukawa contributions. The physical spectrum is one neutral scalar of mass $m_h$. The model has a $\mathbb Z_2$ symmetry $h\to-h$ only if the cubic term is absent; with the cubic term fixed by the spontaneous symmetry breaking of the parent, the symmetry is not present and the scalar has cubic and quartic self-interactions.

## The Free Bosonic Layer

The free bosonic layer keeps only the quadratic kinetic and mass terms:

$$
\mathcal L_{\mathrm{free}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
-\frac14Z_{\imath\jmath}Z_{\imath\jmath}
+\frac12M_Z^2Z_{\imath} Z_{\imath}
+\frac12\partial_{\imath} h\,\partial_{\imath} h-\frac12m_h^2h^2.
$$

All interactions are deleted: the gauge coupling $e$ and $g$ disappear, the triple and quartic gauge vertices vanish, the scalar–gauge couplings vanish, and the Higgs cubic and quartic self-couplings vanish. The free theory is a collection of decoupled fields: a massless photon with two polarisations, a free massive Proca field for $W_{\pm}$ with three polarisations each, a neutral massive Proca field for $Z$ with three polarisations, and a free real Klein–Gordon scalar $h$ with one state. The parameters are the three masses $M_W$, $M_Z$ and $m_h$; the couplings have been absorbed into field normalisations or set to zero. There are no Goldstones, no ghosts, no colour fields and no spin-half fields. The free theory is trivially renormalisable and unitary, but it has no interactions and no scattering beyond free propagation.

## Comparing the Cases

The cases differ in what they keep and in whether they are complete. The charged Proca case keeps a nontrivial interaction and a mass term but breaks gauge invariance and requires a cutoff. The Higgs sector keeps a nontrivial self-interaction and is renormalisable but has no gauge fields. The free layer keeps all the fields but no interactions and is trivially complete. The bosonic electroweak model is the only case that keeps both the gauge interactions and the Higgs mechanism with a complete renormalisable quantum description. The three cases are useful as limits: the charged Proca case isolates the longitudinal-unitarity problem; the Higgs sector isolates the scalar running; the free layer isolates the spectrum and the mass terms.

The parameter counts are $4$ for the bosonic electroweak model, $2$ for the charged Proca case ($e,M_W$), $2$ for the Higgs sector ($m_h,v$), and $3$ masses for the free layer ($M_W,M_Z,m_h$). The free layer's three masses are not independent in the parent, since $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$; in the free layer the couplings are gone, so the masses become independent parameters of the free Lagrangian. In every case there is no spin-half field, no colour field, no Yukawa coupling and no mixing parameter.

## Checks on the Cases

First, the charged Proca case keeps $W_{\pm}$ and $A$, deletes $Z$ and the scalar, has two parameters $e,M_W$, is not renormalisable and has a cutoff of order $M_W$. Second, the Higgs sector keeps one real scalar, has no gauge fields, has two parameters $m_h,v$, and is renormalisable. Third, the free bosonic layer keeps free Maxwell, Proca ($W_{\pm},Z$) and Klein–Gordon fields with no interactions and three masses. Fourth, the parameter counts are four, two, two and three masses respectively. Fifth, all three cases are obtained by deleting rows of the bosonic density. Sixth, no case adds spin-half, colour, Yukawa or mixing. These checks show that the three cases are consistent limits of the bosonic electroweak model and that each deletion removes exactly the terms depending on the deleted fields.

## Checks

1. Charged Proca keeps $W_{\pm},A$, deletes $Z$ and scalar; $2$ parameters; not renormalisable, cutoff $M_W$.
2. Higgs sector keeps one real scalar, no gauge fields; $2$ parameters; renormalisable.
3. Free bosonic layer keeps free Maxwell, Proca ($W_{\pm},Z$) and Klein–Gordon; no interactions; three masses.
4. Parameter counts: bosonic electroweak $4$; charged Proca $2$; Higgs sector $2$; free layer $3$ masses.
5. All three cases are obtained by deleting rows of the bosonic density.
6. No case adds spin-half, colour, Yukawa or mixing.

## Summary

The three particular cases of the bosonic electroweak model are the charged Proca case ($W_{\pm},A$, cutoff theory, two parameters), the Higgs sector (one real scalar, no gauge fields, two parameters), and the free bosonic layer (free Maxwell, Proca $W_{\pm},Z$ and Klein–Gordon, three masses).

Each case is a row-deletion of the four-parameter bosonic density. None introduces spin-half or colour fields.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $W_{\pm}$ | Charged massive vector |
| $A$ | Photon |
| $h$ | Real Higgs scalar |
| $M_W,M_Z,m_h$ | Vector and scalar masses |

## Further Reading

- [The Charged Proca Case in the Bosonic Electroweak Model](the-charged-proca-case-in-the-bosonic-electroweak-model-w-coupled-to-a-without-z-and-the-higgs.html). The first case in detail.
- [The Higgs Sector: One Real Scalar Without Gauge Fields](the-higgs-sector-one-real-scalar-without-gauge-fields.html). The second case.
- [The Free Bosonic Layer: Maxwell, Proca and Klein–Gordon](the-free-bosonic-layer-maxwell-proca-and-klein-gordon.html). The third case.
- [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The density from which the cases are cut.
