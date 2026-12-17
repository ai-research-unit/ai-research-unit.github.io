# __The Higgs Mechanism as an Erasure of Information in Biquaternionic Form__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-higgs-mechanism-as-an-erasure-of-information-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The Higgs mechanism is the statement that a local symmetry which is exact in the action can be hidden by the vacuum, and that the hiding is not free. The scalar acquires a vacuum expectation value $\langle|\xi|\rangle = v/\sqrt{2}$; the would-be Goldstone mode of the scalar, which the vacuum makes massless, is absorbed into the connection as its longitudinal polarization; and the connection acquires the mass $M_A =2\pi\,q\,v$. The two events are one event, and the degree-of-freedom count records it: the symmetric phase has $2$ real scalar degrees of freedom and $2$ transverse longitudinal polarisations, the broken phase has $1$ real scalar and $3$ longitudinal polarisations, and the four degrees of freedom are counted the same on both sides.

This article reads that mechanism information-theoretically. The word the title uses is **erasure**, and the article's central claim is that the word is exact in one sense and misleading in another, with the distinction being the whole content.

- The phase of the scalar is **erased from the observable description**. Before the breaking the scalar has two real fields, the radial and the angular; after the breaking the angular field is not an independent physical field, and the observable scalar is a single real field. In this sense a continuous label — the phase on the circle of minima — is removed from the list of things an observable can read.
- The information in the phase is **not destroyed**. It reappears as the longitudinal polarization of the connection, the degree of freedom that a massless vector does not have and a massive vector does. The total count is conserved and the mass $M_A$ is an invariant record of what the vacuum did.

The reason the two statements do not contradict each other is the subject of the companion article on redundancy. The phase of the scalar is a **pure redundant direction**: a rotation of the phase is a local transformation, so two vacua differing by a phase are two descriptions of one configuration. What the Higgs mechanism erases is therefore a redundant label, not a physical degree of freedom. The erasure is of the description; the physics is re-encoded, reversibly, and leaves a record. This is what distinguishes the Higgs mechanism from confinement, the subject of the other companion: confinement removes partonic labels from the asymptotic algebra and leaves no choice of representative that recovers them, whereas the Higgs mechanism removes a redundant coordinate and records its effect in a mass.

The article proceeds as follows. The symmetric phase is set up with its circle of degenerate vacua, and the informational status of the phase is fixed. The erasure is then shown to be the elimination of a redundant direction, with the invariant content of the vacuum isolated. The relocation of the information into the longitudinal mode and the mass is then derived, with the mass coefficient recomputed on a generic connection. The symmetry-breaking map is read as a channel — $*$-unitary on the full degrees of freedom and many-to-one only on the invariant ones — and compared with the loss of confinement and with the redundancy of the orbit. The vacuum is then read as a stable record, in the structure of einselection, and the Landauer comparison is drawn. A ledger separates the framework's own construction from the imports.

$$
\varepsilon=(1,-1,-1,-1)
$$

on these coordinates, the same convention in which the Maxwell density is $-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} F_{\imath\jmath}F_{\imath\jmath}$. Throughout, $c = 1/\sqrt{\epsilon\mu}$ is the speed of light in the medium and $c_0$ its vacuum value. The states of the informational sector are $\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ with $2\,\mathrm{Sc}\tilde{Ϛ}_{\Psi} = 1$, parametrized by the Bloch vector, $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$, $|\vec s_{\Psi}|\leq1$; the relative entropy of two states is $S(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2})$.

## The Symmetric Phase and the Information in Its Vacuum

### Two Real Fields and a Circle of Minima

The framework's scalar is the complex central field $\tilde{Ξ} = \xi\,e_t$, and its invariant content is the single real combination $\xi^*\xi = \mathrm{Sc}[\tilde{Ξ}^{*}\tilde{Ξ}] = |\xi|^2$. Take the potential

$$
V(\xi^*\xi) = \beta\left(\xi^*\xi - \frac{v^2}{2}\right)^2,
\qquad \beta > 0,
$$

whose minimum is the **circle**

$$
|\xi| = \frac{v}{\sqrt{2}} .
$$

Every point of the circle minimizes $V$, and no point is preferred by the action, which is invariant under the central phase $\xi\mapsto \exp(i\theta_{\mathrm{cen}})\xi$. The vacuum is therefore a member of a **degenerate family** parametrized by the phase. Writing

$$
\xi(\tilde{Q}) = \frac{1}{\sqrt{2}}\bigl(v + h(\tilde{Q})\bigr)\exp(\,i\theta_{\mathrm{gld}}(\tilde{Q})),\qquad \theta_{\mathrm{gld}}:=\theta_{\mathrm{fld}}/v,
$$

