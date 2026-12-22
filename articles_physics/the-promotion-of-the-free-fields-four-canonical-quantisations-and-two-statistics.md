# __The Promotion of the Free Fields: Four Canonical Quantisations and Two Statistics__

----> <a href="../articles_physics_simplified/the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Force article gives the classical free trajectories; the Chain article builds the generating
functional. What happens in between? The free fields are promoted to operators, and the promotion is the step that
turns the classical free theory into a quantum one. The question is what the promotion changes and what it leaves
alone: the mode amplitudes become operators, the Poisson bracket becomes a commutator or an anticommutator, and the
statistics is the choice of bracket.

**The answer.**

$$
\boxed{\;
[a_k,a_{k'}^\dagger]=(2\pi)^3\delta^3(k-k')\ \text{(integer spin)},\qquad
\{a_{p,s},a_{p',s'}^\dagger\}=(2\pi)^3\delta^3(p-p')\delta_{ss'}\ \text{(half-integer spin)}.\;}
$$

The four free fields have four quantisations, the two statistics are the two brackets, and the vacuum energy is
removed by normal ordering.

**Where the result sits.**
This is the sixth rung. [The Force
rung](the-force-free-trajectory-the-guidance-equation-with-no-connection.html) gives the classical solutions;
this rung quantises them; [the Chain
rung](the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators.html) builds the generating
functional. The promotion is the free field's, and it is exact.

**What the article does not do.** It does not add an interaction or a vertex. It does not derive the free equations;
the Field Equation rung does. It writes the mode expansions, derives the canonical bracket, states the
spin-statistics theorem and builds the Fock space.

## The Mode Expansion

Each free field is expanded in modes. The expansion is the Fourier decomposition of the free solution, and the
coefficients are the annihilation and creation operators.

**The scalar.**

$$
h(x)=\int\frac{\mathrm d^3k}{(2\pi)^3}\frac{1}{\sqrt{2\omega_k}}
\left(a_k e^{ikx}+a_k^\dagger e^{-ikx}\right),
\qquad
\omega_k=\sqrt{k^2+m^2}.
$$

The two terms are the positive- and the negative-frequency halves of one real field, and the single operator $a_k$
carries both. The measure is the invariant measure, and the factor $1/\sqrt{2\omega_k}$ is the normalisation that
makes the commutator canonical. A complex scalar would carry a second operator $b_k$; the free layer's scalar is
real (the $h$ of the Density article) and carries one.

**The Dirac field.**

$$
\tilde{Ξ}_{\mathrm{sp}}(x)=\int\frac{\mathrm d^3p}{(2\pi)^3}\frac{1}{\sqrt{2E_p}}
\sum_s\left(a_{p,s}u_{p,s}e^{ipx}+b_{p,s}^\dagger v_{p,s}e^{-ipx}\right),
\qquad
E_p=\sqrt{p^2+m^2}.
$$

The spinors $u$ and $v$ are the positive- and negative-frequency solutions, and the sum over $s$ is the two spin
states.

**The vector.**

$$
A_{\imath}(x)=\int\frac{\mathrm d^3k}{(2\pi)^3}\frac{1}{\sqrt{2\omega_k}}
\sum_\lambda\left(a_{k,\lambda}\epsilon_{\imath,\lambda}e^{ikx}
+a_{k,\lambda}^\dagger\epsilon_{\imath,\lambda}^*e^{-ikx}\right).
$$

The sum over $\lambda$ is the polarisation sum: two transverse for the massless vector, three for the massive one. For
the massless vector the bracket is the Gupta–Bleuler one: the commutator is written on the four polarisations with the
indefinite metric, and the physical space is the quotient in which the longitudinal and scalar modes cancel. The
massless vector therefore has two physical polarisations although the bracket is four-dimensional.

The expansions are the free fields' content. The operators are the promotion's. The expansion is exact because the
free equation is linear and the modes decouple.

## The Canonical Bracket

The bracket is derived from the Lagrangian. The conjugate momentum of a field is

$$
\pi(x)=\frac{\partial\mathcal L}{\partial\dot h(x)},
$$

and the equal-time bracket is

$$
[h(t,\vec x),\pi(t,\vec y)]=i\delta^3(\vec x-\vec y)
$$

for the scalar, with the anticommutator for the fermion. The bracket is the promotion's input, and the mode
expansions are its output.

For the scalar, the conjugate momentum is $\pi=\dot h$, and the bracket gives

$$
[a_k,a_{k'}^\dagger]=(2\pi)^3\delta^3(k-k').
$$

For the Dirac field, the conjugate momentum is $i\tilde{Ξ}_{\mathrm{sp}}^\dagger$, and the bracket gives the anticommutator. For the
vector, the conjugate momentum is the electric field, and the bracket gives the commutator with the polarisation
sum.

The bracket is the only place the statistics enters. The Lagrangian is the same for a boson and a fermion of the
same spin; the bracket is the choice, and the choice is the statistics.

## Four Quantisations, Four Different Costs

**The uniform statement hides a non-uniform fact.** "Four free fields, four quantisations" is true, and it is what the
bracket above says. It is not the whole truth, because the four cases do not pay the same price, and the prices are of
*two different kinds*. This section states the bill, because a reader who has only the uniform statement will expect the
same machinery to work the same way four times, and it does not.

**The scalar: nothing is constrained.** The Legendre transform is regular, the momentum is $\pi=\partial\xi/\partial r'_t$,
there is no constraint and no fixing condition to choose, the mode expansion has one polarisation, and the Fock space's
norm is positive definite. The scalar is the case against which the other three are measured, and it is the only one that
asks for no decision beyond the choice of bracket.

**The Dirac field: a second-class constraint, and a structure the algebra does not contain.** The momentum is
algebraically tied to the field, $\pi-i\tilde\Xi^{\dagger}\approx0$; that is a **second-class** constraint — eight of them, one per component, counted in [Hamiltonian Field Theory in Biquaternionic Form](hamiltonian-field-theory-in-biquaternionic-form.html) — so the bracket
cannot stay a Poisson bracket and must be changed — and positivity forces the change to be to **anticommutators**. The
field is fermionic because the constraint is second class, not because a grading was assumed. But the grading itself —
the $\mathbb{Z}/2$ fermion parity that makes the anticommutator consistent — is **not supplied by the algebra** and has to
be imposed on the mode algebra from outside. The Dirac quantisation therefore *bolts a structure on*.

**The Maxwell field: two first-class constraints, and a redundancy the algebra does not remove.** The momenta are
$\pi_{\imath}=-F_{t\imath}$ with $\pi_0\approx0$ and the Gauss law $\mathrm{div}\,\vec\pi\approx0$ as a secondary
constraint; both are **first-class**, so the bracket stays a commutator and the constraint generates a local
transformation rather than restricting the bracket. What the first-class constraint demands instead is a **choice of
representative** — a fixing condition — and the four-component bracket then carries two unphysical modes that a subsidiary
condition must remove.

**Why Maxwell cannot simply avoid the potential.** The algebra's preferred object is the field strength
$\tilde{F}=i\vec E-\vec B$: it is what the single equation is written for, it is invariant, and the equation is first
order. That is exactly what disqualifies it as a canonical variable. A first-order equation admits no Legendre transform,
and there is no local Lagrangian in four dimensions whose Euler–Lagrange equation is the first-order Maxwell system when
$\tilde F$ alone is varied — the algebraic invariant $\tilde F\tilde F^{\natural}$ varies to $\tilde F=0$, not to the field
equation. Canonical quantisation therefore **forces a return to the potential $\tilde A_{\Phi}$ and with it the redundancy
the algebra does not resolve**. The framework cannot fix the representative naturally. That is a finding about the
framework, and not an inconvenience to be smoothed over.

**The Proca field: the contrast that identifies what the two polarisations are.** Give the connection a mass and the
redundancy disappears: the constraint structure changes and a **third**, longitudinal polarisation becomes physical. The
count of two is therefore a consequence of the local symmetry, not of the number of components in the carrier — the same
eight real numbers per element in every case.

**One place where Maxwell is cheaper than Dirac.** No new algebraic structure is needed. The field is bosonic, the modes
commute, and the indefinite inner product that the covariant treatment requires is, up to convention, the framework's own:
the one minus the square of the $i$ in $Q_t=i q'_t$ on the material sector. Where the Dirac case had to bolt on a
$\mathbb{Z}/2$ the algebra does not supply, the Maxwell case **bolts on nothing algebraic at all**.

**The verdict is a typology, not a ranking.**

| field | constraint | bracket | what the quantisation costs |
|---|---|---|---|
| scalar | none, regular Legendre | commutator | nothing beyond the choice of statistics |
| Dirac | second class, $\pi-i\tilde\Xi^{\dagger}\approx0$ (eight, per component) | anticommutator, forced | a $\mathbb{Z}/2$ grading imposed from outside |
| Maxwell | two first class, $\pi_0$ and Gauss | commutator, unchanged | a representative the algebra cannot fix |
| Proca | second class (two), no gauge freedom | commutator, no fixing needed | a third polarisation becomes physical |

**Dirac is blocked by a structure the algebra does not contain; Maxwell by a redundancy the algebra does not remove.**
The first asks for an addition to the algebra, the second for a principle that fixes a representative the algebra declines
to provide. These are not the same problem, and neither is more or less "canonical" than the other in the sense of the
companion article's verdict — the word covers two different failures.

## Spin-Statistics

The spin-statistics theorem fixes the bracket by the spin. Integer spin commutes; half-integer spin anticommutes. The
theorem is not an extra postulate; it follows from the Lorentz invariance of the bracket and the positivity of the
energy.

The free layer satisfies the theorem because its fields are the display's. The scalar and the vector commute; the
Dirac field anticommutes. The choice is forced, and the forcing is the reason the free layer has exactly two
statistics and not four.

The theorem's content is visible in the mode algebra. A commutator for a half-integer field would produce negative
norm states; an anticommutator for an integer field would produce a Hamiltonian unbounded below. The free layer's
bracket is the unique choice that avoids both.

## The Fock Space

The Fock space is the direct sum of the $n$-particle spaces:

$$
\mathcal F=\left(\bigoplus_{n=0}^{\infty}\mathcal H^{\otimes n}_{\mathrm{sym}}\right)_\text{bosons}
\otimes\left(\bigoplus_{n=0}^{\infty}\wedge^n\mathcal H\right)_\text{fermions} .
$$

The vacuum is the $n=0$ term. The first factor is the symmetric algebra of the bosonic modes and the second the
exterior algebra of the fermionic ones; the total space is the tensor product of the four free fields' Fock spaces. The number operator counts the particles:

$$
N=\int\frac{\mathrm d^3k}{(2\pi)^3}\,a_k^\dagger a_k .
$$

The creation and annihilation operators raise and lower $n$. The space is built from the free modes, so it is exact
for the free theory.

The Fock space is the promotion's output. The classical field is a function; the quantum field is an operator on
this space. The map from one to the other is the mode expansion, and the map is linear.

## The Propagators

The quantised fields have the four propagators:

| field | the propagator |
|---|---|
| Klein–Gordon | $i/(k^2-m^2+i\epsilon)$ |
| Dirac | $i/(\mathbf{g}_{\imath} p_{\imath}-m+i\epsilon)$ |
| Maxwell | the transverse part divided by $k^2$ |
| Proca | the transverse part divided by $k^2-m^2$ |

The propagators are the inverses of the kinetic operators. The next rung derives them from the Gaussian functional
and shows that they are the free layer's only amplitudes.

The $i\epsilon$ is the vacuum boundary condition. It is the statement that the positive-frequency modes propagate
forward and the negative-frequency modes backward. The prescription is the free layer's, and it is exact.

## The Vacuum and Normal Ordering

The vacuum is the no-particle state. Its energy is the zero-point sum:

$$
E_0=\frac12\sum_k\frac{1}{2\pi}\omega_k .
$$

The sum diverges. Normal ordering removes it:

$$
{:}H{:}=H-E_0 .
$$

The subtraction is exact for the free theory, and it is the statement that the vacuum has zero energy by definition.
The finite remainder is the Casimir difference, which the regulator rung states.

Normal ordering is not a change of the theory; it is a choice of the zero of energy. The choice is forced by the
positivity of the energy, and it is the same choice in every free field.

## The Casimir

The Casimir effect is the finite difference between two vacuum energies:

$$
E_{\mathrm{Casimir}}(d)=E_0(d)-E_0(\infty).
$$

The difference is finite and negative for the electromagnetic field between conducting plates; the force is its
derivative. The effect is the free vacuum's one measurable consequence, and it needs no vertex.

The Casimir is the promotion's finite remainder. The divergent part is removed by normal ordering; the finite part
is the boundary dependence. The regulator rung states the details.

## Six Modes, Not Ten Components

**The claim.** The model has **six** on-shell modes: two photon polarisations, two fermion states, two scalar states. The fields carry ten real components between them, and the count of modes is not the count of components; it is what survives the constraints and the free equations, and the arithmetic is $2+2+2$.

**Why the count is a check, not a remark.** Every construction above rests on a mode expansion: one creation operator per mode, one Fock space per carrier, one propagator per carrier. Were the count ten, the Fock spaces would carry the wrong species and every amplitude built on them would belong to a different theory. The count is the single place where the classical half of the category and its quantised half are checked against each other.

**The photon's two.** $k^{2}=0$ is the masslessness; $k\cdot\epsilon=0$ is the Lorenz condition, removing one of the four components of $\epsilon$ and leaving three; the residual gauge transformation $\epsilon\mapsto\epsilon+ik$ identifies one further direction. Two remain. The three removals are a first-class pair and a gauge choice, and the little group of a null momentum, $E(2)$, is where the two-dimensional representation lives.

**The fermion's two.** The Dirac equation is four equations for four components, but $i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ has eigenvalues $\pm m$ on shell and hence rank two, so the solution space is two-dimensional — the two spin projections. The massless case also gives two, because $E(2)$ carries a two-dimensional spin-$\tfrac12$ representation: the one place where massive and massless counts agree.

**The scalar's two.** The Klein–Gordon equation is second order, so its solution space at fixed momentum is two-dimensional; for a complex scalar those two real dimensions are particle and antiparticle.

**Modes are not species.** Each fermion mode has a positive- and a negative-frequency branch, and promotion turns the second into the antiparticle's creation operators: **two modes, four species**. On the photon the same bookkeeping gives two modes and two species, because the negative-frequency branch is not a separate particle. Confusing the two counts is how a Fock space acquires twice the states it has.

**What the count does not depend on.** Interactions. They change which asymptotic states are connected, not how many there are; and where a count depends on the mass — the vector's third polarisation — the article owning the massive branch says so.

## Five Checks

**The bracket check.** The commutator gives Bose–Einstein, the anticommutator Fermi–Dirac. The check is the
statistics.

**The spin check.** Integer spin commutes, half-integer spin anticommutes. The check is the theorem.

**The Fock check.** The Fock space is the direct sum of the $n$-particle spaces; the number operator counts the
particles. The check is the algebra.

**The propagator check.** The four propagators are the four inverses. The check is the pole at the shell.

**The vacuum check.** The zero-point sum is removed by normal ordering; the finite remainder is the Casimir
difference. The check is the energy.

## The Propagator from the Mode Algebra

The propagator is the vacuum expectation of the time-ordered product:

$$
\Delta(x-y)=\langle Th(x)h(y)\rangle_{\mathrm{vac}} .
$$

The mode expansion gives the contraction:

$$
\langle Th(x)h(y)\rangle_{\mathrm{vac}}
=\int\frac{\mathrm d^3k}{(2\pi)^3}\frac{1}{2\omega_k}
\left(e^{-ik(x-y)}\theta(x_{0}-y_{0})+e^{ik(x-y)}\theta(y_{0}-x_{0})\right).
$$

The two terms are the particle and the antiparticle, and the theta functions are the time ordering. The Fourier
transform gives the Feynman propagator

$$
\Delta(k)=\frac{i}{k^2-m^2+i\epsilon},
$$

with the $i\epsilon$ implementing the time ordering. The derivation is the mode algebra's, and it is exact because
the free field is Gaussian.

The propagator is the promotion's output and the chain's input. The next rung builds the generating functional whose
inverse is this propagator, and the two constructions agree.

## Summary

The four free fields are expanded in modes and promoted to operators. Integer spins commute, half-integer spins
anticommute, the Fock space is the direct sum of the $n$-particle spaces, and the propagators are the four inverses.
The vacuum energy is removed by normal ordering, and the finite remainder is the Casimir difference.

## Summary of Notation

| symbol | meaning |
|---|---|
| $a_k,b_k$ | the annihilation operators |
| $a_k^\dagger,b_k^\dagger$ | the creation operators |
| $\mathcal F$ | the Fock space |
| $\Delta$ | the propagator |
| $N$ | the number operator |

## Further Reading

- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the mode expansion and the two statistics.
- Steven Weinberg, *The Quantum Theory of Fields*, vol. I (Cambridge University Press, 1995), for the spin-statistics theorem and the Fock space.
- Matthew D. Schwartz, *Quantum Field Theory and the Standard Model* (Cambridge University Press, 2014), for canonical quantisation and the propagators.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer field content.
