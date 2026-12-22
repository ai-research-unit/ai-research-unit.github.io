# __The Gauge Self-Interactions of the Bosonic Electroweak Model: Two Triple Vertices and Four Quartic Vertices__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-gauge-self-interactions-of-the-bosonic-electroweak-model-two-triple-vertices-and-four-quartic-vertices_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The four gauge curvatures of the bosonic electroweak model contain six self-interaction structures: two triple vertices and four quartic vertices. No new constant appears; every coefficient is a product of the two gauge couplings that the quadratic terms already carry.

**The answer.**

$$
\boxed{\;\{\gamma W_{+}W_{-},\ ZW_{+}W_{-}\}\ \text{and}\ \{W_{+}W_{-}W_{+}W_{-},\ W_{+}W_{-}AA,\ W_{+}W_{-}ZZ,\ W_{+}W_{-}AZ\}\subset -\tfrac12W_{+,\imath\jmath}W_{-,\imath\jmath}\;}
$$

The six are all the gauge self-interactions of the model. There is no colour factor and no gluon analogue, because the colour block and its eight gluons are deleted.

## The Two Triples

The photon and the $Z$, each with the charged pair:

$$
\Gamma_{\gamma WW,\imath\jmath\rho}=i\hat e \bigl[\delta_{\imath\jmath}(k_1-k_2)_\rho+(g^{-1})_{\jmath\rho}(k_2-k_3)_{\imath}+(g^{-1})_{\rho\imath}(k_3-k_1)_{\jmath}\bigr],
$$

and the $Z$ rule is the same tensor structure with $\hat e$ replaced by $\hat g\cos\theta_W$. The ratio is

$$
\frac{g_{ZWW}}{g_{\gamma WW}}=\frac{\hat g\cos\theta_W}{\hat e}=\frac{\cos\theta_W}{\sin\theta_W}=\cot\theta_W .
$$

There is no three-$W$ vertex. Charge conservation forbids three charged fields with charges $\pm1$ from summing to zero unless one is neutral; the neutral member of the triplet is $W_{3}$, whose couplings are the $\gamma$ and $Z$ rules above. The absence is the $\mathrm{U}(1)_{\mathrm{em}}$ selection rule.

## The Four Quartics

One tensor bracket, four coefficients:

$$
\Gamma_{4V,\imath\jmath\rho\sigma}=-i\,c_{4V}\bigl[2\delta_{\imath\jmath}g_{\rho\sigma}-(g^{-1})_{\imath\rho}(g^{-1})_{\jmath\sigma}-(g^{-1})_{\imath\sigma}(g^{-1})_{\jmath\rho}\bigr],
$$

with $c_{4V}$ one of the four entries below and the indices paired on the two $W$ legs and the two neutral legs.

| Structure | $c_{4V}$ | In terms of $e$ and $\theta_W$ |
|---|---:|---|
| $W_{+}W_{-}W_{+}W_{-}$ | $\hat g^2$ | $\hat e^2/\sin^4\theta_W$ (the useful form is $\hat g^2$) |
| $W_{+}W_{-}AA$ | $\hat e^2$ | $\hat g^2\sin^2\theta_W$ |
| $W_{+}W_{-}ZZ$ | $\hat g^2\cos^2\theta_W$ | $\hat e^2\cot^2\theta_W$ |
| $W_{+}W_{-}AZ$ | $\hat e\hat g\cos\theta_W$ | $\hat e^2\cot\theta_W$ |

The four coefficients are products of the couplings carried by the two legs: the charged pair carries $g$ twice through its two $W_{3}$ couplings, and the neutral pair carries whichever of $\hat e$ and $\hat g\cos\theta_W$ its two legs have. The mixed entry carries one of each. The check is

$$
c_{WWAA}\,c_{WWZZ}=\hat e^2\hat g^2\cos^2\theta_W=(\hat e\hat g\cos\theta_W)^2=c_{WWAZ}^2 .
$$

## Why No New Constant