with $h$ and $\theta_{\mathrm{fld}}$ real, exhibits the two real fields: $h$ the radial fluctuation, with mass $m_h^2 = 2\beta v^2$ from the curvature of the potential, and $\theta_{\mathrm{fld}}$ the angular fluctuation, with no potential term at all. The angle $\theta_{\mathrm{gld}}$ is real because the field and the vacuum value are both real with $v>0$, and it is dimensionless because the two have the same dimension.

### The Informational Status of the Phase

Considered as a classical label, the phase is a continuum: the vacuum family is a circle at every point of spacetime, and a description that resolved $\theta_{\mathrm{fld}}(\tilde{Q})$ point by point would carry the classical information of a function space — a continuum rather than a finite string of bits. If the phase were a physical observable, the choice of one vacuum would **erase** all of it, and the erasure would be a loss of a continuum and not of a record: a field with values on a circle, one at each point of spacetime, reduced to a single number, with no way to recover it from the broken phase.

Two facts of the framework make the actual situation different, and they are the reason the title's word needs the qualification this section supplies.

**The phase is not an observable.** The action is invariant under $\xi\mapsto \exp(i\theta_{\mathrm{cen}})\xi$, and the action of the central phase on a state of the informational sector is trivial. The framework's sharpest statement of this is the one made in the orbit companion: a central phase acts on $\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ by $\tilde{Ϛ}_{\Psi}\mapsto\digamma_{\mathrm{cph}}\tilde{Ϛ}_{\Psi}\digamma_{\mathrm{cph}}^\dagger = |\digamma_{\mathrm{cph}}|^2\tilde{Ϛ}_{\Psi} = \tilde{Ϛ}_{\Psi}$, so it is not merely that no measurement distinguishes the phases — no Hermitian observable is conjugate to the phase at all. The phase is a **non-variable** of the informational sector.

**The invariant content of the vacuum is a single number.** Because $\xi$ is central, the product $\tilde{Ξ}\tilde{Ξ}^{*} = |\xi|^2 e_t$ is the entire invariant content of the vacuum, and it is independent of the phase. This was checked for the generic complex value $\xi = 0.8 - 0.35i$ under phase rotations $\exp(i\theta_{\mathrm{cen}})$ for $\theta_{\mathrm{cen}} = 0.3, 1.7, -2.2$: $\tilde{Ξ}\tilde{Ξ}^{*}$ was unchanged to within $3\times10^{-16}$ in every case. The circle of vacua collapses, for every observable, to the single number $|\xi| = v/\sqrt{2}$.

The two facts together give the article's first accounting. The phase direction carries no physical information, so the erasure of the phase from the observable description erases nothing physical. What the vacuum does carry — the magnitude $v$ — is untouched. The word "erasure" is therefore correct about the description and incorrect about the physics, and the remainder of the article locates the physics that is relocated rather than erased.

## The Flat Directions of the Potential

The information-theoretic interpretation of the erasure is sharpened by the curvature of the potential, which separates the directions of the vacuum into those that are recorded and those that are erased.

### The Hessian at the Minimum

Write the scalar in the two real fields, $\xi = \frac{1}{\sqrt{2}}(v+h)\exp(i\theta_{\mathrm{gld}})$, so that

$$
\xi^*\xi = \tfrac{1}{2}(v+h)^2,
\qquad
V = \beta\left(\tfrac{1}{2}(v+h)^2 - \tfrac{v^2}{2}\right)^2
= \frac{\beta}{4}h^2(2v+h)^2 .
$$

The potential is a function of $h$ alone; the phase $\theta_{\mathrm{fld}}$ does not appear in it. Expanding about the minimum,

$$
V(h) = \beta v^2h^2 + \beta v\,h^3 + \frac{\beta}{4}h^4 ,
$$

so the Hessian at the minimum, in the coordinates $(h,\theta_{\mathrm{fld}})$, is

$$
\boxed{\;H = \begin{pmatrix} \partial^2V/\partial h^2 & \partial^2V/\partial h\partial\theta_{\mathrm{fld}} \\[2pt] \partial^2V/\partial\theta_{\mathrm{fld}}\partial h & \partial^2V/\partial{\theta_{\mathrm{fld}}}^2 \end{pmatrix}_{h=\theta_{\mathrm{fld}}=0}
= \begin{pmatrix} 2\beta v^2 & 0 \\ 0 & 0 \end{pmatrix}\;}.
$$

