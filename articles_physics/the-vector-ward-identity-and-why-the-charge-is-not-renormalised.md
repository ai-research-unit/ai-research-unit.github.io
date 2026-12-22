# __The Vector Ward Identity and Why the Charge Is Not Renormalised__


**Charge convention.** The corpus charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$); rationalized amplitude factors are written explicitly as $2\sqrt{2}\,\pi e$.


----> <a href="../articles_physics_simplified/the-vector-ward-identity-and-why-the-charge-is-not-renormalised_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** "The charge is not renormalised" is a sentence with two readings. Does it mean the charge does not
run, or that the running has one source rather than two? The vector Ward identity decides between them.

**The claim.** The vector Ward identity is exact. It makes the vertex's renormalisation equal the fermion field's, so
the charge is renormalised by the photon field alone: $e_{\mathrm R}=Z_3^{-1/2}e_0$. The charge does run —
the running is the photon field's — and what does not happen is a separate renormalisation of the vertex.

**The answer.**

$$
\boxed{\;
k_{\imath}\Gamma_{\imath}(p,p-k)=S^{-1}(p)-S^{-1}(p-k),
\qquad
Z_1=Z_2,
\qquad
e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0=Z_3^{-1/2}e_0
\;}
$$

**What it does not do.** It does not say the charge is scale-independent. It says the scale dependence has one source,
the photon field, and not two.

## The Identity

The identity is the local phase's conservation written between two fermion states. Its derivation has three routes,
and the article states the shortest.

**The path integral's route.** Change the integration variables by a local phase,
$\tilde{Ξ}\to e^{2\pi i e\,\chi}\tilde{Ξ}$, $A_{\imath}\to A_{\imath}-\partial_{\imath}\chi$. The measure is invariant, the action is
invariant, and the identity follows from the invariance of the integral and the variation of the source terms. The
variation of the source terms gives the difference of the two fermion propagators, with the delta functions at the two
fermion positions.

**The Schwinger–Dyson route.** The current's conservation, $\partial_{\imath} J_{\imath}=0$, inserted into the fermion
propagator's equation, gives the identity. The insertion is the vertex, and the two sides are the propagators'
difference.

**The diagrammatic route.** The identity is the statement that the sum of the vertex's and the self-energy's
divergences cancels. The cancellation is the one-loop calculation's, and the identity is the reason it is exact.

**Why the routes agree.** They are the same statement in three languages: the local phase is a symmetry of the
measure, of the equations and of the diagrams.

**The coordinate form.** In position space the identity is the conservation of the current at an insertion,

$$
\partial_{\imath}^{(x)}\bigl\langle T\,J_{\imath}(x)\,\tilde{Ξ}(x_1)\bar{\tilde{Ξ}}(x_2)\bigr\rangle
=-ie\bigl[\delta^{4}(x-x_1)-\delta^{4}(x-x_2)\bigr]
\bigl\langle T\,\tilde{Ξ}(x_1)\bar{\tilde{Ξ}}(x_2)\bigr\rangle ,
$$

and Fourier transforming the two delta functions gives the momentum-space identity above. The right-hand side is not
zero: the current is conserved except at the points where the fermion fields sit, and the two contact terms are the
two external legs. The identity is therefore a statement about the vertex and the two propagators at once, which is why
it relates $Z_1$ to $Z_2$ and not to $Z_3$.

**The tree check.** At tree level the vertex is $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ and the inverse propagator is $i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$. Then

$$
i\sum_{\imath}\varepsilon_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}
=\bigl(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m\bigr)-\bigl(i\sum_{\imath}\varepsilon_{\imath}(p-k)_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m\bigr)
=S^{-1}(p)-S^{-1}(p-k),
$$

and between on-shell spinors the two sides vanish separately: $k_{\imath}\left(i\bar u(p)\,\vec e_{\imath}\,u(p-k)\,\vec e_{\mathrm{spt}(\imath)}\right)=0$. The on-shell
vanishing is the statement that the longitudinal polarisation decouples, and it is the same identity the tree article
uses for the external photon.

**The all-orders argument.** The one-loop vertex is a fermion line with the photon inserted. Contracting the photon
momentum with the vertex gives the difference of the two adjacent fermion propagators,
$S(q)-S(q+k)$, and the loop integral telescopes. The shift $q\to q+k$ is the only step, and it is exact for the
logarithmic divergence; the quadratic piece that would make it ambiguous is absent because the photon is transverse.
The identity therefore holds at every order, not by a cancellation of diagrams but by an algebraic identity inside each
diagram.

## The Consequence

Write the renormalised quantities as