Gauge invariance is the reason. The six coefficients are functions of $g$, $g_{\mathrm Y}$ (equivalently $e$, $\theta_W$); they are not independent parameters. A theory with independent triple and quartic couplings would violate the Ward identities that the gauge invariance of the three curvature terms enforces. If the triple coupling is written $\kappa\,\hat g\cos\theta_W$ and the quartic $\hat g^2\cos^2\theta_W$, then $\kappa\ne1$ means the curvature is not the commutator of the covariant derivative; $\kappa=1$ is a prediction of the gauge structure and not a parameter.

## What the Structures Cost

The structures are vertices inside the three curvature terms, not separate pieces of the density.

| Count | Value | What it counts |
|---|---|---:|
| pieces | $3$ | the three broken-basis curvature terms |
| gauge self-structures | $6$ | two triples and four quartics |
| vertices of the broken list | $17$ | eleven pieces plus the six structures |

The six are not six parameters; they are six functions of the two gauge couplings.

## Expanding the Curvatures in the Mass Basis

The gauge self-interactions are contained in the two curvature squares

$$
-\frac14F_{a,\imath\jmath}F_{a,\imath\jmath}-\frac14B_{\imath\jmath}B_{\imath\jmath}.
$$

Before rotation, the non-abelian curvature is $F_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$. The $\epsilon_{abc}$ term generates a cubic interaction among the three $W_{a}$ and a quartic interaction from the square of the commutator. The abelian curvature $B_{\imath\jmath}$ has no self-interaction. After the neutral rotation and the definition of $W_{\pm}$, the same two terms produce the interactions of the broken mass basis. The rotation is orthogonal, so it preserves the normalisation of the kinetic terms and cannot change the total number of independent gauge self-couplings; it only distributes them among the mass eigenstates.

Consider first the triple interactions. The charged combinations $W_{\pm}$ couple to the neutral combination $W_{3}$, and $W_{3}$ is a linear combination of $A$ and $Z$:

$$
W_{3,\imath}=\cos\theta_W Z_{\imath}+\sin\theta_W A_{\imath}.
$$

Substituting into the cubic part of $F_{a}F_{a}$ gives two triple vertices, $\gamma W_{+}W_{-}$ with strength $e=g\sin\theta_W$ and $ZW_{+}W_{-}$ with strength $\hat g\cos\theta_W$. Their ratio is $\cot\theta_W$. The tensor structure is fixed by Yang–Mills gauge invariance:

$$
\Gamma_{\gamma WW,\imath\jmath\rho}(k_1,k_2,k_3)
=i\hat e \left[\delta_{\imath\jmath}(k_1-k_2)_{\rho}+(g^{-1})_{\jmath\rho}(k_2-k_3)_{\imath}+(g^{-1})_{\rho\imath}(k_3-k_1)_{\jmath}\right],
$$

with all momenta incoming and the $W$ lines carrying the appropriate signs; the $Z$ vertex has the same tensor with $e\to \hat g\cos\theta_W$. A three-$W$ vertex would require three charged fields with charges $+1,+1,-1$ or similar; the charges cannot sum to zero, and the neutral $W_{3}$ is not a charged field. The absence of a three-$W$ vertex is therefore a consequence of electric charge conservation, not of a cancellation. In the unbroken basis the cubic vertex is the antisymmetric $\epsilon_{abc}$ coupling of three $W_{a}$; after rotation, the charge basis separates it into the two neutral-plus-charged vertices and the would-be charged triple, which is absent because there is no neutral charged vector.

The quartic interactions come from the square of the commutator term in $F_{a}F_{a}$. Four-vector contact terms must be gauge invariant and symmetric under the interchange of the two identical legs of the same species. The broken mass basis has four quartic structures:

$$
W_{+}W_{-}W_{+}W_{-},\qquad W_{+}W_{-}AA,\qquad W_{+}W_{-}ZZ,\qquad W_{+}W_{-}AZ .
$$

Their coefficients are fixed by the gauge couplings and the rotation angle. Writing the common tensor bracket as

$$
\Gamma_{4V,\imath\jmath\rho\sigma}
=-i\,c_{4V}\left[2\delta_{\imath\jmath}(g^{-1})_{\rho\sigma}-(g^{-1})_{\imath\rho}(g^{-1})_{\jmath\sigma}-(g^{-1})_{\imath\sigma}(g^{-1})_{\jmath\rho}\right],
$$

