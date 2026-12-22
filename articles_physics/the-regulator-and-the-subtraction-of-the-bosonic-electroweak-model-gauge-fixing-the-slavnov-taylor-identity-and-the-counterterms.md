# __The Regulator and the Subtraction of the Bosonic Electroweak Model: Gauge Fixing, the Slavnov–Taylor Identity and the Counterterms__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The bosonic electroweak model is renormalisable. After gauge fixing and ghost introduction the Slavnov–Taylor identities protect the gauge structure, and the divergences are absorbed by counterterms of the same dimension-four form. The physical counterterms renormalise the four bosonic parameters; there are no spin-half, Yukawa or colour counterterms because those fields and interactions are absent.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{ct}}
=-\frac14\delta Z_W W_{a,\imath\jmath}W_{a,\imath\jmath}
-\frac14\delta Z_B B_{\imath\jmath}B_{\imath\jmath}
+\delta Z_H|D_{\imath} H|^2
-\delta\mu^2 H^\dagger H+\delta\lambda(H^\dagger H)^2\;}
$$

The four physical renormalised quantities are $g$, $g_{\mathrm Y}$ (or $e$, $\theta_W$), $v$ and $m_h$. Field renormalisations, the gauge parameter $\zeta$ and ghost renormalisation are unphysical and cancel from the $S$-matrix.

## Gauge Fixing and Slavnov–Taylor

The gauge-fixing and ghost terms are

$$
\mathcal L_{\mathrm{gf+gh}}
=-\frac{1}{2\xi_W}(\partial_{\imath} W_{a,\imath})^2
-\frac{1}{2\xi_B}(\partial_{\imath} B_{\imath})^2
+\bar c_{a}(-\partial_{\imath} D_{\imath,ac})c_{c}
+\bar c_{B}(-\partial^2)c_{B},
$$

with three $\mathrm{SU}(2)_L$ ghosts and one decoupled abelian ghost. The BRST transformation is nilpotent and leaves the total action invariant. The Slavnov–Taylor identity

$$
\mathcal S(\Gamma)=0
$$

is the quantum statement of this invariance and constrains the divergent counterterms to be gauge-invariant combinations of dimension four. Physical amplitudes are independent of $\zeta$.

The one-loop consistency of the Slavnov–Taylor identity requires that no gauge anomaly breaks the BRST symmetry. In the bosonic electroweak model the anomaly sums are empty because there are no chiral spin-half fields to contribute; the gauge symmetry is anomaly-free trivially. This is why the bosonic category is consistent without any anomaly cancellation condition.

## The Counterterms

A gauge-invariant regulator (dimensional regularisation or a symmetry-preserving Pauli–Villars regulator) preserves the Slavnov–Taylor identity. The one-loop divergences are local dimension-four polynomials and are absorbed by

| Counterterm | Physical parameter(s) | Number |
|---|---|---:|
| gauge kinetic $W,B$ and coupling renormalisation | $g$, $g_{\mathrm Y}$ (or $e$, $\theta_W$) | $2$ |
| scalar kinetic and potential $\delta Z_H,\delta\mu^2,\delta\lambda$ | $v$, $m_h$ | $2$ |
| wave-function renormalisation | absorbed into field normalisation | not physical |
| gauge-fixing and ghost | $\zeta$, ghost wave-function | not physical |

The count of physical counterterm combinations is $2+2=4$, matching the parameter count of the bosonic electroweak model. The scalar counterterms obey the tadpole condition that fixes $v$; in the on-shell scheme $v$ and $m_h$ are inputs.

The gauge coupling counterterm is the combination $\delta Z_W=2\delta g/g+\delta Z_{W,\mathrm{field}}$ (and similarly for $B$) fixed by the Slavnov–Taylor identity. The relation between $g$, $g_{\mathrm Y}$ and $e,\theta_W$ is preserved by the counterterms; no independent counterterm for $\theta_W$ exists beyond the two couplings.

## No Other Counterterms