$$
\Gamma_{\imath}=Z_1\Gamma_{\mathrm{bare},\imath},
\qquad
S=Z_2S_{\mathrm{bare}},
\qquad
A_{\imath}=Z_3^{1/2}A_{\mathrm{bare},\imath} .
$$

The identity, written in the renormalised quantities, is

$$
k_{\imath} Z_1\Gamma_{\mathrm{bare},\imath}=Z_2^{-1}\bigl(S_{\mathrm{bare}}\bigr)^{-1}(p)
-Z_2^{-1}\bigl(S_{\mathrm{bare}}\bigr)^{-1}(p-k),
$$

and the bare identity makes the two sides equal, so $Z_1=Z_2$.

**The charge.** The charge is the vertex's coefficient, and its renormalisation is

$$
e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0 .
$$

With $Z_1=Z_2$ the two fermionic constants cancel and $e_{\mathrm R}=Z_3^{-1/2}e_0$.

**The reading.** The charge's running is the photon field's. The fermion's field renormalisation and the vertex's
cancel exactly, and the cancellation is the identity's content.

**The bookkeeping.** The three constants enter the three-point function with fixed exponents, and the exponents are what
the identity acts on:

| object | constant | exponent in $e_{\mathrm R}$ | gauge dependence |
|---|---|---|---|
| the vertex | $Z_1$ | $-1$ | yes |
| the two fermion legs | $Z_2$ | $+1$ | yes |
| the photon leg | $Z_3$ | $-1/2$ | yes |
| the product | $Z_1^{-1}Z_2Z_3^{-1/2}$ | — | no, by the identity |

The product's gauge dependence cancels because the identity is exact in every gauge: a change of gauge moves $Z_1$ and
$Z_2$ together, and the ratio $Z_1/Z_2$ is one. In Feynman gauge the values are
$Z_1=Z_2=1-\alpha_u/2\bar\epsilon)$ and $Z_3=1-2\pi\alpha_u/(3\pi\bar\epsilon)$, so

$$
e_{\mathrm R}=Z_3^{-1/2}e_0
=\left(1+\frac{2\pi\alpha_u}{6\pi}\frac{1}{\bar\epsilon}+\cdots\right)e_0 ,
$$

a factor $1+3.87\times10^{-4}/\bar\epsilon$ at $\alpha_u=1.161410\times10^{-3}$. The number is the one-loop coefficient; the identity is
what makes it the photon's alone.

**The reading in one sentence.** A reader who says "the charge is not renormalised" should mean the sentence this
section proves: the vertex and the fermion field carry the same constant, so no separate vertex renormalisation
survives. A reader who means "the charge does not run" is making a different and false claim, and the next section
separates the two.

## What the Identity Protects: Universality

The identity holds species by species, with the same $Z_1=Z_2$ for every charged fermion: the vertex's Dirac structure
is the same and the fermion self-energy's is the same, so the cancellation does not depend on $m_f$ or $Q_f$. The
photon field is common, so $Z_3$ is common, and the charge of every species is renormalised by the same factor:

$$
\frac{e_{f,\mathrm R}}{e_{g,\mathrm R}}
=\frac{Z_3^{-1/2}e_{f,0}}{Z_3^{-1/2}e_{g,0}}
=\frac{e_{f,0}}{e_{g,0}} .
$$

**The consequence.** Charge ratios are renormalisation-group invariants. The proton's charge and the electron's stay
equal in magnitude at every scale; the atom stays neutral; charge quantisation is not a tree-level accident that loops
destroy. The identity is the reason the census's one charge matrix is enough: a flavour-dependent $Z_1/Z_2$ would give
each species its own running coupling and the single $2\pi\alpha_u$ would fail.

**The numbers.** The common factor is $Z_3^{-1/2}$, so every charge grows by the same amount between two scales. From
zero momentum to $M_Z$,

$$
\frac{e(M_Z)}{e(0)}
=\sqrt{\frac{2\pi\alpha_u(M_Z)}{2\pi\alpha_u(0)}}
=\sqrt{\frac{861.023}{803.934}}
=\sqrt{1.0710}=1.0349,
$$

so every charge is $3.5\%$ larger at the $Z$ scale, and no ratio moves. The statement is exact for the ratios at one
loop and beyond; the $3.5\%$ is the common factor.

**The measurement.** The same $e$ appears in the Thomson cross section, in the annihilation residue and in the
Bhabha forward peak, because all three are the same vertex at different momenta. The identity is what makes the
comparison of the three a measurement of one number rather than of three.

## The Axial Contrast

The vector identity is exact; the axial one is not. For the axial vertex $\Gamma^{5}_{\imath}=L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}\vec e_z}$ the
divergence and the vertex identity read