The Hessian has rank one. The **massive direction** is the radial one, with $m_h^2 = 2\beta v^2$; the **flat direction** is the phase, with zero curvature. This was recomputed by finite differences: at $\beta = 1$ and $v = 1.3$, the second derivative of $V$ along $h$ came out as $3.38000000$ against the prediction $2\beta v^2 = 3.38000000$, while the curvature along $\theta_{\mathrm{fld}}$ is identically zero for every value of $\theta_{\mathrm{fld}}$, because $V$ does not depend on it.

### The Count of Records and the Count of Erased Labels

The rank of the Hessian and the dimension of its kernel are the two numbers the informational interpretation needs.

- The **rank** is the number of directions with a restoring force, hence the number of massive fields: here $1$, the radial mode. These are the directions in which the vacuum **records** a value — the mass is the record, and it is the same for every point of the vacuum family.
- The **kernel** is the number of flat directions, hence the number of would-be Goldstone modes: here $1$, the phase. These are the directions **erased** from the observable description, because they are the coordinates along which the vacuum is degenerate.

For a general breaking of a group $G$ to a subgroup $H$, the count is the standard one of the Goldstone theorem. The number of flat directions, and hence of erased labels, equals the number of broken generators, $\dim(G/H)$; for the abelian model $G = \mathrm{U}(1)$ and $H = 1$, so $\dim(G/H) = 1$. The same number counts the connections that become massive, since each broken generator supplies one, so the connection masses stand in bijection with the erased labels. The count of massive *scalar* directions is a different number: it is the number of real scalar components less the number of Goldstone modes, so $2 - 1 = 1$ for the abelian model — the single radial mode. The abelian model displays a coincidence of the two counts, not a general rule: a complex doublet in the electroweak pattern, where three generators are broken, leaves $4 - 3 = 1$ massive scalar direction against three erased labels. What a general breaking leaves as its record is therefore not one number but the connection mass matrix together with the masses of the surviving scalars, and the open question of the non-abelian case is exactly whether the ranks of those matrices carry the same information here as they do in standard field theory.

The important point for the erasure interpretation is that the flat direction is not merely unrecorded but **unrecordable**: a flat direction has no curvature, so no restoring force and no mass, and a redundant coordinate has no observable, so no measurement. The two properties coincide because the phase is both flat in the potential and a redundant direction, and it is their coincidence that makes the erasure costless.

## The Erasure as the Elimination of a Redundant Direction

### The $*$-Unitary-Local Transformation

The elimination of the phase is an explicit local transformation. With the parametrization above, choose

$$
\Gamma(\tilde{Q}) = -\,\frac{1}{2\pi q\,v}\,\theta_{\mathrm{fld}}(\tilde{Q}),
$$

so that the covariant phase factor is $\exp(i\theta_{\mathrm{cph}}) = \exp(-i\theta_{\mathrm{gld}})$ and

$$
\xi \;\longmapsto\; \exp(i\theta_{\mathrm{cph}})\xi = \tfrac{1}{\sqrt{2}}(v+h)\exp(i\theta_{\mathrm{gld}})\exp(-i\theta_{\mathrm{gld}}) = \tfrac{1}{\sqrt{2}}(v+h),
$$

Here $\theta_{\mathrm{cph}}:=q\,2\pi\Gamma$ is the connection angle: the charge $q$ and the phase function $\Gamma$ are real, so the exponent is $i$ times a real number and the link is a phase of modulus one.

real. This is the **unitary fixing condition** of the abelian model. In it the scalar is a single real field $h$, and the angular field $\theta_{\mathrm{fld}}$ has been removed from the scalar. The removal is effected entirely by a local transformation, which is what makes the erased object a redundant label: it is the coordinate along the orbit of the vacuum, and the orbit's information content was fixed in the companion article to be nil.

### What the Transformation Does to the Connection

The same local transformation shifts the connection,

$$
A_{2,\imath} = A_{\imath} - \partial/\partial R_{\imath}\,\Gamma = A_{\imath} +\frac{1}{2\pi q\,v}\,\partial/\partial R_{\imath}\,\theta_{\mathrm{fld}} ,
$$

so that the combination

$$
\mathcal{A}_{\imath} := A_{\imath} +\frac{1}{2\pi q\,v}\,\partial/\partial R_{\imath}\,\theta_{\mathrm{fld}}
$$

is invariant, and the mass term of the next section depends on it rather than on $A_{\imath}$ alone. The two terms are not separately physical. What appears as the removal of one field and the shift of another is a single local transformation; the erasure of $\theta_{\mathrm{fld}}$ and the modification of $A_{\imath}$ are the same operation seen from the two ends.