There is no spin-half kinetic counterterm, no Yukawa counterterm, no fermion-mass counterterm, no CKM counterterm and no neutrino counterterm. There is no colour field-strength counterterm, no strong-coupling counterterm, no gluon wave-function counterterm and no $\theta_{\mathrm{QCD}}$ counterterm. There is no vacuum-angle counterterm because the theta term is a total derivative in the bosonic model and is deleted with the vacuum-angle block.

The only counterterms are the five displayed operators; after the field redefinitions they reduce to the four physical parameter renormalisations.

## Scheme Dependence

The four physical parameters may be renormalised on shell, in $\overline{\mathrm{MS}}$, or in another scheme. The difference is a finite redefinition of $g$, $g_{\mathrm Y}$, $v$ and $m_h$, and the beta functions of [The One-Loop Coefficient](the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic.html) depend on the scheme only through the definition of the couplings. The one-loop counterterm poles are universal.

## Power Counting and Renormalisability

The bosonic electroweak model is renormalisable by power counting. The gauge connections have mass dimension one, the scalar has dimension one, and the couplings $g,g_{\mathrm Y}$ are dimensionless. The curvature squares, the scalar kinetic term and the scalar quartic are dimension four; the scalar mass operator $\mu^2H^\dagger H$ has dimension two with $\mu^2$ of dimension two. Every interaction vertex has dimension at most four, so the superficial degree of divergence of a diagram with $E$ external bosonic legs and $L$ loops is bounded by $D=4-E$ (or better with gauge invariance), independent of the number of loops for the renormalisable couplings. The theory is therefore renormalisable in four dimensions; the only possible divergent structures are local operators of dimension four or less with the symmetries of the action.

Gauge invariance and the BRST symmetry constrain the divergent operators further. The Slavnov–Taylor identity of the gauge-fixed action requires that the counterterms be invariant under the BRST transformation up to the renormalisation of the gauge-fixing and ghost sectors. The gauge-invariant dimension-four operators are precisely the five of the classical density:

$$
F_{a,\imath\jmath}F_{a,\imath\jmath},\quad
B_{\imath\jmath}B_{\imath\jmath},\quad
(D_{\imath} H)^\dagger D_{\imath} H,\quad
H^\dagger H,\quad
(H^\dagger H)^2 .
$$

There is no gauge-invariant dimension-four operator with a colour index, a spin-half field, a Yukawa structure or a theta angle because those fields and indices are absent. The counterterm Lagrangian is therefore a linear combination of these five operators plus the wave-function and gauge-fixing renormalisations:

$$
\mathcal L_{\mathrm{ct}}
=-\frac14\delta Z_W F_{a,\imath\jmath}F_{a,\imath\jmath}
-\frac14\delta Z_B B_{\imath\jmath}B_{\imath\jmath}
+\delta Z_H(D_{\imath} H)^\dagger D_{\imath} H
-\delta\mu^2 H^\dagger H+\delta\lambda(H^\dagger H)^2 .
$$

The five coefficients are related to the renormalisation of the two gauge couplings, the scalar wave function, the scalar mass and the quartic. After the field redefinitions, the physical counterterms renormalise four parameters: $g,g_{\mathrm Y}$ (or $e,\theta_W$), $v$ and $m_h$.

## Gauge Fixing, Ghosts and the Slavnov–Taylor Identity

The gauge-fixing and ghost terms in the symmetric basis are

$$
\mathcal L_{\mathrm{gf+gh}}
=-\frac{1}{2\xi}\sum_a(\partial_{\imath} W_{a,\imath})^2
-\frac{1}{2\xi}(\partial_{\imath} B_{\imath})^2
+\bar c_{a}\left(-\partial_{\imath} D_{\imath,ac}\right)c_{c}
+\bar c_{B}(-\partial^2)c_{B},
$$

with the covariant derivative in the adjoint representation for the $\mathrm{SU}(2)_L$ ghosts. The BRST transformations are nilpotent and leave the total action invariant; the Slavnov–Taylor identity

$$
\mathcal S(\Gamma)=0
$$

