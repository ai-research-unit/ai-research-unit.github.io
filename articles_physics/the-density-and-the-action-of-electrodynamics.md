# __The Density and the Action of Electrodynamics: Maxwell, Dirac, and the One Charge__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-density-and-the-action-of-electrodynamics_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this article is.** The density slot of *Biquaternion Universe Quantum Electrodynamics*. It writes the integrand and
the functional, and it states which coefficient the gauge principle fixes and which it leaves to measurement.

**The claim.** The density is the Maxwell term, the minimally coupled Dirac term and, if the scalar is kept, the
minimally coupled scalar. One charge sits in the covariant derivative, in the conserved current and in the vertex.
The action is the four-volume integral of the density, and it is the object that is varied, exponentiated and
continued.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{em}}
=-\tfrac14 F_{\imath\jmath}F_{\imath\jmath}
+\sum_{f\in\mathrm{ch}}-\sum_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)}
-2\pi e\sum_{f\in\mathrm{ch}}\left(i\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,A_{\imath} Q_f\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\imath)}\right)
-\sum_{f\in\mathrm{ch}}m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f
+\mathcal L_{\mathrm{scalar}}\;,\qquad
\mathcal L_{\mathrm{scalar}}=(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)-m_0^{2}\Xi^{\natural}\Xi
-\tfrac{\varpi_{\mathrm{cpl}}}{4}\bigl(\mathrm{Sc}(\Xi^{\natural}\Xi)\bigr)^{2}
\;}
$$

with $D_{\imath}=\partial_{\imath}+2\pi ieA_{\imath}$.

**What it does not do.** It does not vary the density and it does not fix a gauge. The field-equation slot varies, and
the gauge slot fixes. This article states the object those two slots act on.

## The Density

**The Maxwell term.** $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ is the curvature squared. In the unit metric and with every
index low, $F_{\imath\jmath}F_{\imath\jmath}=2(\vec B\cdot\vec B-\vec E\cdot\vec E)$ in the material chart, and the $-\tfrac14$
makes the field's energy $\tfrac12(\vec E^2+\vec B^2)$ positive. The coefficient is not free: rescaling $A_{\imath}$
moves it, and the rescaling is fixed by the normalisation of the charge in the covariant derivative.

**The Dirac term.** $-\sum_{\imath}\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,(\partial_{\imath}\tilde{Ξ}_f)\,\vec e_{\mathrm{spt}(\imath)}$ is the free kinetic term, and the interaction is written
separately as the vertex. Written with the covariant derivative the two are one line, which is the form the fields
slot prints. The split form is the one the diagram slot uses, because the quadratic part and the interaction part must
be separated before a propagator and a vertex can be read off.
[The Action as Input](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html) states the
split once for the whole corpus.

**The mass term.** $-\sum_f m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f$ pairs the two values. It is the only term in the density that
does, which is why the massive theory has no separate chiral conservation law and the massless one does.

**The scalar line.** The three scalar structures have the coefficients $1$, $-m_0^2$ and $-\varpi_{\mathrm{cpl}}/4$,
the first fixed by the normalisation of $\Xi$. The line is optional. When it is present the scalar carries the same
charge as the fermions in the derivative and adds a second vertex, the seagull, which
[Scalar Electrodynamics at Tree Level](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html)
computes with its sign.

**What is not in the density.** No $A_{\imath} A_{\imath}$, no $F^{3}$, no $F^{4}$, no four-fermion term, no magnetic-moment
term. Each absence is the fields slot's theorem, and the density is the list written with coefficients.

## The Density in the Algebra

The density above is written in components. In the algebra it is shorter, and the shortness is worth one section
because it shows which two invariants the curvature has and why only one of them is in the density.

**The field strength.** The connection is $\tilde A_{\Phi}=\sum_{\imath} A_{\imath} e_{\imath}$, and the curvature is
$\tilde F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$, which is the antisymmetric part of the
gradient of $\tilde A_{\Phi}$ with no commutator — the structure constants are zero, so this is the abelian case of
the general curvature and not a special writing of it.

**The two invariants.** A product of two field strengths has exactly two invariant parts:

$$
F_{\imath\jmath}F_{\imath\jmath}=2\bigl(\vec B^{2}-\vec E^{2}\bigr),
\qquad
\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}\ \propto\ \vec E\cdot\vec B ,
\qquad
\tilde F_{\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\rho\sigma},
$$