This is the precise sense in which the Higgs mechanism **uses** the redundancy rather than suffering it. In the companion article on the orbit the redundancy was an inert overcompleteness: many descriptions, one configuration, no physical consequence. Here the redundancy is exploited: the phase is a coordinate along the orbit, the transformation that removes it shifts the connection by a gradient, and the shifted connection is the one whose kinetic term produces a mass. The erasure is the act of spending the redundancy.

## Where the Information Goes: The Longitudinal Mode and the Mass

### The Degree-of-Freedom Balance

The accounting is a count of real, on-shell degrees of freedom in four dimensions, and it was set out in full in the physics companion; it is recalled here in the informational interpretation.

| Phase | Scalar | Connection | Total |
|---|---|---|---|
| Symmetric, $\langle\tilde{Ξ}\rangle = 0$ | $2$ real, massless | $2$ transverse (massless) | $4$ |
| Broken, $\langle\lvert\xi\rvert\rangle = v/\sqrt{2}$ | $1$ real (radial $h$), massive | $3$ ($2$ transverse $+1$ longitudinal) | $4$ |

The balance $2+2 = 1+3$ is the conservation statement. One scalar mode ceased to be an independent physical field, and one longitudinal polarisation was gained, and the two events are the same event. Nothing was created and nothing destroyed: the Goldstone mode was **moved**, and it moved into the connection as the longitudinal polarization. In information-theoretic terms the balance is a conservation of the number of local physical degrees of freedom, and it is the reason the article says "relocation" rather than "loss".

### The Mass as the Invariant Record

The physical content of the relocation is the mass, and its derivation is the derivation of a record. At the constant vacuum $\xi = v/\sqrt{2}$ — that is, in the unitary fixing condition of the previous section, in which $\mathcal{A}_{\imath} = A_{\imath}$ — the ordinary derivative vanishes and the covariant derivative is proportional to the connection,

$$
D_{\imath}\xi\Big|_{\mathrm{vac}} =2\pi\,i\,qA_{\imath}\frac{v}{\sqrt{2}},
$$

so the invariant kinetic term becomes a quadratic form in the connection,

$$
-\,\sum_{\imath,\jmath} g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)\Big|_{\mathrm{vac}}
= -\,\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}\,\sum_{\imath,\jmath} g_{\imath\jmath}A_{\imath}^*A_{\jmath}
= -\,\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}\,\mathrm{Sc}\!\left(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}\right),
$$

the last step using the material-sector reality condition $\tilde{A}_{\Phi}\in\mathbb{B}_{\Phi}$, which makes $\sum_{\imath,\jmath}g_{\imath\jmath}A_{\imath}^*A_{\jmath} = A_0^2+\vec A^2 = \mathrm{Sc}(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}) = \langle\tilde{A}_{\Phi},\tilde{A}_{\Phi}\rangle_{\natural}$ — the two sides would differ for a connection with four unconstrained complex components, so the reality condition is what lets the covariant-derivative form and the biquaternion form be identified. Comparing with the Proca normalization $-\tfrac12 M_A^2\,\langle\tilde{A}_{\Phi}\rangle_{\natural}$ gives the mass

$$
\boxed{\;M_A^2 =(2\pi)^{2} q^{2}\,v^{2},
\qquad
M_A =2\pi\,q\,v\;}.
$$

This was recomputed by two independent routes on an explicit non-axis-aligned connection, $A_0 = 0.37i$, $A_1 = 0.82$, $A_2 = -0.51$, $A_3 = 0.29$ — with $A_0$ imaginary and $A_1,A_2,A_3$ real, as $\tilde{A}_{\Phi}\in\mathbb{B}_{\Phi}$ requires — at the generic parameter values $\kappa = 2\pi\,q= 0.7$ and $v = 1.3$. Directly from $-\sum_{\imath,\jmath}g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)$ at the vacuum the kinetic density was $-0.3642397850$; independently, the biquaternion prediction $-\tfrac12\kappa^2v^2\,\langle\tilde{A}_{\Phi}\rangle_{\natural}$ was $-0.3642397850$ as well. The two routes agree to all digits and confirm $M_A^2 =(2\pi)^{2} q^{2}\,v^{2}$, with $2\pi\,qv= 0.910000$. The mass is invariant, because it is read from an invariant term; the phase is invisible in it, because it depends only on $v$.

The informational interpretation is that the mass is the **record** of the breaking. The vacuum family is a circle, but every member yields the same $v$, hence the same mass. The information that survives is a single invariant number; the phase information that the erasure removed was never physical, and the physical information that the breaking produced is $v$, recorded in $M_A$ and in $m_h$. This is a compression of the description, not a loss of physics.

