# __The Collapse of the Fock Space: One History in Place of a Superposition__

----> <a href="../articles_physics_simplified/the-collapse-of-the-fock-space-one-history-in-place-of-a-superposition_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The promotion turns a classical field into an operator on a Fock space. The classical limit runs
the promotion backwards. What exactly is lost on the way back, and what is left? The answer separates two objects
that the quantum theory keeps in one symbol: a Green's function and a transition amplitude.

**The claim.** The mode amplitudes become $c$-numbers, the number operator's commutator vanishes, and with it the
antisymmetric part of the two-point function — the part that carries the transition amplitude. What survives is the
symmetric part, whose source-response piece is the Green's function of the classical equation. That is why the
propagator can be read on
both sides of the corner and the cross section cannot.

**The answer.**

$$
\boxed{\;G_2=\underbrace{\tfrac12\langle\{\phi(x),\phi(y)\}\rangle}_{\text{survives, a Green's function}}
+\underbrace{\tfrac12\langle[\phi(x),\phi(y)]\rangle}_{\text{vanishes with}\ \frac{h}{2\pi},\ \text{the amplitude}}.\;}
$$

**The four parts.** (1) The corner is $\varepsilon_{\mathrm{cls}}\to0$; the coordinate is the one the commutator carries. (2) The term
it deletes is the antisymmetric part of the two-point function, not a row of the density. (3) The number it prints is
zero for that part, and the surviving part is $\frac{h}{2\pi}$-free. (4) What it refuses is a transition probability: without
the antisymmetric part there is no amplitude, and without an amplitude the cross section has no numerator.

**Standing.** The promotion is the four canonical quantisations of [the Promotion
article](../articles_physics/the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html);
the propagators are the four inverses of [the Chain
article](../articles_physics/the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators.html);
the emptiness of the $S$-matrix is [the Empty
Diagram](../articles_physics/the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section.html). This
article is the corner's version of all three: what the three objects become when $\frac{h}{2\pi}$ goes to zero.

## The Promotion

The promotion is a substitution, and the substitution has a parameter in it.

**The mode expansion.** A free field is written

$$
\phi(x)=\int\frac{\mathrm d^{3}p}{(2\pi)^{3}}\frac{1}{\sqrt{2E_p}}
\left(a_p e^{-ip\cdot x}+a^{\dagger}_p e^{ip\cdot x}\right),
$$

with $[a_p,a_q^{\dagger}]=\frac{h}{2\pi}\,(2\pi)^{3}\delta^{3}(\mathbf p-\mathbf q)$ for a boson and the anticommutator for a
fermion. The whole quantum content sits in the right-hand side: the field is a sum of operators whose only
non-commutativity is $\frac{h}{2\pi}$.

**The collapse.** Send $\varepsilon_{\mathrm{cls}}\to0$. The commutator vanishes, so $a_p$ and $a_q^{\dagger}$ commute and can both be
diagonalised; the Fock space, which was a tower of $n$-particle subspaces, becomes a single representation in which
every mode has a definite amplitude. That is one history — one classical field configuration — in place of a
superposition of occupation numbers.

**The coherent-state reading.** A coherent state $|\alpha\rangle$ with $a|\alpha\rangle=\alpha|\alpha\rangle$ has
width $\sqrt{\frac{h}{2\pi}}$ in the field; as $\varepsilon_{\mathrm{cls}}\to0$ it becomes a delta function on the classical configuration
$\phi_{\mathrm{cl}}$. The classical limit is the statement that the state becomes an eigenstate of the field with
zero spread, and the eigenstate is the history.

**What the collapse is not.** It is not decoherence. Decoherence selects one branch of a superposition and leaves
the others as an environment; the corner removes the other branches altogether, because it removes the algebra that
made them distinct. A superposition of one particle and two is not selected against; it ceases to be expressible.

## The Chain

The two-point function is the object the chain computes, and it splits into two pieces with different limits.

**The decomposition.** For any field,

$$
\langle\phi(x)\phi(y)\rangle
=\tfrac12\langle\{\phi(x),\phi(y)\}\rangle+\tfrac12\langle[\phi(x),\phi(y)]\rangle .
$$

The first term is the Hadamard function, symmetric under $x\leftrightarrow y$; the second is the commutator function,
antisymmetric. In the free theory the second is a $c$-number multiple of the identity, proportional to $\frac{h}{2\pi}$; the
first is the sum of the vacuum fluctuation and the classical correlation.

**The commutator function.** Explicitly,

$$
[\phi(x),\phi(y)]=\frac{h}{2\pi}\int\frac{\mathrm d^{3}p}{(2\pi)^{3}}\frac{1}{2E_p}
\left(e^{-ip\cdot(x-y)}-e^{ip\cdot(x-y)}\right),
$$

and the right-hand side is $\frac{h}{2\pi}$ times a $\frac{h}{2\pi}$-independent distribution. So the antisymmetric part is the one
that carries the quantum of action, and it is the one the corner deletes.

**The symmetric part.** The symmetric part is not $\frac{h}{2\pi}$-free term by term — the vacuum piece is $\frac{h}{4\pi}$ times
the same distribution — but the piece that survives as a Green's function is the response to a source, and that piece
is fixed by the classical equation. In the limit the propagator becomes

$$
G(x-y)=\int\frac{\mathrm d^{4}p}{(2\pi)^{4}}\frac{e^{-ip\cdot(x-y)}}{p^{2}-m^{2}+i\epsilon},
$$

which contains no $\frac{h}{2\pi}$ at all. For $m=0$ it is $1/(4\pi^{2}(x^{2}-i\epsilon))$, a pure number distribution.

**Why the split is the article.** The propagator is the symmetric, $\frac{h}{2\pi}$-free half; the transition amplitude is the
antisymmetric, $\frac{h}{2\pi}$-carrying half. The corner keeps the first and deletes the second, and that single split
explains every "readable on both sides" statement in the plan.

## The Solutions

The classical solutions are the configurations the collapsed state is peaked on, and their Green's function is what
survives.

**The equation.** The classical field solves $K\phi=J$, where $K$ is the quadratic operator of the density. The
Green's function is its inverse, $KG=\delta$. The inverse is a property of the operator, not of a state, so it is the
same object before and after the promotion's inverse.

**The boundary conditions.** The retarded, advanced and Feynman Green's functions differ by solutions of the
homogeneous equation. The quantum Feynman propagator selects one combination by the $i\epsilon$; the classical
retarded Green's function selects another by causality. The corner does not erase the difference — it makes it
visible as a choice of boundary condition rather than a choice of vacuum.

**What the solutions carry.** A classical solution carries an amplitude and a phase, and the phase is what the
short-wavelength corner expands. It carries no occupation number, because there is no number operator left to count
with. The mode expansion survives as a Fourier decomposition of a function, not as a sum over particles.

**What is lost.** The particle interpretation: a solution is not a state with $n$ quanta, and a superposition of two
solutions is not a superposition of two occupation numbers. The energy is the integral of the stress tensor, not the
sum of $\frac{h}{2\pi}\omega$ over occupied modes. Those two statements agree in the mean and differ in the fluctuation, and
the difference is the whole of the corner's content.

## Neighbouring Objects

The propagator and the cross section sit next to each other in every textbook and behave completely differently at
the corner.

**The propagator.** It is an inverse. It appears in the classical response $\phi=GJ$ and in the quantum two-point
function, and the two appearances are the same formula because the symmetric part of the two-point function is the
inverse. Nothing about the inverse needs an amplitude.

**The cross section.** It is a ratio of a rate to a flux, and the rate is a squared matrix element. The matrix
element is the antisymmetric part's descendant: it is the overlap of an in-state with an out-state, and the overlap
is a phase times a modulus. With the antisymmetric part gone, the overlap is a phase alone; its modulus is one, and
the rate is zero over zero.

**The optical theorem.** It relates the forward amplitude's imaginary part to the total cross section. The imaginary
part is the spectral density, which is the antisymmetric part's Fourier transform; the theorem survives as an
identity $0=0$ and is useless as a computation.

**The comparison the article wants.** Every other corner in the plan deletes a term of the density or a correction to
one. This corner deletes a *part of a correlator* and leaves the correlator's other part intact. That is why it can
be stated without touching a single row, and why it is the corner a reader is most likely to mistake for a
truncation: the object that disappears is not small, it is absent from the algebra.

## Origin of the Model

The corner's origin is the correspondence principle, stated as a dimension count rather than as a slogan.

**The count per mode.** A single bosonic mode's quantum state space is the Fock space, of countably infinite
dimension; its classical state space is the phase plane, of dimension two. The corner replaces the first by the
second, and the replacement is exact:

$$
\operatorname{span}\{|0\rangle,|1\rangle,|2\rangle,\dots\}\ \longrightarrow\ \mathbb{R}^{2}=\{(q,p)\},
\qquad
\infty\ \longrightarrow\ 2 .
$$

Nothing is truncated. The Fock space's basis is infinite, but every state in it is a superposition of two coherent
labels, and the labels are what the corner keeps. That is why the corner is called a collapse of the Fock space and
not a truncation of it: no basis vector is discarded, and the object that remains is not a subspace.

**Ehrenfest, exactly.** For a free field the expectation values obey the classical equations with no correction term,

$$
\frac{\mathrm d}{\mathrm dt}\langle q\rangle=\frac{\langle p\rangle}{m},\qquad
\frac{\mathrm d}{\mathrm dt}\langle p\rangle=-m\omega^{2}\langle q\rangle ,
$$

and the only thing a general state adds is a spread about the mean. The corner's $c$-number amplitudes are that
mean, taken as the state. In an interacting theory the same two equations carry a force term and a correction, and
the correction is where the corner's error would live; here it is absent because there is no force to average.

**The number operator.** $[N,a]=-a$ and $[N,a^{\dagger}]=a^{\dagger}$ belong to the algebra and survive the corner
untouched. What vanishes is the commutator of $N$ with a *bilinear*, because a bilinear is what builds a transition
amplitude. That is why the collapse is visible in the two-point function and not in the algebra: the algebra keeps
its shape and loses its matrix elements.

**The one history.** A history is a trajectory in the phase plane; a superposition is a distribution over such
trajectories. The corner keeps the first and drops the second, and the dropping is not a measurement. It is a
restriction of the state space, and it applies to every state at once. That is the precise contrast with collapse in
the measurement sense, which picks one history out of a superposition the theory still carries — a distinction the
boxed equation of the introduction makes in the language of the two-point function.

## Checks

1. The commutator. $[a_p,a_q^{\dagger}]=\frac{h}{2\pi}(2\pi)^{3}\delta^{3}(\mathbf p-\mathbf q)$, so the mode algebra is
   commutative as $\varepsilon_{\mathrm{cls}}\to0$.
2. The number operator. $[N,a_p]=-\frac{ha_p}{2\pi}$, so $N$ becomes a $c$-number as $\varepsilon_{\mathrm{cls}}\to0$ and the tower of $n$-particle states
   collapses to one label.
3. The split. $G_2=\tfrac12\langle\{\phi\phi\}\rangle+\tfrac12\langle[\phi\phi]\rangle$; the second term is
   $\frac{h}{2\pi}$ times a fixed distribution.
4. The massless Green's function. $G(x)=1/(4\pi^{2}(x^{2}-i\epsilon))$, with no $\frac{h}{2\pi}$ in it.
5. The ratio. $|[\phi,\phi]|/|\{\phi,\phi\}|=\mathcal O(\frac{h}{2\pi})$, so the deleted part is a fraction $\frac{h}{2\pi}$ of the
   kept part — and the fraction is what a cross section measures.
6. The rate. $S=1$ gives $\mathcal M=0$; $|\mathcal M|^{2}=0$ and the flux is nonzero, so the cross section is
   $0/0$ rather than a number.

## Summary

The promotion puts the quantum of action into a single place: the commutator of the mode amplitudes. The classical
limit removes it there, and the Fock space collapses to one history.

The two-point function splits into a symmetric part and an antisymmetric part. The antisymmetric part is the
transition amplitude; it is proportional to $\frac{h}{2\pi}$ and vanishes. The symmetric part is the Green's function of the
classical equation; it is $\frac{h}{2\pi}$-free and survives.

That split is why the propagator can be read on both sides of the corner and the cross section cannot. A propagator
is an inverse, and an inverse does not need an amplitude. A cross section is a squared overlap, and the overlap has
gone with the algebra.

## Summary of Notation

| symbol | meaning |
|---|---|
| $a_p,a_p^{\dagger}$ | the mode amplitudes |
| $N$ | the number operator $a^{\dagger}a$ |
| $G_2$ | the two-point function |
| $[\phi,\phi]$ | the commutator function, the antisymmetric part |
| $\{\phi,\phi\}$ | the Hadamard function, the symmetric part |
| $G(x-y)$ | the classical Green's function |
| $N$ | the number operator |
| $a$, $a^{\dagger}$ | the annihilation and creation operators of one mode |
| $(q,p)$ | the classical phase-plane coordinates of one mode |

## Further Reading

- [The Promotion of the Free Fields: Four Canonical Quantisations and Two Statistics](../articles_physics/the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html). The substitution this article inverts.
- [The Free Fields' Second Quantisation: The Field Operator and the Fock Space](../articles_physics/the-free-fields-second-quantisation-the-field-operator-and-the-fock-space.html). The space that collapses.
- [The Chain of the Free Layer: The Gaussian Functional and the Four Propagators](../articles_physics/the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators.html). The inverses that survive.
- [The Empty Diagram: The Free S-Matrix and Why There Is No Cross Section](../articles_physics/the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section.html). Why the numerator is absent.
- [The Classical Limit Does Not Make Fermions Commute: Grassmann Numbers and Twelve Dirac Fields](../articles_physics/the-classical-limit-does-not-make-fermions-commute-grassmann-numbers-and-twelve-dirac-fields.html). The companion article, on what the corner cannot remove.
- [The Empty Diagram: The Free $S$-Matrix and Why There Is No Cross Section](../articles_physics/the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section.html). The amplitude the antisymmetric part would have supplied.
