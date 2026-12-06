# A Pure SU(4) Model: Four Lines, Fifteen Generators, and the Coefficient $34/3$

*Status of this note.* The $\mathrm{SU}(4)$ case of the comparison, and the one the corpus actually uses above $M_{\mathrm{VR}}$. It is written here as **pure $\mathrm{SU}(4)$**: one carrier, one group, one coupling, no second factor and no ungauged copy index promoted to a factor. The fermion number is not derived from the group — $\mathrm{SU}(4)$ admits any number of $\mathbf4\oplus\bar{\mathbf4}$ pairs — so the note separates what the group fixes from what the model declares, and it is explicit about which row is which.

## What the Model Is

| element | content |
| --- | --- |
| carrier | $\mathbb C^4$, four lines |
| group | $\mathrm{SU}(4)$, the unitary group of the carrier |
| algebra | $\mathfrak{su}(4)$, fifteen real dimensions, rank $3$ |
| gauge fields | fifteen, the adjoint |
| coupling | one, $g_4$ |
| fermions | four Dirac, i.e. eight Weyl in $4(\mathbf4\oplus\bar{\mathbf4})$ |
| scalars | one Hermitian $4\times4$, i.e. $N^2=16$ real entries |
| factors | none |

The carrier is four lines and the group is its full unitary group. There is no second factor, and nothing in the construction needs one: the weak structure of the corpus is supplied by a two-valued label carried *by* the quartet, not by a product group. That is what "pure" means here — one simple group — and it is worth separating from "pure Yang–Mills", which would mean no matter at all.

## The Fifteen, and Where They Come From

$$
\mathfrak{su}(4)=\{K\in M_4(\mathbb C):K^{*}=-K,\ \operatorname{tr}K=0\},
\qquad \dim_{\mathbb R}=16-1=15 .
$$

Fifteen generators, rank three, so three simultaneously diagonal directions and a Cartan subalgebra of dimension three. The adjoint is the antisymmetric part of the tensor square modulo the trace, $\mathbf{15}=\mathbf4\wedge\bar{\mathbf4}$, so the gauge fields and the matter are built from the same module — but the identification is not the $\mathrm{SU}(2)$ accident, where the adjoint *is* the symmetric square of the fundamental.

**Two index facts used everywhere below.**

$$
T(\mathbf4)=\tfrac12,\qquad T(\mathbf{15})=C_A=4,\qquad T(\mathbf1)=0 .
$$

The Dynkin index of the adjoint equals the Casimir, which is why the scalar's index is a group constant and the fermion's is not.

## What the Group Acts On

**The fundamental is complex, so the conjugate is a second module.** $\mathbf4\not\cong\bar{\mathbf4}$, and a single $\mathbf4$ is anomalous: the cubic index is $+1$ while the conjugate carries $-1$.

| condition | status in $\mathrm{SU}(4)$ |
| --- | --- |
| cubic anomaly $\sum T^{abc}$ | cancels only for equal $\mathbf4$ and $\bar{\mathbf4}$ counts |
| $\mathrm{SU}(4)^{3}$ with one $(\mathbf4\oplus\bar{\mathbf4})$ | $1(+1)+1(-1)=0$ |
| global anomaly $\pi_4(\mathrm{SU}(4))$ | $0$: nothing beyond the cubic trace |
| mixed $\mathrm{U}(1)$ | absent: one factor, nothing to mix with |

So the minimal legal content is one $\mathbf4\oplus\bar{\mathbf4}$, which is two Weyl fields — one Dirac field. **Four Dirac fields is four times the minimum**, and that factor is a declaration, not a group result. It is what makes the primordial phase what it is, and the honest statement of it is: $\mathbf4\oplus\bar{\mathbf4}$ per Dirac field, taken four times.

**The count, both ways of writing it.**

$$
8\ \text{Weyl}\times 2\ \text{states}=16\ \text{states}
=4\ \text{Dirac}\times 4\ \text{states},
$$

and the colour is not multiplied in a second time: it is carried by $N_f=4$ in the coefficient. Multiplying it in gives $8\times2\times4=64$ states.

Off shell each Weyl field is two complex, four real, components, so the eight fields are $8\times4=32$ real fermionic components, and the Dirac equation halves them to the sixteen states above. Multiplying the colour index in as well would give $64$ off shell and $32$ on shell, which is the convention these notes do not use.

