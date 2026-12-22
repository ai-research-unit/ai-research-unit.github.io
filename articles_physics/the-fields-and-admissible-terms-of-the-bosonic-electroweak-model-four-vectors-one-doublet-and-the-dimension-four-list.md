# __The Fields and Admissible Terms of the Bosonic Electroweak Model: Four Vectors, One Doublet and the Dimension-Four List__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-fields-and-admissible-terms-of-the-bosonic-electroweak-model-four-vectors-one-doublet-and-the-dimension-four-list_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The bosonic electroweak model has four vector fields and one complex scalar doublet. Its admissible terms are fixed by dimension four, Lorentz invariance and $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ invariance: two curvature squares, the scalar kinetic term, the scalar mass operator and the scalar quartic.

**The answer.**

$$
\boxed{\;
\text{fields: }W_{1,\imath},W_{2,\imath},W_{3,\imath},B_{\imath},\ H=\binom{H_{+}}{H_{0}};
\qquad
\text{terms: }F^2,\ B^2,\ |DH|^2,\ H^\dagger H,\ (H^\dagger H)^2\;}
$$

The five operators are four of dimension four and one of dimension two. The two potential terms carry $\mu^2$ and $\lambda$; after the tadpole condition they are traded for $v$ and $m_h$.

## The Fields

**The gauge fields.** Three real connections $W_{a,\imath}$ ($a=1,2,3$) in the adjoint of $\mathrm{SU}(2)_L$ and one real connection $B_{\imath}$ of $\mathrm{U}(1)_Y$: four vector fields, sixteen real components before gauge fixing. Their curvatures are

$$
F_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\,\epsilon_{abc}W_{b,\imath} W_{c,\jmath},
\qquad
B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath} .
$$

**The scalar.** One complex doublet $H=(H_{+},H_{0})^T$ of hypercharge $Y_{\mathrm{hch}}=\tfrac12$, four real components. The charges are $Q=T_3+Y$: $H_{+}$ has charge $+1$ and $H_{0}$ charge $0$. The conjugate doublet $i\sigma_2H^*$ is not independent here because the Yukawa block that would use it is deleted.

**The covariant derivative.**

$$
D_{\imath} H=\partial_{\imath} H+i\,g\,\tau_aW_{a,\imath} H+i\,g_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath} H,
\qquad
\tau_a=\tfrac12\sigma_a .
$$

It contains the gauge-scalar interactions and, after the vacuum is chosen, the vector masses and the Higgs–vector couplings.

## The Admissible List

A term is admissible when it is a Lorentz scalar, invariant under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, of mass dimension at most four, and built from $W_{a,\imath}$, $B_{\imath}$, $H$ and their derivatives.

| # | Operator | Dimension | Coefficient | Role |
|---|---|---:|---|---|
| 1 | $-\tfrac14 F_{a,\imath\jmath}F_{a,\imath\jmath}$ | $4$ | $1$ | $\mathrm{SU}(2)_L$ kinetic and self-interactions |
| 2 | $-\tfrac14 B_{\imath\jmath}B_{\imath\jmath}$ | $4$ | $1$ | $\mathrm{U}(1)_Y$ kinetic |
| 3 | $(D_{\imath} H)^\dagger(D_{\imath} H)$ | $4$ | $1$ | scalar kinetic, gauge-scalar couplings, vector masses |
| 4 | $H^\dagger H$ | $2$ | $\mu^2$ | scalar mass parameter |
| 5 | $(H^\dagger H)^2$ | $4$ | $-\lambda$ | scalar quartic |

The count is five operators. In the broken phase they expand into eleven pieces plus the two vector masses; see [The Census Rule](the-census-rule-of-the-bosonic-electroweak-model-three-curvatures-one-scalar-kinetic-and-the-potential.html).

**Why no other term.** An odd power of $H$ or $H^\dagger$ is not hypercharge invariant; the only invariant built from $H$ alone is $H^\dagger H$. A bare mass for $W_{a}$ or $B$ is not gauge invariant. Dimension-five and higher operators are outside the cut. A theta term $F\tilde F$ is a total derivative here and is deleted with the vacuum-angle block; there is no spin-half content to make it observable.

## Representations and Charges