$$
\partial_{\imath} J^{5}_{\imath}=2m\left(-i\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z\right)
+\alpha_u/2Q^{2}F_{\imath\jmath}\tilde F_{\imath\jmath},
\qquad
k_{\imath}\Gamma^{5}_{\imath}(p,p-k)
=-i\,S^{-1}(p)R_{\vec e_z}-i\,R_{\vec e_z}S^{-1}(p-k)-2m\,\Gamma_5+\text{(anomaly)},
$$

and the last term is the anomaly: it survives as $m\to0$ and it is finite. The axial current is still multiplicatively
renormalised, but the conservation law is broken by a finite term, so there is no conserved axial charge to protect.

| current | identity | anomaly | the consequence |
|---|---|---|---|
| vector | $k_{\imath}\Gamma_{\imath}=S^{-1}(p)-S^{-1}(p-k)$ | none | the charge is conserved; $Z_1=Z_2$ |
| axial | $k_{\imath}\Gamma^{5}_{\imath}=\ldots+\text{anomaly}$ | $2\pi\alpha_u Q^{2}/(4\pi)$ | no conserved axial charge |

The anomaly's coefficient is $\alpha_u/2=5.81\times10^{-4}$ per unit charge squared, and it is the one-loop triangle's
exact result: the divergence of the axial current is not zero and is not subtracted. The vector identity's exactness is
what the category uses; the axial anomaly is the gauge slot's subject, and the two are kept apart.

## The Abelian Privilege

In a non-abelian theory the analogous identity involves the ghost and the triple-gauge vertex, and the cancellation is
a conspiracy of four constants. The abelian case has one vertex and one identity, and the cancellation is one line.

**Why the difference.** The non-abelian field strength has a commutator, so the gauge field carries the charge and the
vertex's renormalisation is not the fermion's. The abelian field strength has none, so the photon is neutral and the
identity is the fermion's alone. In the non-abelian case the Slavnov–Taylor identity ties the fermion-gluon vertex to
the ghost-gluon vertex rather than to the fermion self-energy, and $Z_1=Z_2$ is not a consequence in a general gauge.

**The lesson.** The sentence "the charge is not renormalised" is true in the abelian case in the precise sense that
$Z_1=Z_2$. It is not true in the sense that $2\pi\alpha_u$ does not run, and the article keeps the two apart.

## Amputation and the Physical Charge

The identity is a relation between Green's functions, and it is already written for the amputated vertex: $\Gamma_{\imath}$
is the vertex with the two external fermion propagators removed. On shell the inverse propagators vanish,
$S^{-1}(p)=S^{-1}(p-k)=0$, so the right-hand side does, and the on-shell vertex satisfies $k_{\imath}\Gamma_{\imath}=0$ between
physical spinors. That vanishing is the longitudinal polarisation's decoupling.

**The physical charge.** The charge is defined at zero momentum transfer, where the vertex is the Thomson coupling and
the cross section is the classical one. The renormalised charge at a scale $\mu$ is the same constant after the
subtraction; the identity is what makes the two definitions agree, because the fermionic constants cancel in the ratio.
The same $Z_3$ then multiplies every species, which is the universality of the previous section.

## The Running the Identity Allows

The identity does not freeze the charge; it routes the running through $Z_3$. The one-loop result is

$$
\beta(e)=\frac{2e^{3}}{3},
\qquad
\beta(2\pi\alpha_u)=\frac{2(2\pi\alpha_u)^{2}}{3\pi}\sum_fQ_f^{2},
\qquad
\frac{1}{2\pi\alpha_u(\mu)}=\frac{1}{2\pi\alpha_u(\mu_0)}
-\frac{2}{3\pi}\sum_fQ_f^{2}\ln\frac{\mu}{\mu_0},
$$

per unit-charge Dirac species, with the sum over the species lighter than $\mu$. The numbers are
$\alpha_u^{-1}(0)=861.023$ and $\alpha_u^{-1}(M_Z)=803.934$; the difference is $9.09$, and it is entirely the photon field's
$Z_3$, not the vertex's. The identity's content is the word "entirely".

**The slope.** With $\sum Q^{2}=14/3$ the slope is $-0.990$ in $\alpha_u^{-1}$ per unit $\ln\mu$, so the inverse charge
falls by one unit per $\Delta\ln\mu=1.01$. The measured difference, $9.09$, is smaller than the all-massless
$11.97$ because the heavy thresholds switch on gradually; the difference, $2.88$, is the threshold bookkeeping, not a
failure of the identity.

## What It Does Not Say