## The Scalar Sector

One Hermitian $4\times4$ matrix is $\mathbf{15}\oplus\mathbf1$ under the group: the traceless part is the adjoint, the trace is the singlet. Sixteen real entries, and the index is

$$
T_Sn_s\equiv\sum_{i\ \text{real scalars}}T(R_i)=T(\mathbf{15})+T(\mathbf1)=4+0=4 .
$$

The singlet contributes nothing, so the whole scalar weight is the adjoint's. This matters for the coefficient and for nothing else: the singlet is what carries the mass parameter and the vacuum, and it is invisible to the beta function.

## Mass Status Above $M_{\mathrm{VR}}$

The counts above say how many fields there are. This section says which of them are massive, which is a different question with three different answers.

| sector | count | spin | mass above $M_{\mathrm{VR}}$ | verdict | ground |
| --- | --- | --- | --- | --- | --- |
| connections $A_{\imath}$ | $15$ | $1$ | $0$ | **forbidden** | the local shift contributes a term linear in $A$ |
| Weyl fields $\xi$ | $8$ ($16$ states) | $\tfrac12$ | $0$ | **declined** | $\mathbf4\otimes\bar{\mathbf4}\supset\mathbf1$, so $m$ is allowed and set to zero |
| scalar $\Xi$ | $16$ | $0$ | $\neq0$ | **permitted, twice** | two quadratic invariants, neither excluded |

The three verdicts are of three kinds and must not be merged. The vector's zero is a theorem: no coefficient restores it, because $\tfrac12m^2A_aA_a$ is a group singlet and not a gauge singlet, and the inhomogeneous shift $A\to UAU^{\dagger}+\tfrac{i}{g_4}U\partial U^{\dagger}$ produces a linear piece no quadratic term cancels. The fermion's zero is a choice, because the singlet exists and only the coefficient is missing. The scalar's mass is the absence of any obstruction: it is a Lorentz scalar, no shift touches it, and no locality argument applies.

**The two scalar masses.** With $\Xi=\Xi_0+\tfrac14(\operatorname{tr}\Xi)\mathbb1$,

$$
\operatorname{tr}\Xi^2=\operatorname{tr}\Xi_0^2+\tfrac14\bigl(\operatorname{tr}\Xi\bigr)^{2},
\qquad
m^2_{\mathbf{15}}=\mu_\Xi,\qquad
m^2_{\mathbf1}=\mu_\Xi+4\mu_s .
$$

The four is $\operatorname{tr}\mathbb 1$. So the sixteen components carry **two** masses and not sixteen: fifteen degenerate at $\mu_\Xi$ and the trace split upwards by $4\mu_s$, so the singlet is strictly heavier whenever $\mu_s>0$. Both are parameters; the corpus computes neither, and no field redefinition removes the ratio $\mu_s/\mu_\Xi$.

**Why fifteen of the sixteen are equal, and the sixteenth is not.** The mass matrix is a group-invariant quadratic form in the field, and the invariant ring has exactly two quadratic monomials, so it is a combination of two orthogonal projectors and has one eigenvalue per irreducible block:

$$
M^2=\mu_\Xi\,P_{\mathbf{15}}+(\mu_\Xi+4\mu_s)\,P_{\mathbf 1},
\qquad
P_{\mathbf{15}}\Xi=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1,
\quad
P_{\mathbf 1}\Xi=\tfrac14(\operatorname{tr}\Xi)\mathbb 1 ,
$$

with $P_{\mathbf{15}}P_{\mathbf 1}=0$, $\operatorname{tr}P_{\mathbf{15}}=15$, $\operatorname{tr}P_{\mathbf 1}=1$. The fifteen are degenerate *because* nothing exists that could split them: a spread would need a second invariant quadratic in the adjoint channel, and $\operatorname{tr}\Xi_0^2$ is the only one. So "fifteen similar masses" is not a coincidence to be explained but a count of invariants — the group makes the degeneracy and the singlet monomial makes the single exception.

The degeneracy is also exact beyond the classical level, which is worth stating because a generic scalar mass matrix is not. The counterterms are built from the same two monomials, since no others exist, so the one-loop correction is again a combination of the same two projectors: $\mu_\Xi$ and $\mu_s$ run, and the fifteen never acquire an internal spread. There is no operator in the theory that can tell one adjoint direction from another, and that is the sharpest thing the scalar sector says about its own spectrum.