the coefficients are $c_{WWWW}=\hat g^2$, $c_{WWAA}=\hat e^2=\hat g^2\sin^2\theta_W$, $c_{WWZZ}=\hat g^2\cos^2\theta_W$, and $c_{WWAZ}=\hat e\hat g\cos\theta_W$. The geometric-mean identity

$$
c_{WWAA}c_{WWZZ}=\hat e^2\hat g^2\cos^2\theta_W=(\hat e\hat g\cos\theta_W)^2=c_{WWAZ}^2
$$

is a direct consequence of the fact that all four coefficients come from one $\hat g^2$ times the two rotation factors on the neutral legs. There is no independent quartic coupling; a deviation from this pattern would mean that the gauge kinetic term is not the curvature square of a single connection.

## Why Gauge Invariance Fixes the Coefficients

The six self-interactions are not six parameters. They are the components of two structure constants: the non-abelian triple vertex is fixed by $g$ and $\epsilon_{abc}$, and the quartic is fixed by $\hat g^2$ and the same structure constants. The Ward identities of the gauge theory follow from the Slavnov–Taylor identity and force the triple and quartic couplings to satisfy the same algebraic relations as the commutators of the generators. If one wrote an effective Lagrangian with independent $\kappa_\gamma$ and $\kappa_Z$ multiplying the triple vertices and independent $\lambda$'s multiplying the quartics, the resulting theory would not be renormalisable as a gauge theory unless the deviations were accompanied by higher-dimension operators suppressed by a cutoff. In the renormalisable bosonic electroweak model the six structures are therefore predictions of the two gauge couplings.

The same statement holds for the relation between the $W_{+}W_{-}$ gauge couplings and the vector masses. The scalar kinetic term gives $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$; the gauge self-interactions are fixed by $g$ and $g_{\mathrm Y}$ alone. There is no independent "anomalous triple coupling" or "anomalous quartic coupling" at dimension four. The only possible independent couplings of this kind would be dimension-six or higher operators such as $(W_{+,\imath\jmath}W_{-,\imath\jmath})^2/v^2$, excluded by the renormalisable cut. This is the sense in which the bosonic electroweak model is predictive: once the four parameters are fixed, all gauge self-interactions are fixed.

## Physical Consequences and High-Energy Behaviour

The two triple and four quartic vertices control the scattering of electroweak gauge bosons at high energy. In the absence of a Higgs, the longitudinal $W$ scattering amplitude grows as $E^2/v^2$ and violates unitarity at a scale of order $4\pi v\approx9.8029\times10^{-17}$. In the bosonic model the Higgs and the Goldstone excursions cancel this growth below the scale $m_h$, as required by gauge invariance; the quartic gauge vertices are part of the cancellation together with the $s$- and $t$-channel Higgs exchanges and the contact $hhVV$ interactions. The exact cancellations are encoded in the Slavnov–Taylor identities and in the equivalence theorem; they are not accidental relations among independent couplings.

The photon triple vertex $\gamma W_{+}W_{-}$ gives the electric charge of the $W$ and controls the $W$ magnetic dipole moment at tree level. The ratio of the $ZWW$ and $\gamma WW$ couplings is $\cot\theta_W$, which is one of the precision electroweak relations. The quartic vertices contribute to vector-boson scattering and to processes with two gauge bosons in the final state; their coefficients are fixed by the same $e$ and $\theta_W$. Since there are no spin-half fields, there is no fermion-antifermion annihilation into gauge bosons, no top-quark loop correction to the $WW$ or $ZZ$ vertices, and no colour-octet exchange. The gauge self-interactions are therefore the entire non-scalar interaction content of the model.

## Comparison with the Parent and with QCD

In the parent Standard Model the gauge self-interactions include the electroweak set above plus the gluon self-interactions from $\mathrm{SU}(3)_c$: the triple $g_s f_{ABC}$ and quartic $g_s^2 f_{ABE}f_{CDE}$ vertices, and the mixed $q\bar q g$ vertices with spin-half fields. In this category the colour set is deleted with the gluon field, and the spin-half set is deleted with the matter fields. The surviving electroweak set has the same structure as in the parent; no coefficient is altered by the deletion. The two triple vertices and four quartic vertices are the only gauge self-interactions; the four parameters do not include any new coupling for them.