**It does not say the charge is constant.** $2\pi\alpha_u$ runs, and the running is $Z_3$'s residue. The identity says the
running has one source and not two.

**It does not apply to the axial current.** The axial Ward identity is anomalous, and the anomaly is the gauge slot's.
The vector one is exact, and the exactness is what the category uses.

**It does not hold without the fermion's being on shell.** The identity is a relation between Green's functions, and
the amputation is what makes it the physical statement. The amputated version is the one the amplitudes use.

**It does not fix $Z_3$.** The identity relates $Z_1$ to $Z_2$; it says nothing about the photon's constant. The
one-loop calculation supplies $Z_3$, and the $\beta$ function is its residue.

**It does not protect the mass.** The fermion mass's renormalisation is chiral, not vector; the identity's cancellation
is between the vertex and the wavefunction, and the mass sits outside it.

**It does not remove the Landau pole.** The running it allows is the abelian running, and the abelian running has a
pole at $10^{280}$ times the reference scale. The identity says the pole is the photon field's; it does not say the
pole is absent.

## Checks

1. The identity. $k_{\imath}\Gamma_{\imath}(p,p-k)=S^{-1}(p)-S^{-1}(p-k)$; exact, all orders.
2. The tree check. $i\sum_{\imath}\varepsilon_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}=(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)-(i\sum_{\imath}\varepsilon_{\imath}(p-k)_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)$.
3. The constants. $Z_1=Z_2$; the fermionic pair cancels in the charge.
4. The charge. $e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0=Z_3^{-1/2}e_0$.
5. The Feynman-gauge values. $Z_1=Z_2=1-\alpha_u/2\bar\epsilon)$; $Z_3=1-2\pi\alpha_u/(3\pi\bar\epsilon)$.
6. The ratio. $Z_1/Z_2=1$ in every gauge; the individual constants are gauge-dependent.
7. The universality. Flavour ratios fixed; every charge grows by the common $Z_3^{-1/2}$.
8. The common factor. $\sqrt{861.023/803.934}=1.0349$: a $3.5\%$ growth from zero to $M_Z$.
9. The axial anomaly. $\alpha_u/2=5.81\times10^{-4}$ per unit charge squared; no conserved axial charge.
10. The running. $\beta(e)=2e^{3}/3$; $b=2/3$ per species.
11. The slope. $-b/\pi=-0.990$; $\Delta\alpha_u^{-1}=1$ per $\Delta\ln\mu=1.01$.
12. The values. $\alpha_u^{-1}(0)=861.023$; $\alpha_u^{-1}(M_Z)=803.934$; $\Delta=9.09$.
13. The threshold bookkeeping. All-massless $11.97$ against the measured $9.09$; the $2.88$ is the heavy species.
14. The contrast. One abelian identity against the non-abelian conspiracy of four constants.

## Summary

The vector Ward identity is exact and follows from the local phase's invariance of the measure, the equations or the
diagrams. It makes $Z_1=Z_2$, so the charge is renormalised by the photon field alone,
$e_{\mathrm R}=Z_3^{-1/2}e_0$.

The charge does run; the running is $Z_3$'s residue, $2e^{3}/3$ per unit-charge species, and it carries
$\alpha_u^{-1}$ from $861.023$ to $803.934$. What does not happen is a separate vertex renormalisation. The axial identity
is anomalous, and the gauge slot carries the difference.

The identity's other content is universality: the same $Z_3$ multiplies every species, so charge ratios are exact
invariants of the renormalisation group and the census's one charge matrix survives the loops. The sentence "the charge
is not renormalised" means that, and only that.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Gamma_{\imath}$ | the vertex |
| $S(p)$ | the fermion propagator |
| $Z_1,Z_2,Z_3$ | vertex, fermion and photon constants |
| $e_{\mathrm R}$ | the renormalised charge, $Z_3^{-1/2}e_0$ |
| $\bar\epsilon$ | the dimensional-regularisation pole |
| $J^{5}_{\imath}$ | the axial current, anomalous |
| $2\pi\alpha_u$ | the rationalized fine-structure constant |

## Further Reading

- [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html). The constants in the subtraction.
- [The Schwinger–Dyson Equations and the Ward–Takahashi Identities](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html). The identities in the algebra.
- [The Ward–Takahashi Identities](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html). The same identity at the loop.
- [The One-Loop Coefficient](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The constants at one loop.
- [The Running of the Charge](the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling.html). The running the identity allows.
- [The Gauge Identity and the Axioms](the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.html). The identity and the anomaly in one place.
- [The Minimal Coupling](the-minimal-coupling-in-biquaternionic-form.html). Where the charge enters.
- [The Current Algebra](the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html). The algebra of the charges.