The split that does exist is $4\mu_s$, and nothing makes it small. $\rho=\mu_s/\mu_\Xi$ is free, so the singlet sits anywhere from degenerate at $\rho=0$ to hierarchically heavy at $\rho\gg1$; what is guaranteed is only that the separation is one number rather than a hierarchy of fifteen. With the two coefficients taken of the same order the ratio is at most $\sqrt5=2.24$, and the corpus computes neither coefficient. The direction is fixed even so: $\mu_s>0$ puts the singlet above the fifteen at every scale, because the trace couples to all four lines with one sign and so is the coherent combination. [The comparison](su-comparison.html) §8 puts the general-$n$ form and the two normalisation traps beside this.

**What the restructuring leaves.** The six broken generators eat six real components, by Goldstone's theorem, and the count closes:

$$
16=\underbrace{6}_{\text{eaten at }M_{\mathrm{VR}}}+\underbrace{10}_{8+1+1\ \text{surviving}} .
$$

The ten are the octet $\mathbf8_0$, one singlet from the trace of the $3\times3$ block, and one from the $(4,4)$ entry; the radial mode is one combination of the two singlets. Above $M_{\mathrm{VR}}$ none of that has happened, so all sixteen are physical and massive.

**Why the fermion mass is zero, in order of strength.** (i) **The predicted ratio requires it.** The Yukawa is $\sum_\alpha y\,\bar\xi_\alpha\Xi\xi_\alpha$, so with $\Xi\to v\operatorname{diag}(-3,1,1,1)$ the mass matrix is $M=yvD+m\mathbb1$ and its eigenvalues give the ratio $(3yv-m)/(yv+m)$. Only $m=0$ leaves the ratio at the fixed value $3$; a nonzero bare mass turns the sector's one prediction into a function of an unmeasured ratio. (ii) The observed spectrum is the constraint: at the corpus's bound on $M_{\mathrm{VR}}$ a Dirac mass at the primordial scale sits some nine orders above the electron's ($m_1/m_e=4.9\times10^{8}$ in the mass article), and higher still if the scale is higher. So $m=0$ is one number where a small $m$ would be a coincidence. (iii) The Yukawa channel already carries the mass and contributes nothing at $\langle\Xi\rangle=0$, so the bare $m=0$ leaves the phase one source of fermion mass rather than two. (iv) The group does not care either way, because the content is vector-like. (v) Above the scale there is no flavour structure for $m$ to have.

**What the fermions do below.** They are not massless there. Four Dirac masses come out in the ratio $3:1:1:1$ — $3v|y|$ on the lepton line, $v|y|$ on each spatial line — from the one complex number $y$, of which only $|y|$ is physical. That is the sector's whole content: no mixing matrix, no $CP$ phase, no generation hierarchy. It also means $m_e=3m_d$, which the measurement rejects by a factor $27.4$; the fermion mass question is therefore not open below the restructuring, it is closed and wrong. The corpus says so: the coupling problem is removed, the mass problem is kept and falsified.

The cost, stated as a cost. The content is vector-like, so no chiral *gauge* symmetry forbids the bilinear: the zero is not a consequence of a symmetry, unlike the fifteen connections' zero. What does hold is radiative stability: $\bar\xi\xi$ is the only gauge-invariant fermion bilinear of dimension three, so it cannot mix and its coefficient renormalises multiplicatively, $dm/d\ln\mu=\gamma_m m$, which makes $m=0$ a fixed point; and the Yukawa cannot generate a mass without a scalar tadpole, which the even minimum at the origin does not supply. Weaker than forbidden, stronger than unprotected: what a UV completion at $M_P$ can still do is set the coefficient at the matching scale. See [The Model Comparison](su-comparison.html) §8 for the general-$n$ form and for the stage-matched Pati–Salam contrast: both models are massless above their scale and massive below it, and the difference is a count of parameters, not the presence of mass.

## The Beta Function

With the content fixed, the one-loop coefficient is a sum of three terms in the standard convention,

$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f-\frac16T_Sn_s ,
\qquad C_A=4,\quad T_R=\tfrac12,\quad N_f=4,\quad T_Sn_s=4 ,
$$