is the quantum statement of this invariance. It relates the divergent parts of the Green's functions and forces the counterterms to be gauge-invariant combinations. In particular, it relates the longitudinal vector self-energies to the Goldstone and ghost self-energies and ensures that the gauge parameter $\xi$ drops out of physical amplitudes. The identity is the renormalised version of the Ward–Takahashi identities of the unbroken gauge symmetry; in the broken phase the residual $\mathrm{U}(1)_{\mathrm{em}}$ Ward identity holds for the photon, and the full $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ Slavnov–Taylor identities hold for the massive and massless sectors together.

The perturbative gauge anomaly is the possible breaking of the Slavnov–Taylor identity by the regularised measure. It is computed from triangle diagrams with one external gauge field at each vertex and a chiral spin-half field in the loop. In the bosonic model there are no chiral spin-half fields, so all anomaly coefficients are empty sums and vanish identically. The gauge symmetry is anomaly-free without any cancellation condition between species. This is why the renormalisation programme closes with only the five counterterm operators and no anomalous counterterm for a gauge anomaly. The global $\mathrm{SU}(2)_L$ anomaly is absent; the topological winding sectors of the gauge field remain, giving the sphaleron, but no local anomaly term.

## The Counterterms and Their Parameter Count

A gauge-invariant regulator preserves the Slavnov–Taylor identity. Dimensional regularisation in $d=4-2\varepsilon$ dimensions preserves the gauge symmetry and the BRST identity order by order, and the divergences appear as poles in $1/\varepsilon$. A symmetry-preserving Pauli–Villars regulator can also be used for the bosonic sector, with regulator masses sent to infinity after the subtraction. In either scheme the one-loop divergences are local dimension-four polynomials, and the poles are absorbed into the counterterms listed above.

The physical content of the counterterms is:

| Counterterm combination | Physical parameter(s) | Number |
|---|---|---:|
| gauge kinetic and coupling renormalisation for $W_{a}$ and $B$ | $g$, $g_{\mathrm Y}$ (or $e$, $\theta_W$) | $2$ |
| scalar kinetic, mass and quartic | $v$, $m_h$ | $2$ |
| field wave-function renormalisation | absorbed into field normalisation | not physical |
| gauge-fixing and ghost | $\xi$, ghost wave function | not physical |

The total number of physical combinations is $2+2=4$, matching the parameter count of the model. The two gauge couplings are independent because the gauge group is a product of two factors; the scalar vacuum value and the Higgs mass are the two scalar parameters. The relation $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$ and $\tan\theta_W=g_{\mathrm Y}/g$ is preserved by the counterterms: there is no independent counterterm for $\theta_W$ beyond the two gauge-coupling counterterms. The tadpole counterterm is fixed by the condition that the vacuum is at $h=0$ in the renormalised theory; in the on-shell scheme $v$ and $m_h$ are inputs, while in $\overline{\mathrm{MS}}$ the renormalised parameters run according to the beta functions.

The fact that the number of physical counterterms equals the number of parameters is a nontrivial consistency check. It means the model is renormalisable with the same field content and no new interactions; the counterterms do not introduce a new coupling, a new mass or a new mixing angle. In the parent Standard Model the additional Yukawa, colour and theta counterterms enlarge the parameter set; here those entries are absent because the fields that would generate them are absent.

## Scheme Dependence and Finite Parts

The four physical parameters may be defined on shell, in $\overline{\mathrm{MS}}$, in the Thomson limit for $e$, or in any other scheme. The difference between schemes is a finite redefinition of $g,g_{\mathrm Y},v,m_h$; the beta functions of [The One-Loop Coefficient](the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic.html) depend on the scheme through the definition of the couplings, while the one-loop pole coefficients are universal. The finite parts of the counterterms are chosen to satisfy the renormalisation conditions; they do not affect the ultraviolet structure. The Slavnov–Taylor identity holds in every scheme that preserves the BRST symmetry; a scheme that breaks gauge invariance would require non-invariant counterterms and would obscure the cancellation of $\xi$-dependent terms, but the physical amplitudes would still be the same after the finite redefinition.