| Field | $\mathrm{SU}(2)_L$ | $Y$ | $T_3$ | $Q=T_3+Y$ |
|---|---|---:|---:|---:|
| $W_{1},W_{2},W_{3}$ | $\mathbf3$ | $0$ | $0$ | $0$ |
| $B$ | $\mathbf1$ | $0$ | $0$ | $0$ |
| $H_{+}$ | $\mathbf2$ | $+\tfrac12$ | $+\tfrac12$ | $+1$ |
| $H_{0}$ | $\mathbf2$ | $+\tfrac12$ | $-\tfrac12$ | $0$ |

The table contains no colour index and no spin-half representation.

## Deriving the Admissible List from Symmetry and Dimension

The list is obtained by enumerating local Lorentz scalars built from the four connections $W_{a,\imath}$, $B_{\imath}$, the complex doublet $H$ and their derivatives, subject to gauge invariance, Hermiticity and mass dimension at most four. The connection has dimension one, its curvature has dimension two, and the scalar has dimension one. A term of dimension four can therefore contain at most four derivatives, at most two curvatures, or combinations of curvatures and scalar fields with total engineering dimension four.

For the pure gauge sector, gauge invariance forces every derivative of a connection to appear inside a curvature. The two independent curvature tensors are $F_{a,\imath\jmath}$ for $\mathrm{SU}(2)_L$ and $B_{\imath\jmath}$ for $\mathrm{U}(1)_Y$. Lorentz invariance contracts their indices; gauge invariance and Hermiticity leave the two positive quadratic forms $F_{a,\imath\jmath}F_{a,\imath\jmath}$ and $B_{\imath\jmath}B_{\imath\jmath}$. A mixed contraction $F_{a,\imath\jmath}B_{\imath\jmath}$ is not gauge invariant because $F_{a}$ transforms in the adjoint of $\mathrm{SU}(2)_L$ while $B$ is a singlet. A term $F\widetilde F$ or $B\widetilde B$ is a total derivative in four dimensions in this abelian and non-abelian theory without a theta angle; it is excluded by the category's deletion of the vacuum-angle block. No cubic or higher pure-gauge invariant of dimension four exists beyond what is contained in the curvature squares: the non-abelian triple and quartic self-interactions are already expanded from $F_{a,\imath\jmath}F_{a,\imath\jmath}$.

For the scalar sector, the basic gauge-invariant bilinears are $H^\dagger H$ and $H^\dagger D_{\imath} H$ with its conjugate. The derivative bilinear $(D_{\imath} H)^\dagger D_{\imath} H$ is the unique dimension-four kinetic term. The potential can contain $H^\dagger H$ (dimension two) and $(H^\dagger H)^2$ (dimension four). An odd number of $H$ fields cannot be contracted into a $\mathrm{U}(1)_Y$ singlet because $Y_{\mathrm{hch}}=\tfrac12$ and $H$ carries hypercharge $+\tfrac12$ while $H^\dagger$ carries $-\tfrac12$. Operators such as $H^\dagger H\,\partial_{\imath} H^\dagger\partial_{\imath} H$ are dimension six and excluded; operators with two derivatives on one $H$ reduce by integration by parts to the kinetic term plus total derivatives. A $CP$-odd invariant built from $H$ alone would require a second doublet or an imaginary coefficient; with one doublet and real parameters, $H^\dagger H$ and $(H^\dagger H)^2$ are the complete potential.

Gauge-scalar interactions are not separate operators: they are contained in $(D_{\imath} H)^\dagger D_{\imath} H$ after inserting $D_{\imath}=\partial_{\imath}+ig\tau_aW_{a,\imath}+ig_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath}$. Expanding the square produces terms linear and quadratic in the connections multiplied by one or two scalar fields. These are precisely the vertices that give the vector masses after the neutral component acquires $v$, and the $hVV$ and $hhVV$ interactions after the radial fluctuation is separated. No independent gauge-scalar coupling can be added at dimension four without breaking gauge invariance.

## Components, Real Degrees of Freedom and Conventions

The four gauge connections are $W_{a,\imath}$ ($a=1,2,3$) and $B_{\imath}$; each is a real Lorentz vector, so before gauge fixing there are $4\times4=16$ real components. The scalar doublet