## The Symmetry-Breaking Map as a Channel

### $*$-Unitary on the Full Degrees of Freedom

On the full degrees of freedom the passage from the symmetric to the broken description is reversible. The local transformation that eliminates $\theta_{\mathrm{fld}}$ is implemented by a $*$-unitary (the central phase $\exp(i\theta_{\mathrm{cph}})$), and on the state space of the combined scalar-and-representative system it acts by conjugation. Relative entropy is invariant under such a map,

$$
\boxed{\;S\bigl(U\tilde{Ϛ}_{\Psi,1}\,U^\dagger \,\big\|\, U\tilde{Ϛ}_{\Psi,2}\,U^\dagger\bigr) = S(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2})\;},
$$

which was checked on explicit superpositions: with the Bloch vectors $\vec s_{\Psi} = (0.41,-0.52,0.23)$ and $\vec s = (-0.33,0.61,0.47)$ and a rotation by $2.0$ radians about the axis $(0.55,0.31,-0.77)$ — a generic $*$-unitary of the informational sector; the central phase itself acts on $\mathbb{B}_{\Psi}$ by $|\digamma_{\mathrm{cph}}|^2 = 1$, so for the re-encoding proper the invariance is immediate — the relative entropy took the same value $1.375407856007$ before and after the rotation, agreeing to machine precision. So no distinguishability between states is destroyed by the re-encoding in which the Goldstone mode is absorbed. The relocation is information-preserving on the full description.

### Many-to-One on the Observable Description

Restricted to the invariant observables, the map is not invertible. The phase is projected out — it is the coordinate along the orbit, and the orbit's observables cannot see it — so distinct full descriptions that differ by a phase give the same observable content. This is the same fibre structure the orbit companion analysed: the observable description is a quotient by the orbit, and the map from full descriptions to observable ones is many-to-one on that fibre.

The two statements are not in tension; they are the two sides of the quotient. The symmetry-breaking map is **$*$-unitary on the total space and many-to-one on the base**. Its information loss is exactly the information in the fibre, which is zero because the fibre is an orbit. The apparent erasure is the quotient map, and its kernel carries no physical information — which is the article's answer to the title.

### Comparison with Loss and with Redundancy

The three cases can now be stated in one place.

- **Redundancy** (companion: orbit). The fibre is an orbit, non-trivial as a set but carrying no physical information; a representative recovers the configuration. Nothing is erased. This is the structure of the Higgs phase before the breaking, and it is what the mechanism exploits.
- **Loss** (companion: confinement). The fibre of the physical map is non-trivial and its elements are distinct partonic configurations that the asymptotic algebra cannot see; no choice of representative recovers them, and no record survives. This is genuine erasure with a non-trivial kernel.
- **Relocation** (this article). The fibre is an orbit — hence carries no physical information — but the mechanism's action on it produces a physical record, the mass, and the count of degrees of freedom is conserved. Nothing physical is erased, and something physical is recorded.

The test that separates relocation from loss is whether the erasure leaves an invariant record. The Higgs mechanism does: the mass $M_A$ and the scalar mass $m_h$ are the record. Confinement does not: the triplet index of an individual parton leaves no asymptotic record at all. And the test that separates relocation from mere redundancy is whether the erasure has any physical consequence: the orbit alone has none, while the Higgs mechanism's exploitation of it gives the connection a mass.

## The Vacuum as a Stable Record

### Einselection and the Pointer Variable

The broken vacuum is a **stable record**: a definite value of $|\xi|$, a definite mass spectrum, and a definite set of invariant observables. The phase and the radial field together form the two real variables of the scalar; the vacuum makes one of them ($h$) massive and the other ($\theta_{\mathrm{fld}}$) a redundant coordinate. The massive variable is the one whose measurement is stable; the redundant coordinate is the one that no measurement distinguishes. This is the structure of **einselection**: a preferred, stable set of variables — the pointer variables — emerges, and the complementary variables lose their sharpness. The closest written model in the corpus is the article on decoherence as idempotent projection, and the analogy is worth stating carefully.

- In decoherence, the pointer basis is selected by the interaction with an environment, and the off-diagonal coherences decay because the environment records them.
- Here, the stable variables are selected by the structure and the potential: the radial mode is stable because it is massive and invariant, and the phase is not a variable at all because it is representative. No environment is involved; the selection is by the vacuum.

The formal structure is shared — a preferred subalgebra, an idempotent-looking reduction of the description — but the mechanism is different. In one case an environment hides the information in correlations that exist; in the other there is no environment and the hidden variable is a redundant coordinate.