where the contraction is taken with the plain weight $\varepsilon=(1,-1,-1,-1)$ and the proportionality in the second
line is a convention-dependent factor of $4$. The first is the invariant that the density keeps; the second is the
invariant it omits, and the omission is the $\theta$ angle's.

**Why the second is omitted.** Three reasons that agree. It is a total derivative,
$\sum_{\imath}\partial_{\imath}(\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath}\partial_\rho A_\sigma)$, so it contributes nothing to the
equation of motion. Its integral is the instanton number, so on the trivial bundle of this category it multiplies
zero. And it is parity-odd, so a nonzero coefficient would be a parity-violating coupling of the photon to the
vacuum, which nothing in the content supplies. [The Completeness of the Abelian List](the-completeness-of-the-abelian-list-why-no-other-dimension-four-piece-exists.html)
carries the proof that these are the only two.

**The check on a plane wave.** For a wave, $\lvert\vec E\rvert=\lvert\vec B\rvert$ with $\vec E\perp\vec B$, so both
invariants vanish and $\mathcal L_{\mathrm{em}}=0$ pointwise. The density's vanishing on a wave is therefore a
statement about the two invariants and not about a fine tuning: it is the one configuration on which both are zero.

**Where the energy sits.** The energy is not the density. $\tfrac12(\vec E^{2}+\vec B^{2})$ is the $00$ component of
the stress, and the density is $-\tfrac12(\vec E^{2}-\vec B^{2})$ plus the matter's terms. A configuration can have
zero density and nonzero energy, and the plane wave is exactly that configuration. The classical field with the
largest energy per unit density is the wave; the one with zero energy and nonzero density does not exist, because
$\vec E^{2}+\vec B^{2}\ge 2\lvert\vec E\cdot\vec B\rvert$ and the density is bounded below by $-\tfrac12(\vec E^{2}+\vec B^{2})$.

## The Status of Each Coefficient

Five kinds of coefficient stand in the density, and they are not the same kind of thing. The table is the article's
most useful single object, because most confusions about the category come from treating one kind as another.

| coefficient | value | status | why |
|---|---|---|---|
| the curvature's, $-\tfrac14$ | fixed | normalisation | the residue of rescaling $A_{\imath}$, fixed by the positivity of the energy |
| the kinetic terms' | fixed | normalisation | the residue of rescaling $\tilde{Ξ}_f$, fixed by the canonical anticommutator |
| $m_f$ | measured | parameter | nine numbers, one per charged species |
| $e$ | measured | parameter | one number; primitive in this category, derived in the display |
| $m_0$, $\varpi_{\mathrm{cpl}}$ | optional | parameter | present only if the scalar is kept |
| $\theta$ | omitted | boundary datum | a total derivative; unobservable in perturbation theory |

**Why the normalisations are not parameters.** A coefficient fixed by a normalisation is fixed by a statement about
what the field *is*: the canonical momentum of $A_{\imath}$ is $\vec E$, and the canonical anticommutator of $\tilde{Ξ}_f$ is
$1/(2\pi)$ times a delta function. Change the normalisation and the coefficient changes and the physics does not,
which is the definition of a convention. The $\tfrac14$ is the one that looks like a parameter and is not.

**Why the masses are parameters.** Nothing fixes them: they are the eigenvalues of a matrix the algebra does not
determine, and the nine numbers are the content's input. A reader who asks why the density has nine masses and one
charge has found the asymmetry between the gauge sector and the matter sector: the gauge principle fixes the
couplings' structure and leaves the masses free.

**Why $\theta$ is a boundary datum.** A total derivative's coefficient is not measured by any local experiment. In a
theory with instantons it is a parameter of the vacuum's labelling; here it is not, and the omission is a consequence
of the content and not a choice.

## Why the Curvature's Coefficient Is Not a Parameter

Write the curvature's coefficient as $a$, so that $\mathcal L=-\tfrac{a}{4}F_{\imath\jmath}F_{\imath\jmath}+\cdots$. The
canonical momentum is $\Pi_i=aE_i$ and the energy density is