| contribution | what counts | the number | its term |
| --- | --- | --- | --- |
| the fifteen connections | $C_A=4$, one adjoint | $+1$ adjoint | $+\tfrac{11}{3}\cdot4=+\tfrac{44}{3}=+14.667$ |
| the eight Weyl fields | $N_f=4$ Dirac, $T_R=\tfrac12$ | four $\mathbf4$, four $\bar{\mathbf4}$ | $-\tfrac43\cdot\tfrac12\cdot4=-\tfrac83=-2.667$ |
| the scalar | $T_Sn_s=4+0$ | $\mathbf{15}\oplus\mathbf1$ | $-\tfrac16\cdot4=-\tfrac23=-0.667$ |
| total | | | $\mathbf{\tfrac{34}{3}=11.333}$ |

**The check that the arithmetic is not self-certifying.** Three numbers bracket the answer, and they must not be confused:

$$
\text{pure Yang--Mills } \tfrac{44}{3}=14.667
\;\longrightarrow\; \text{with fermions } 12
\;\longrightarrow\; \text{with the scalar } \tfrac{34}{3}=11.333 .
$$

The first is the gauge sector alone. The second is what the eight Weyl fields remove. The third is the model. Only the third is the model, and the two intermediate numbers are components of it, never answers to it.

**Why it is positive, and what that buys.** Every term is fixed and the adjoint's is the largest, so $b_0>0$: the phase is asymptotically free and the coupling is weakest at the highest scale. This is a statement about the sign and it survives every refinement; the numerical value does not, because it is one loop.

## The Ledger Row

| | value |
| --- | --- |
| lines $n$ | $4$ |
| generators $n^2-1$ | $15$ |
| rank $n-1$ | $3$ |
| fundamental self-conjugate? | no; $\mathbf4\not\cong\bar{\mathbf4}$ |
| minimal legal content | $\mathbf4\oplus\bar{\mathbf4}=2$ Weyl |
| content used | $4(\mathbf4\oplus\bar{\mathbf4})=8$ Weyl |
| Weyl fields | $8$ |
| Dirac fermions | $4$ |
| real scalars | $16$ |
| on-shell degrees of freedom | $30+16+16=62$ |
| thermal weight $g_*$ | $30+16+\tfrac78\cdot16=60$ |
| vector mass above $M_{\mathrm{VR}}$ | $0$ for all fifteen, by theorem |
| fermion mass above $M_{\mathrm{VR}}$ | $0$ for all eight Weyl fields, by declaration |
| fermion masses below the restructuring | $3v|y|$ (lepton line), $v|y|$ (each spatial line): ratio $3:1:1:1$ |
| scalar masses above $M_{\mathrm{VR}}$ | two: $\mu_\Xi$ (fifteenfold), $\mu_\Xi+4\mu_s$ (singlet) |
| scalars after the restructuring | $16=6$ eaten $+\,10$ surviving |
| $b_0$ | $\tfrac{44}{3}-\tfrac83-\tfrac23=\tfrac{34}{3}$ |

## What Is Derived and What Is Declared

| item | where it comes from | status |
| --- | --- | --- |
| $\mathrm{SU}(4)$ | the unitary group of a four-dimensional carrier | derived, given the carrier |
| the fifteen | $4\times4$ cells minus the trace | derived |
| the rank three | the maximal torus of $\mathfrak{su}(4)$ | derived |
| $\mathbf4\not\cong\bar{\mathbf4}$ | complexity of the fundamental | derived |
| anomaly cancellation | equal $\mathbf4$ and $\bar{\mathbf4}$ | derived, given a vector-like pair |
| the sixteen scalars | one Hermitian $4\times4$ matrix | derived, given one scalar |
| **four Dirac fermions** | — | **declared** |
| $b_0=\tfrac{34}{3}$ | the three terms above | derived from the declared content |
| the coupling's measured value | — | imported |

The single declaration is the multiplicity four. Everything else in the table follows from the carrier, the group, and the statement that the scalar is one Hermitian matrix.

## The Checks