### The Landauer Comparison

The word erasure has a precise meaning in the thermodynamics of computation, and it is worth drawing the comparison explicitly. **Landauer's principle** states that the erasure of one bit of information in a system in contact with a heat bath at temperature $T$ dissipates at least $T\ln2$ of heat: erasing a record has a thermodynamic cost, because the information must go somewhere.

The Higgs mechanism's erasure does not incur that cost, and the reason is the article's thesis. The object erased is a **redundant coordinate**, not a record. A redundant coordinate is not the kind of thing that must go somewhere; it was never a physical degree of freedom, and the "erasure" of a redundant coordinate is a change of description, not a physical process. What the mechanism does to the physical degrees of freedom is to **re-encode** them: the longitudinal mode is physical and exists in both descriptions, as the absorbed Goldstone mode before the choice of representative and as the third polarization after it. Re-encoding is reversible and costs no heat. The apparent paradox — a continuous label erased at no thermodynamic cost — dissolves once the label is identified as a coordinate along an orbit rather than a bit of record.

One consequence is worth recording as a caution. If the phase were a *physical* (global) variable rather than a redundant coordinate, then the apparent erasure would be the **reset of a record** — a map taking the variable to a standard value whatever its prior value, which is exactly the operation Landauer's principle prices — and the mechanism would be genuinely dissipative. The framework's scalar is central and the phase is made local, so this is not the case; the phase joins the orbit, and the orbit is where physical information is not. The erasure is free because it erases nothing.

## What the Framework Supplies and Does Not Supply

**Supplied by the algebra, and recomputed here.** The complex central scalar $\tilde{Ξ} = \xi e_t$ with its single invariant combination $\xi^*\xi$, checked to be invariant under phase rotations; the degenerate circle of vacua and the $*$-unitary representative elimination of the phase by a local transformation, which is the redundancy the mechanism spends; the identification of the phase as the coordinate along that orbit, so that the relocation of the Goldstone mode into the longitudinal polarization is a relocation of a redundant direction; the Proca mass with $M_A^2 =(2\pi)^{2} q^{2}\,v^{2}$, recomputed on a generic connection and a generic parameter set; and the invariance of the relative entropy under the $*$-unitary re-encoding, checked on generic states. The informational reading — erasure of a redundant coordinate, conservation of the physical content, the mass as the record — is the article's interpretation, and it is the framework's own because the phase is central.

**Transcribed from standard physics.** The Higgs mechanism itself; the Goldstone theorem, the count of would-be Goldstone bosons, and the degree-of-freedom balance $2+2 = 1+3$; the unitary fixing condition; the Proca mass form; the identification of the longitudinal polarization; and Landauer's principle. The physics companion derives the mechanism; this article reads it.

**Not supplied.** A non-abelian or electroweak Higgs mechanism: the framework's scalar is a singlet of the $\mathrm{SU}(2)$ factor and a central scalar cannot break $SU(2)$; there is no electroweak doublet, no hypercharge assignment, and no constructed Yukawa coupling to the chiral fermions. The mass of the radial mode depends on the potential's coefficient $\beta$, which the framework does not fix. And there is no empirical consequence distinguishing the interpretation from standard scalar electrodynamics. These gaps are the physics companion's, and they are inherited here unchanged.

**Companion articles.** The construction rests on the following written articles of the series.

- Companion article *The Higgs Mechanism in Biquaternionic Form*, for the physics of the mechanism, the potential, the Proca mass, the Goldstone count, and the non-abelian gap.
- Companion article *The Minimal Coupling in Biquaternionic Form*, for the central complex scalar, the local central phase, and the connection.
- Companion article *The Covariant Derivative and Connection in Biquaternionic Form*, for the covariant derivative at the vacuum and the covariant square.
- Companion article *Non-Abelian Connections in Biquaternionic Form*, for the $\mathrm{SU}(2)$ factor, the adjoint law, and the reality-condition gap.
- Companion article *Chiral Fermions in the Biquaternion Framework*, for the value selection rule and the unconstructed Yukawa coupling.
- Companion article *Decoherence as Idempotent Projection*, for the idempotent-projection model of a stable preferred description.
- Companion article *Relative Entropy and the Biquaternion Framework*, for the relative entropy and its invariance under $*$-unitary re-encoding.
- Companion article *Redundancy and the Information in the Orbit in Biquaternionic Form*, for the redundancy that this article's mechanism exploits.
- Companion article *Confinement and the Loss of Partonic Information in Biquaternionic Form*, for the genuine loss that this article's relocation is contrasted against.

## Open Questions