$$
\mathcal H=\frac{\Pi_i\Pi_i}{2a}+\frac{a}{2}B_iB_i=\frac{a}{2}\bigl(\vec E^{2}+\vec B^{2}\bigr),
$$

so $a=1$ is exactly the statement that the field's energy is $\tfrac12(\vec E^{2}+\vec B^{2})$ with no leftover factor.

**The rescaling that moves $a$.** Send $A_{\imath}\mapsto\lambda A_{\imath}$. Then $F\mapsto\lambda F$ and the curvature
term becomes $-\tfrac{a\lambda^{2}}{4}F^{2}$; to restore $a=1$ one sends $a\mapsto a/\lambda^{2}$. But the covariant
derivative contains $\kappa A_{\imath}$ with $\kappa=2\pi e$, and $A_{\imath}$ appearing only in that product means the
same rescaling sends $\kappa\mapsto\kappa/\lambda$. So

$$
A_{\imath}\mapsto\lambda A_{\imath},\qquad
a\mapsto a/\lambda^{2},\qquad
\kappa\mapsto\kappa/\lambda,
\qquad
a^{1/2}\kappa\ \text{invariant},
$$

and the invariant is the physical charge in units of the action. Fixing $a=1$ is therefore fixing the unit in which
the charge is quoted, and not choosing a coupling: a reader who sets $a=2$ and halves the charge has the same theory.
This is why the table above calls the $-\tfrac14$ a normalisation. The only genuine parameter of the gauge sector is
$\kappa$, and it is measured.

**The same argument for the matter fields.** A rescaling $\tilde{Ξ}_f\mapsto\mu\tilde{Ξ}_f$ moves the kinetic term by $\mu^{2}$
and the mass term by $\mu^{2}$, so it moves both together and changes no ratio. Fixing the kinetic coefficient fixes
the normalisation of $\tilde{Ξ}_f$ and hence the units of $\bar{\tilde{Ξ}}\tilde{Ξ}$; the masses are then ratios of coefficients and
are physical. Two normalisations, two units, and the nine mass ratios are what the content supplies.

**What would break the argument.** A term that mixed the two rescalings — a coupling constant that was not absorbed
by either — would be a genuine new number. The abelian density has none, which is the statement that the gauge sector
has one parameter and the matter sector has its masses and nothing else.

## What the Density Does Not Contain

**The gauge-fixing term.** $-\frac{1}{2\xi}(\partial_{\imath} A_{\imath})^{2}$ is not in the density. It is added when a
propagator is needed, it is $s$-exact, and no observable depends on $\xi$. A reader who finds the photon propagator
carrying $\xi$ has found the fixing term and not the density.

**The ghost term.** The abelian ghost decouples. A non-abelian theory would need it in the loops; here it is free and
its contribution is a constant.

**The counterterms.** They are the regulator slot's and are written as extra rows with coefficients in inverse
powers of the cutoff. The density is the renormalised one, and the counterterms are what it takes to make the
parameters finite.

**The higher-dimension rows.** $F^{4}$, $(F\tilde F)^{2}$ and the four-fermion operators are the effective theory's.
Including them would make the density non-renormalisable in the strict sense, and the corpus's choice is to keep them
in a separate article with their own coefficients and their own power counting.

**The gravitational term.** $\sqrt{\lvert g\rvert}R$ is not in the density. The category is a theory on a fixed frame,
and the coupling to a dynamical frame is *The Action from the Density on a Frame*'s subject.


## The Action

$$
S=\int\mathrm d^{4}r\;\mathcal L_{\mathrm{em}}
=\int\mathrm d^{4}r_{\Phi}\;\mathcal L_{\mathrm{em}} .
$$

The measure is the four-volume; the material time is a length, which is the corpus's
convention in the $\mathbb{B}_{\Phi}$ frame. The action is dimensionless in these units: the angle
$\theta=2\pi S$ is the object the path integral exponentiates, and the factor $2\pi$ is the only place a quantum
enters the classical density.

**Why the action and not the density.** The density is a function of the fields at a point; the action is a functional
of the fields on the whole region. Variation, the Legendre transform and the continuation to imaginary time are
operations on the functional and not on the integrand. [The Complete Action of Electrodynamics](the-complete-action-of-electrodynamics-the-integral-of-the-density.html)
carries the integral, the boundary term and the dimension.