| claim | check | result |
| --- | --- | --- |
| the dimension | $16$ cells less the trace | $15$ |
| the rank | maximal torus | $3$ |
| the algebra is simple | no proper ideal; Lie closure of one generator | $15$ of $15$ |
| the cubic anomaly | $1(+1)+1(-1)$ per pair | $0$ |
| the minimal content | one $\mathbf4\oplus\bar{\mathbf4}$ | $2$ Weyl |
| $T(\mathbf4)$ | $\tfrac12$ | $\tfrac12$ |
| $T(\mathbf{15})$ | $C_A$ | $4$ |
| the scalar weight | $4+0$ | $4$ |
| the fermion term | $-\tfrac43\cdot\tfrac12\cdot4$ | $-\tfrac83$ |
| the scalar term | $-\tfrac16\cdot4$ | $-\tfrac23$ |
| the coefficient | $\tfrac{44}{3}-\tfrac83-\tfrac23$ | $\tfrac{34}{3}$ |
| the degrees of freedom | $30+16+16$ | $62$ |
| the thermal weight | $30+16+\tfrac78\cdot16$ | $60$ |

## Distinctions That Are Easy to Lose

**Pure $\mathrm{SU}(4)$ is not pure Yang–Mills.** The first says one group; the second says no matter. This model is the first and not the second. Its $b_0$ is $34/3$ precisely because the matter is present.

**Four is a declaration.** The group permits one Dirac field. Nothing in $\mathfrak{su}(4)$ selects four. A note that presents $N_f=4$ as a group fact has moved a model choice into the algebra.

**One helicity per Weyl field.** A Weyl field has a single helicity; a Dirac field has two, which is why four Dirac and eight Weyl are the same count. Multiplying a Weyl field by two is the error that turns $32$ into $64$.

**The scalar is one matrix, not two fields.** $\mathbf{15}\oplus\mathbf1$ is the traceless part and the trace of a single Hermitian matrix. Counting the adjoint and the singlet as separate declarations double-counts the declaration, not the field.

**A positive coefficient is not a small coupling.** Asymptotic freedom says the coupling falls; it does not say it has fallen to anything in particular at any given scale. The value at a scale needs a measured starting point.

## Summary

**One group.** $\mathrm{SU}(4)$, fifteen real dimensions, rank three, one coupling, four lines. No product, no factor, no copy index promoted to a factor.

The gauge sector is the adjoint: sixteen cells less the trace. The matter is four Dirac fields — eight Weyl in $4(\mathbf4\oplus\bar{\mathbf4})$ — and one Hermitian $4\times4$ scalar, sixteen real entries.

The coefficient is $\tfrac{44}{3}$ from the connections, $-\tfrac83$ from the fermions, $-\tfrac23$ from the scalar, total $\tfrac{34}{3}$. The intermediate numbers $44/3$ and $12$ are components and are not the model.

**The row in the ledger.** Fifteen gauge fields, eight Weyl fields, sixteen scalars, sixty-two on-shell degrees of freedom, thermal weight sixty, and $b_0=34/3$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $G=\mathrm{SU}(4)$ | the group, acting on the four-dimensional complex carrier |
| $\mathbf4$, $\bar{\mathbf4}$ | the fundamental and its conjugate; inequivalent |
| $\mathbf{15}\oplus\mathbf1$ | the traceless part and the trace of a Hermitian $4\times4$ |
| $g_4$ | the one coupling |
| $N_f$ | the number of Dirac fermions, $4$ by declaration |
| $T_Sn_s$ | the total Dynkin index of the real scalars, $4+0$ |

## Further Reading

- [The Model Comparison](su-comparison.html). The same construction at $n=1,2,3,4,5,6,10$, with the count tables and the $17n/6$ row.
- [A Pure SU(3) Model](su3.html). Three lines: the same coefficient, one step down.
- [The Primordial Coupling](../../articles_physics/the-primordial-coupling.html). What this coefficient does to $\alpha_4$ between $M_{\mathrm{VR}}$ and $M_P$.
- [The Content Above $M_{\mathrm{VR}}$](../../articles_physics/the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html). The same count, in the corpus's own numbering.
- [The Mass Content Above $M_{\mathrm{VR}}$](../../articles_physics/the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html). The three verdicts, and the two scalar masses as parameters.
- [The Primordial Potential](../../articles_physics/the-primordial-potential-one-symmetric-minimum-above-m-c.html). Where $\mu_\Xi>0$ and $\mu_s>0$ put the minimum.
- [The Yukawa Sector of the Primordial Model](../../articles_physics/the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.html). One number, the ratio $3:1:1:1$, and the falsification by $27$.
- [The Nine Dirac Masses and the Tenth the Minimal Model Omits](../../articles_physics/the-nine-dirac-masses-and-the-tenth-the-minimal-model-omits.html). What the nine are, and why no neutrino mass piece exists.