1. **An information-theoretic mass formula.** The mass is the record of the erasure. Is there a framework-internal functional — an entropy, or a relative entropy between the symmetric and broken descriptions — whose extremization or whose value yields $M_A^2 =(2\pi)^{2} q^{2}\,v^{2}$? No such functional is known.

2. **The count as a channel invariant.** The balance $2+2 = 1+3$ is a conservation of the count of local degrees of freedom. Is it the statement that, for a natural channel modelling the map, the input and the output carry the same information about the physical degrees of freedom, and if so, which channel? No such channel is identified here.

3. **The non-abelian relocation.** For a non-abelian breaking the number of absorbed Goldstone modes equals the number of broken generators, and the record is a mass matrix rather than a mass. Does the informational interpretation — erasure of an orbit, conservation of the total, an invariant record — extend to the mass matrix, and can the framework supply the non-singlet scalar that would make the question concrete?

4. **Landauer and the redundant coordinate.** The article argues that erasing a redundant coordinate costs nothing because the coordinate is not physical. Is there a framework-internal statement of this — an "information" of an orbit that is exactly zero, in the sense that the states of any two of its members are equal, so their relative entropy vanishes — and does it extend to the non-abelian orbit?

5. **The vacuum as a record and the arrow of time.** The Higgs vacuum is a stable record selected by the structure rather than by an environment. Does the record structure have any dynamical content — a relaxation, a selection time — or is the vacuum selection in the framework purely kinematical, as it appears here?

6. **Empirical content.** As everywhere in the framework, no prediction distinguishing the interpretation from standard scalar electrodynamics is derived. The mechanism is standard; the interpretation is the framework's.

## Summary

The Higgs mechanism hides a local symmetry in the vacuum, gives the connection the mass $M_A =2\pi\,q\,v$, and absorbs the would-be Goldstone mode as the longitudinal polarization. Read information-theoretically, it is an **erasure** of a redundant label and a **relocation** of physical content, not a loss.

The erased object is the phase of the scalar. It is a coordinate on the circle of degenerate vacua, $|\xi| = v/\sqrt{2}$, but it is a **representative** coordinate: the central phase acts trivially on the informational sector, so no Hermitian observable is conjugate to it, and the invariant content of the vacuum is the single number $|\xi| = v/\sqrt{2}$, checked to be independent of the phase. A local transformation removes the phase from the scalar and shifts the connection by a gradient, and the combination $A_{\imath} + (\frac{1}{2\pi q\,v})\partial/\partial R_{\imath}\,\theta_{\mathrm{fld}}$ is what the mass term depends on. The erasure of the phase and the shift of the connection are one operation, which is why the mechanism is best described as *using* the redundancy rather than suffering it.

The relocated content is the longitudinal mode, and the record is the mass. The degree-of-freedom count balances, $2+2 = 1+3$: one scalar mode became the third longitudinal polarisation, and nothing was created or destroyed. The mass $M_A^2 =(2\pi)^{2} q^{2}\,v^{2}$ was recomputed on a generic connection and a generic parameter set, and the relative entropy was shown to be invariant under the $*$-unitary re-encoding. On the full degrees of freedom the symmetry-breaking map is $*$-unitary and information-preserving; on the invariant observables it is many-to-one, with the fibre being the orbit — whose information content is zero. The erasure is the quotient map, and its kernel is an orbit.