$$
H=\begin{pmatrix}H_{+}\\ H_{0}\end{pmatrix}=\frac{1}{\sqrt2}\begin{pmatrix}\phi_1+i\phi_2\\ \phi_3+i\phi_4\end{pmatrix}
$$

has four real components. The covariant derivative acts as

$$
D_{\imath} H=\partial_{\imath} H+i g\,\tau_a W_{a,\imath} H+i g_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath} H,
\qquad
\tau_a=\tfrac12\sigma_a,
\qquad
Y_{\mathrm{hch}}=\tfrac12 .
$$

The generators are normalised so that $\operatorname{tr}(\tau_a\tau_b)=\tfrac12\delta_{ab}$ and $T_3(H_{+})=+\tfrac12$, $T_3(H_{0})=-\tfrac12$. The electric charge is $Q=T_3+Y$, giving $Q(H_{+})=+1$ and $Q(H_{0})=0$. The $W_{\pm}$ combinations are $W_{\pm,\imath}=(W_{1,\imath}\mp iW_{2,\imath})/\sqrt2$; they are the charged fields and carry $Q=\pm1$.

The curvature conventions are

$$
F_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath},
\qquad
B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath} .
$$

The sign of the gauge coupling in $D_{\imath}$ is consistent with the transformation $W_{a,\imath}$ in the adjoint and with the commutator $[D_{\imath},D_{\jmath}]H=ig\tau_aF_{a,\imath\jmath}H+ig_{\mathrm Y}Y B_{\imath\jmath}H$. Changing the sign convention would change the signs of the cubic and quartic gauge vertices but not any physical mass or cross-section; the relative sign between the $\mathrm{SU}(2)_L$ and $\mathrm{U}(1)_Y$ terms is fixed by $Q=T_3+Y$ and by the choice of hypercharge.

## Completeness, Redundancy and the Parameter Count

The five operators

$$
F_{a,\imath\jmath}F_{a,\imath\jmath},\quad
B_{\imath\jmath}B_{\imath\jmath},\quad
(D_{\imath} H)^\dagger D_{\imath} H,\quad
H^\dagger H,\quad
(H^\dagger H)^2
$$

are linearly independent modulo total derivatives and the equations of motion. There is no redundancy among them: the two curvature squares are distinguished by their gauge representations, the kinetic term has two derivatives and two scalar fields, and the two potential terms have zero and two factors of $H^\dagger H$. The coefficients of the two curvature squares are fixed by the normalisation of the generators and the convention that the gauge couplings appear only in $D_{\imath}$ and $F_{a,\imath\jmath}$; the coefficients of the other three are independent parameters before the tadpole condition. The scalar mass parameter $\mu^2$ is traded for the vacuum value $v=\sqrt{\mu^2/\lambda}$ and the quartic $\lambda$ for $m_h^2=2\lambda v^2$; the two trades are invertible for $\lambda>0$, leaving four parameters in total.

The list is complete at dimension four but not at higher dimension. Operators such as $(H^\dagger H)^3$, $H^\dagger H\,F_{a,\imath\jmath}F_{a,\imath\jmath}$ or $H^\dagger H\,B_{\imath\jmath}B_{\imath\jmath}$ have dimension six or eight and are absent by the renormalisability cut. In an effective-field-theory extension they would appear with inverse powers of a cutoff; this category, like the Standard Model's renormalisable core, omits them. The absence of a dimension-three scalar cubic is automatic: $H^\dagger H$ has dimension two and there is no gauge-invariant dimension-three invariant built from one doublet. The absence of a dimension-four $CP$-odd scalar operator follows from having only one doublet and real coefficients; the pseudoscalar invariant $H^\dagger H$ is not $CP$ odd, and a combination such as $i(H^\dagger D_{\imath} H - (D_{\imath} H)^\dagger H)$ is a total derivative or vanishes for a single doublet in the relevant hypercharge normalization.

## Comparison with the Parent Standard Model List