**The boundary.** The Maxwell action varies to a bulk term plus a surface term, and the surface term is removed by
the boundary condition that the variation vanishes there. The $\theta$ term is a surface term at every order, which
is the statement that it does not enter the equation of motion. The two facts are one: the action's boundary is where
the total derivatives live.

## Minimal Coupling Is Forced

Replace the phase of the field by a local one, $\tilde{Ξ}_f\mapsto e^{2\pi iQ_f\Lambda}\tilde{Ξ}_f$. The kinetic term shifts
by a term in $\partial_{\imath}\Lambda$, and the shift is cancelled exactly by

$$
A_{\imath}\longmapsto A_{\imath}-\frac{1}{2\pi e}\partial_{\imath}\Lambda ,
$$

because the derivative $\partial_{\imath}+2\pi ieA_{\imath}$ acting on the rotated field reproduces the rotation of
the unrotated derivative. No other placement works: a coupling outside the derivative leaves a term in
$\partial_{\imath}\Lambda$ that no shift of $A_{\imath}$ absorbs, and a coupling with a different power of $A_{\imath}$ leaves a
mismatch at order $e^{2}$.

**The theorem, in one line.** Minimal coupling is the unique local coupling of a Dirac field to an abelian connection,
and the constant it introduces is the charge that appears in the shift of the connection. The derivation is
[The Minimal Coupling of the Biquaternion Dirac Field](the-minimal-coupling-in-biquaternionic-form.html)'s,
and it is repeated here only to fix the sign convention: this article uses
$A\mapsto A-\frac{1}{2\pi e}\partial\Lambda$ with $D=\partial+2\pi ieA$, and the pair is kept together.

## The One Charge

The same $e$ appears three times.

**In the derivative.** $D_{\imath}=\partial_{\imath}+2\pi ieA_{\imath}$ fixes the coupling of the field to the connection.

**In the current.** Varying the density with respect to $A_{\imath}$,

$$
J_{\imath}=-\frac{\partial\mathcal L_{\mathrm{em}}}{\partial A_{\imath}}
=2\pi e\sum_{f\in\mathrm{ch}}\left(i\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,Q_f\,\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\imath)}\right)
+\text{the scalar's two-derivative piece},
$$

and in the units where the action is measured in units of $1/(2\pi)$ the prefactor is one and $J_{\imath}$ takes the form
$e\sum_f\left(i\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,Q_f\,\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\imath)}\right)$ that the rest of the category prints.

**In the vertex.** Expanding the derivative gives $-2\pi ei\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,A_{\imath} Q_f\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\imath)}$, whose
coefficient is the same number.

**Why the three are one.** The equality is the Ward identity at tree level, and the identity is exact in the abelian
sector. It is what makes the charge universal: a particle's coupling to the field, its contribution to the source and
its response to the potential are one number and not three. [The Vector Ward Identity](the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html)
carries the quantum statement.

**The value.** In the Standard Model $e=g g_{\mathrm Y}/\sqrt{g^{2}+g_{\mathrm Y}^{2}}$, so the charge is derived from
two couplings. The projection promotes it to primitive: in this category $e$ is the one coupling and its value is
the measurement's. For the electron $Q=-1$, with $e^{2}=\alpha_u=1/861.023$, and the sign is the content's, not the
algebra's.

## The Current and the Stress

**The current is conserved identically.** Varying the density under a local phase gives
$\partial_{\imath} J_{\imath}=0$ on every configuration that solves the field equation, and the conservation is the Noether
identity of the local symmetry rather than a separate equation. The Maxwell equation is
$\tilde\nabla\tilde F=-\tilde Z\tilde J$ in the algebra's form, and the integrability of the left-hand side is the
same conservation law read as a compatibility condition.

**The stress is the sum of three.** The Maxwell stress, the Dirac stress and the scalar stress add, and each is
positive for the physical sign of its mass term. The Maxwell stress is traceless in four dimensions, which is the
classical statement that the free field has no scale; the Dirac stress has a trace $m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f$; the scalar's
quartic contributes positively when $\varpi_{\mathrm{cpl}}>0$. [The Noether Current and the Traceless Stress Tensor](the-noether-current-and-the-traceless-stress-tensor-of-electrodynamics.html)
derives the three and states the improvement that makes the total symmetric.