This distinguishes the mechanism from the two neighbours. Unlike confinement, which removes partonic labels from the asymptotic algebra with no record surviving, the Higgs mechanism leaves an invariant record, the mass, and conserves the total count. Unlike a bare orbit, which has no physical consequence, the exploitation of the orbit generates the mass. The vacuum is then a stable record in the structure of einselection — the radial variable massive and observable, the phase a redundant coordinate — and the erasure costs no heat, in contrast with Landauer's principle, precisely because the object erased is a redundant coordinate rather than a bit of record. The mechanism's own construction is standard and is imported; the informational interpretation is the framework's, and it rests on the framework's central scalar.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H} \cong M_2(\mathbb{C})$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_x \vec e_y = \vec e_z$ |
| $i$ | Scalar imaginary, $i^2 = -1$, central |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Material and informational sectors |
| $\mathbb{B}_{C} = \mathrm{span}_\mathbb{R}\{e_t, ie_t\}$ | Centre; the complex scalar subspace |
| $\tilde{Ξ} = \xi\,e_t \in \mathbb{B}_{C}$ | Complex central scalar |
| $\xi^*\xi = \mathrm{Sc}[\tilde{Ξ}^{*}\tilde{Ξ}] = \lvert\xi\rvert^2$ | Invariant content of the scalar |
| $V = \beta(\xi^*\xi - v^2/2)^2$ | Potential; minimum the circle $\lvert\xi\rvert = v/\sqrt{2}$ |
| $v$ | Vacuum expectation value; the invariant record of the breaking |
| $h,\ \theta_{\mathrm{fld}}$ | Radial and angular (would-be Goldstone) fields |
| $m_h^2 = 2\beta v^2$ | Radial-mode mass |
| $\tilde{A}_{\Phi}\in\mathbb{B}_{\Phi}$, $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ | Connection and transformation law |
| $D_{\imath} = \partial/\partial R_{\imath} + i\kappa A_{\imath}$, $\kappa =2\pi\,q$ | Covariant derivative and coupling |
| $\varepsilon=(1,-1,-1,-1)$ | Coordinate signs for contractions |
| $\Gamma = -(\frac{1}{2\pi q\,v})\theta_{\mathrm{fld}}$ | Phase function of the unitary fixing condition |
| $\mathcal{A}_{\imath} = A_{\imath} + (\frac{1}{2\pi q\,v})\partial/\partial R_{\imath}\,\theta_{\mathrm{fld}}$ | Invariant combination carrying the mass |
| $M_A^2 =(2\pi)^{2} q^{2}\,v^{2}$, $M_A =2\pi\,q\,v$ | Connection (Proca) mass; the record |
| $-\tfrac12 M_A^2\,\langle\tilde{A}_{\Phi}\rangle_{\natural}$ | Proca mass term |
| $2+2 = 1+3$ | Degree-of-freedom balance; conservation |
| $S(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2})$ | Relative entropy; invariant under the re-encoding |
| $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$, $\lvert\vec s_{\Psi}\rvert\leq1$ | State of the informational sector (Bloch ball) |
| $T\ln2$ | Landauer cost of erasing a physical bit (not incurred here) |
| $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi)=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*}) = 2\langle\tilde{Ϛ}_{\Psi},\tilde H_{\Psi,\mathrm{ham}}\rangle_{*}$ | Trace reading of the Hermitian form; $2\,\mathrm{Sc}(e_t) = 2$ |
| $c = 1/\sqrt{\epsilon\mu}$, $c_0$ | Speed of light in the medium; in vacuum |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |

## Further Reading

- Peter W. Higgs, "Broken Symmetries and the Masses of Gauge Bosons," *Physical Review Letters* **13** (1964) 508–509, for the mechanism and the connection mass.
- F. Englert and R. Brout, "Broken Symmetry and the Mass of Gauge Vector Mesons," *Physical Review Letters* **13** (1964) 321–323, for the independent formulation.
- Jeffrey Goldstone, Abdus Salam, and Steven Weinberg, "Broken Symmetries," *Physical Review* **127** (1962) 965–970, for the Goldstone theorem and the massless mode.
- Steven Weinberg, "A Model of Leptons," *Physical Review Letters* **19** (1967) 1264–1266, for the electroweak realization and the doublet structure the framework lacks.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. II: Modern Applications* (Cambridge, 1996), for the abelian and non-abelian Higgs mechanism, the unitary fixing condition, and the degree-of-freedom count.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the Proca mass, the absorbed Goldstone mode, and the counting of polarizations.
- T. Kugo and I. Ojima, "Local Covariant Operator Formalism of Non-Abelian Gauge Theories and Quark Confinement Problem," *Progress of Theoretical Physics Supplement* **66** (1979) 1–130, for the quartet mechanism and the statement that the Goldstone modes are unphysical in a covariant fixing condition.
- Rolf Landauer, "Irreversibility and Heat Generation in the Computing Process," *IBM Journal of Research and Development* **5** (1961) 183–191, for the thermodynamic cost of erasing a bit.
- Charles H. Bennett, "The Thermodynamics of Computation — A Review," *International Journal of Theoretical Physics* **21** (1982) 905–940, for reversible computation, erasure, and the distinction between re-encoding and dissipation.
- Wojciech H. Zurek, "Decoherence, einselection, and the quantum origins of the classical," *Reviews of Modern Physics* **75** (2003) 715–775, for einselection and the emergence of a preferred, stable set of variables.
- Huzihiro Araki, "Relative entropy of states of von Neumann algebras," *Publications of the Research Institute for Mathematical Sciences* **11** (1976) 809–833, for relative entropy and its invariance under $*$-unitary conjugation.
- M. Ohya and D. Petz, *Quantum Entropy and Its Use* (Springer, 1993), for the entropy-theoretic background used in the channel interpretation.