There is no spin-half kinetic counterterm, no Yukawa counterterm, no fermion-mass counterterm, no CKM or PMNS counterterm and no neutrino counterterm. There is no colour field-strength counterterm, no strong-coupling counterterm, no gluon wave-function counterterm and no $\theta_{\mathrm{QCD}}$ counterterm. There is no vacuum-angle counterterm because the theta term is a total derivative in the bosonic theory and is removed with the vacuum-angle block. The only counterterms are the five displayed operators, which reduce after field redefinitions to the four physical parameter renormalisations.

## Checks on the Regulator and Subtraction

First, the gauge-fixing terms fix the four connections and introduce four ghost pairs, with the photon ghost decoupled. Second, the Slavnov–Taylor identity constrains the counterterms to gauge-invariant dimension-four operators. Third, the anomaly sums are empty because there are no chiral spin-half fields; the gauge symmetry is anomaly-free trivially. Fourth, the counterterms renormalise $g,g_{\mathrm Y},v,m_h$ (or $e,\theta_W,v,m_h$), four physical combinations. Fifth, wave-function, gauge-parameter and ghost renormalisations are unphysical and cancel from the $S$-matrix. Sixth, there is no Yukawa, fermion-mass, colour, gluon or theta counterterm. Seventh, scheme dependence is a finite redefinition of the four parameters, while the pole coefficients are universal. These checks confirm that the bosonic electroweak model is renormalisable with the same four parameters as its classical action and with no spin-half or colour counterterm.

## Standing

The parent regulator is [The Regulator and the Subtraction of the Electroweak Model](the-regulator-and-the-subtraction-of-the-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html). The quantum apparatus is [The Promotion of the Bosonic Electroweak System](the-promotion-of-the-bosonic-electroweak-system-the-gauge-fixed-action-the-ghosts-and-the-five-propagators.html). The gauge identity is [The Gauge Identity, the Anomaly and the Axioms of the Bosonic Electroweak Model](the-gauge-identity-the-anomaly-and-the-axioms-of-the-bosonic-electroweak-model.html).

## Checks

1. Gauge-fixing terms for $W_{a}$ and $B$; three $\mathrm{SU}(2)_L$ ghosts and one decoupled abelian ghost.
2. Slavnov–Taylor identity constrains counterterms to gauge-invariant dimension-four operators.
3. Anomaly sums empty because there are no chiral spin-half fields.
4. Counterterms renormalise $g,g_{\mathrm Y},v,m_h$: four physical combinations.
5. Wave-function, $\zeta$ and ghost renormalisations are unphysical.
6. No Yukawa, fermion-mass, colour, gluon or $\theta_{\mathrm{QCD}}$ counterterm.

## Summary

The bosonic electroweak model is renormalisable; after gauge fixing and ghosts the Slavnov–Taylor identity constrains the divergent counterterms to gauge-invariant dimension-four operators. The physical counterterms renormalise $g$, $g_{\mathrm Y}$ (or $e,\theta_W$), $v$ and $m_h$, four combinations.

The anomaly sums are empty and there are no Yukawa, fermion-mass, colour, gluon or theta counterterms. Scheme dependence is a finite redefinition of the four parameters.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal L_{\mathrm{ct}}$ | Counterterm Lagrangian |
| $\delta Z_W,\delta Z_B,\delta Z_H$ | Field renormalisation constants |
| $\delta\mu^2,\delta\lambda$ | Potential counterterms |
| $\zeta$ | Gauge parameter |
| $c_{a},c_{B}$ | Ghosts |

## Further Reading

- [The Regulator and the Subtraction of the Electroweak Model](the-regulator-and-the-subtraction-of-the-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html). The parent regulator.
- [The Gauge Identity, the Anomaly and the Axioms of the Bosonic Electroweak Model](the-gauge-identity-the-anomaly-and-the-axioms-of-the-bosonic-electroweak-model.html). Why the anomaly is empty.
- [The One-Loop Coefficient of the Bosonic Electroweak Model](the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic.html). The coefficients of these counterterms.