**Why the split matters.** The density's stress is what the fluid slot reads as an energy density and a pressure. A
negative contribution would make the fluid unstable, and the sign of each term is fixed by the positivity of the
energy the density represents.

## The Free Layer

The free layer is the same density with the vertex deleted, $e=0$. The category is the free layer with the vertex
restored, and the difference is one number. The free field has no source; the category's field does.

**The difference is not a limit.** Sending $g$ and $g_{\mathrm Y}$ to zero to reach $e=0$ sends the whole gauge
sector to zero with them, so the free layer is not the $e\to0$ limit of this density but the density with the
interaction term absent. [De-Gauging](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html)
states the complementarity: the two layers are not nested, and the crossing is a deletion and not a limit.

## Checks

1. The Maxwell coefficient. $-\tfrac14$, with the energy $\tfrac12(\vec E^2+\vec B^2)$ positive.
2. The vertex. $-2\pi e$, from expanding the one derivative.
3. The three appearances. Derivative, current, vertex, one symbol.
4. The covariant derivative. $\partial_{\imath}+2\pi ieA_{\imath}$ covariant under the stated shift.
5. The action. Four-volume integral; $\theta=2\pi S$ dimensionless.
6. The measure. The material frame's time is a length.
7. The current. Conserved identically; the Maxwell source is the same object.
8. The stress. Three positive terms for the physical signs; Maxwell traceless.
9. The free layer. $e=0$; one term deleted, not one limit taken.
10. The scalar. Two parameters, $m_0$ and $\varpi_{\mathrm{cpl}}$, and one seagull vertex.
11. The two invariants. $F^{2}=2(\vec B^{2}-\vec E^{2})$ and $F\tilde F\propto\vec E\cdot\vec B$; both vanish on a wave.
12. The rescaling. $a^{1/2}\kappa$ invariant under $A\mapsto\lambda A$; $a=1$ is a unit choice.
13. The energy. $\mathcal H=a(\vec E^{2}+\vec B^{2})/2$, positive for $a>0$.
14. The coefficients' status. Two normalisations, ten measured numbers, two optional, one omitted.

## Summary

The density is Maxwell plus Dirac plus the optional scalar, with one charge in the derivative, the current and the
vertex. The action is its four-volume integral, and it is the object varied, exponentiated and continued.

Minimal coupling is forced by the local phase and fixes the placement; the value of $e$ is the measurement's. The
current is conserved identically and is the Maxwell source. The stress is the sum of three positive terms, the
Maxwell one traceless.

The free layer is the same density with the vertex deleted. The category differs from it by one number, and the
number is the whole of the interaction.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal L_{\mathrm{em}}$ | the density of the category |
| $S$ | the action, the four-volume integral of the density |
| $e$ | the one charge; the electron is $Q=-1$ |
| $D_{\imath}$ | $\partial_{\imath}+2\pi ieA_{\imath}$ |
| $Q_f$ | the charge of species $f$ in units of the elementary charge $e$ |
| $J_{\imath}$ | $-\partial\mathcal L/\partial A_{\imath}$, the source |
| $\varpi_{\mathrm{cpl}}$ | the scalar quartic coupling |
| $\kappa$ | $2\pi e$, the coupling in the derivative |
| $\theta$ | $2\pi S$, the exponent's angle |

## Further Reading

- [The Complete Action of Electrodynamics](the-complete-action-of-electrodynamics-the-integral-of-the-density.html). The integral, the boundary and the dimension.
- [The Minimal Coupling of the Biquaternion Dirac Field](the-minimal-coupling-in-biquaternionic-form.html). The derivation of the one derivative.
- [The Noether Current and the Traceless Stress Tensor](the-noether-current-and-the-traceless-stress-tensor-of-electrodynamics.html). Where the current and the stress come from.
- [The Hamiltonian and the Constraints](the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html). The same density read as a constrained system.
- [The Lagrangian and Quantum Electrodynamics](the-lagrangian-and-the-electroweak-theory.html). The same action written in the algebra.
- [Scalar Electrodynamics at Tree Level](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html). The optional line and its seagull.
- [The Fields and Admissible Terms of Electrodynamics](the-fields-and-admissible-terms-of-electrodynamics.html). The list this density writes.
- [De-Gauging](the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html). Why $e=0$ is a deletion and not a limit.