In the parent Standard Model the dimension-four list has additional gauge and matter rows. The colour curvature $G_{A,\imath\jmath}G_{A,\imath\jmath}$ contributes a third gauge invariant and a new gauge coupling $g_s$; the quark and lepton kinetic terms contribute spin-half bilinears $\bar\psi \mathbf D\psi$ with colour multiplicity three on quarks; the Yukawa terms $Y_{u,ij}\bar Q_{Li}\tilde H u_{Rj}+Y_{d,ij}\bar Q_{Li}H d_{Rj}+Y_{e,ij}\bar L_{Li}H e_{Rj}+\mathrm{h.c.}$ contribute three $3\times3$ complex matrices; and the theta term $\theta_{\mathrm{QCD}}G\widetilde G$ contributes a dimension-four total-derivative operator with an angle. The bosonic list is obtained by deleting every row that contains a spin-half field, a colour index or a theta angle. The surviving rows are exactly the five written above, with the same normalisations as in the parent; no coefficient is changed by the deletion.

The comparison also shows why the category has four parameters rather than seventeen. The pair $(g,g_{\mathrm Y})$ is retained, the scalar pair $(\mu^2,\lambda)$ (or $(v,m_h)$) is retained, and the fifteen parameters associated with colour, Yukawa matrices, fermion masses, mixing angles and the theta angle are removed with their carriers. The gauge-scalar interactions and the vector masses are not parameters: they are fixed functions of the four retained ones. This is the same counting rule as in the parent, applied to a smaller set of fields.

## Checks on the Field Content

The real-component count before gauge fixing is $16$ vector components plus $4$ real scalar components; after imposing unitary gauge the four Goldstone components are absorbed into the longitudinal polarisations of $W_{\pm}$ and $Z$, leaving $4\times2=8$ massless polarisations in the symmetric phase, or $3\times3+2+1=12$ broken degrees of freedom together with the four real scalar components before eating. The scalar doublet has exactly four real components because it is complex with two entries; there is no second doublet and no singlet. The gauge group has rank two, so there are two independent neutral generators; after breaking one linear combination $Q$ remains and one orthogonal combination becomes the massive $Z$. These facts follow from the field list and the covariant derivative, not from any additional assumption. Finally, the absence of a bare mass term for any connection follows from gauge invariance, and the absence of a scalar cubic follows from hypercharge invariance; both are structural checks on the operator list.

## Standing

This is the Standard Model's electroweak content with the colour and spin-half blocks deleted. The parent list is [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html); the group is [The Symmetry Group SU(2)\_L × U(1)\_Y of the Electroweak Force](the-symmetry-group-su2l-times-u1y-of-the-electroweak-force.html).

## Checks

1. Four vector fields: three $W_{a}$ and one $B$, sixteen real components.
2. One complex doublet: four real fields.
3. Five operators: $F^2$, $B^2$, $|DH|^2$, $H^\dagger H$, $(H^\dagger H)^2$.
4. Four of dimension four, one of dimension two.
5. No bare vector mass and no odd-power scalar term.
6. No colour index, spin-half field, Yukawa coupling or theta term in the list.
7. After breaking the list expands to eleven pieces plus two vector masses.

## Summary

The bosonic electroweak model has four vector fields and one complex scalar doublet of hypercharge $\tfrac12$. The admissible list contains two curvature squares, the scalar kinetic term, the scalar mass operator and the scalar quartic; no other dimension-four invariant exists without colour, spin-half fields or non-renormalisable operators.

The four parameters enter through $g$, $g_{\mathrm Y}$, $\mu^2$ and $\lambda$, traded after the tadpole condition for $g$, $g_{\mathrm Y}$, $v$ and $m_h$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $W_{a,\imath}$, $B_{\imath}$ | The four connections |
| $F_{a,\imath\jmath}$, $B_{\imath\jmath}$ | Their curvatures |
| $H$, $H^\dagger$ | The scalar doublet and its conjugate |
| $D_{\imath}$ | The gauge-covariant derivative |
| $Y_{\mathrm{hch}}$ | Hypercharge of the doublet, $\tfrac12$ |
| $\mu^2$, $\lambda$ | Potential parameters |

## Further Reading

- [The Symmetry Group SU(2)\_L × U(1)\_Y of the Bosonic Electroweak Model](the-symmetry-group-su-2-l-x-u-1-y-of-the-bosonic-electroweak-model-gauge-fields-and-one-scalar-doublet.html). The group and representations.
- [The Census Rule of the Bosonic Electroweak Model](the-census-rule-of-the-bosonic-electroweak-model-three-curvatures-one-scalar-kinetic-and-the-potential.html). The broken-phase count.
- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html). The parent list.