The comparison with QCD is also instructive. Pure Yang–Mills with a simple group has a single gauge coupling and a family of triple and quartic self-interactions fixed by the structure constants. The bosonic electroweak model has a product group $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, so it has two couplings and a richer mass-basis structure; after breaking, the neutral rotation distributes the single $\mathrm{SU}(2)_L$ self-interaction among the photon, $Z$ and charged pairs. The abelian hypercharge connection has no self-interaction, so there is no $B^3$ or $B^4$ term. The absence of a three-$W$ vertex in the broken basis is the charge-selection rule; in the unbroken basis there is a three-$W_{a}$ vertex, so the counting depends on the basis but the physical content does not.

## Checks on the Self-Interaction Sector

First, there are two triple vertices: $\gamma W_{+}W_{-}$ and $ZW_{+}W_{-}$. Second, there are four quartic vertices: $W_{+}W_{-}W_{+}W_{-}$, $W_{+}W_{-}AA$, $W_{+}W_{-}ZZ$ and $W_{+}W_{-}AZ$. Third, the ratio of the triple couplings is $\cot\theta_W$, and the quartic coefficients satisfy the geometric-mean identity. Fourth, there is no three-$W$ vertex by charge conservation. Fifth, the coefficients are functions of $g$ and $g_{\mathrm Y}$ (or $e$ and $\theta_W$) and introduce no new parameter. Sixth, the six structures sit inside the three broken-basis curvature terms, so the vertex count is eleven pieces plus six structures equals seventeen. Seventh, there is no colour factor and no gluon vertex. These checks hold in any gauge; the Feynman rules in a covariant gauge also include the Goldstone and ghost vertices, but those are gauge-fixing artefacts and not additional gauge self-interactions.

## Standing

The derivation is the Standard Model's [The Gauge Self-Interactions: Two Triple Vertices and Four Quartic Vertices Inside Four Field Strengths](the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices.html), with the gluon pair deleted. The broken-basis count is [The Census Rule](the-census-rule-of-the-bosonic-electroweak-model-three-curvatures-one-scalar-kinetic-and-the-potential.html).

## Checks

1. Two triple vertices: $\gamma W_{+}W_{-}$ with $e$, $ZW_{+}W_{-}$ with $\hat g\cos\theta_W$.
2. Ratio $\cot\theta_W$.
3. Four quartic vertices: coefficients $\hat g^2$, $\hat e^2$, $\hat g^2\cos^2\theta_W$, $\hat e\hat g\cos\theta_W$.
4. Geometric-mean identity: $c_{WWAA}c_{WWZZ}=c_{WWAZ}^2$.
5. No three-$W$ vertex by charge conservation.
6. No colour factor, no gluon vertex.
7. Vertex count $11+6=17$.
8. Six structures, two gauge couplings, no new parameter.

## Summary

The bosonic electroweak curvatures contain two triple vertices, $\gamma W_{+}W_{-}$ and $ZW_{+}W_{-}$, and four quartic vertices, $W_{+}W_{-}W_{+}W_{-}$, $W_{+}W_{-}AA$, $W_{+}W_{-}ZZ$ and $W_{+}W_{-}AZ$. Their coefficients are fixed products of $g$ and $g_{\mathrm Y}$, equivalently $e$ and $\theta_W$.

There is no three-$W$ vertex and no colour or gluon analogue. The six structures raise the broken-phase vertex count to seventeen and introduce no new parameter.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $e=g\sin\theta_W$ | Electromagnetic coupling |
| $\hat g\cos\theta_W$ | Neutral-current coupling of the $Z$ to $W_{+}W_{-}$ |
| $c_{4V}$ | Quartic coefficient of a given structure |
| $\theta_W$ | Weinberg angle |

## Further Reading

- [The Gauge Self-Interactions: Two Triple Vertices and Four Quartic Vertices Inside Four Field Strengths](the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices.html). The parent derivation, including the deleted gluon pair.
- [The Census Rule of the Bosonic Electroweak Model](the-census-rule-of-the-bosonic-electroweak-model-three-curvatures-one-scalar-kinetic-and-the-potential.html). The vertex count.
- [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The assembled density.
