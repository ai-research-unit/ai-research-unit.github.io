# __The Field Equation and the Informational Sector: The Dynamics the State Obeys__

----> <a href="../articles_physics_simplified/the-field-equation-and-the-informational-sector-the-dynamics-the-state-obeys_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The field equation is the classical statement of how a carrier evolves. The informational sector describes the state of a quantum system and how it evolves. The two meet in the promoted Hamiltonian: the field equation's generator, after promotion, is the Hamiltonian that generates the unitary flow of the state. This article states the meeting and separates what the field equation determines from what the state supplies.

**Statement.** From the action $S[\Phi]$, variation gives the field equations $\delta S/\delta\Phi=0$; after promotion the generator of time evolution is the Hamiltonian operator $\hat H$, and the state $\tilde\rho$ obeys the von Neumann equation

$$
\partial_t\tilde\rho=-\frac{i}{\hbar}[\hat H,\tilde\rho],
$$

equivalently the observables obey $i\hbar\dot{\hat A}=[\hat A,\hat H]$. The field equation fixes $\hat H$ and hence the flow; the state is the initial condition and the information content, supplied by the informational sector. In the fluid picture the same dynamics is written as the Schrödinger fluid equations: continuity for the density and the Hamilton–Jacobi equation for the phase, with the quantum potential.

**Status.** Informational-Material Relations (bridge article); the canonical and fluid formulations are Material Physics's. The article states the relation between the promoted field equation and the finite-dimensional state flow; it adds no new equation.

## The Field Equation's Role

**What it fixes.** The equation of motion of the carrier fields, their wave operator, their interactions and the conservation laws. In the biquaternion corpus the field equation is written for each band's carrier — Yang–Mills with a colour current, Dirac and Klein–Gordon on their own fields, the Proca and scalar cases — and the fluid equations are its polar rewriting.

**What it does not fix.** The state. Two solutions of the same field equation define the same dynamics and different occupations; the field equation does not choose an entropy, a temperature or a density matrix. The classical field configuration is not the quantum state; it is the carrier whose quantised fluctuations are the observables.

## From the Action to the State's Flow

**The chain.** Action $\to$ Euler–Lagrange equation $\to$ canonical Hamiltonian $\to$ promotion (commutator) $\to$ promoted Hamiltonian $\hat H$ $\to$ unitary flow of the state. The chain is Material Physics's four declarations; the informational sector lives on the last two links.

**The finite-dimensional form.** For a finite-dimensional factor the state evolves by $\tilde\rho\mapsto\tilde U\tilde\rho\tilde U^{*}$ with $\tilde U=e^{-it\tilde H_{\Psi,\mathrm{ham}}}$; the generator $\tilde H_{\Psi,\mathrm{ham}}$ is the promoted Hamiltonian. The informational quantities — entropy, relative entropy, mutual information — are computed on $\tilde\rho(t)$ and are conserved or monotone according to the channel; the unitary flow preserves the spectrum and hence the entropy.

## The Fluid Form and the Informational Sector

**The polar rewriting.** Writing the field in density and phase variables converts the field equation into a continuity equation for the density and a Hamilton–Jacobi equation for the phase, with the quantum potential carrying the $\hbar$ correction. This is the Schrödinger fluid form of the action.

**The entropy current.** The fluid formulation makes the entropy current local: the local state has an entropy density, and its divergence is the production. The finite-dimensional article's entropy is the global specialisation; the fluid article's local current is the field-level refinement. The informational sector supplies the entropy function; the fluid supplies its localisation and its conservation law.

**The quantum potential.** The term that distinguishes the fluid from a classical Euler system is the quantum potential; it is the finite-dimensional noncommutativity written in the polar variables. It is not an entropy term and does not change the informational-thermodynamic ledger.

## The Boundary with the Finite-Dimensional Theory

The field equation is a differential equation on the carrier; the state equation is a linear equation on the density cone of the finite-dimensional algebra. The promotion is the bridge, and the finite-dimensional sector is the qubit-level shadow. The article's boundary: the field equation does not select the state; the state does not modify the field equation; the two are joined by the promoted Hamiltonian.

**Why the relation is not a reduction.** Neither side reduces to the other. The field equation is a statement about the carrier in spacetime; the state equation is a statement about a density element on the finite-dimensional or field algebra. The promotion maps one to the other as a generator, but the map is many-to-one on states and one-to-many on solutions: the same generator admits many states, and the same state can be represented on many carriers. The two descriptions are layered, not identical.

## The Derivation in Detail

**From the action to the field equation.** Write the action $S[\Phi]=\int d^4x\,\mathcal L(\Phi,\partial\Phi)$. Variation with respect to $\Phi$ gives the Euler–Lagrange equation

$$
\frac{\delta S}{\delta\Phi}
=\frac{\partial\mathcal L}{\partial\Phi}
-\partial_\mu\frac{\partial\mathcal L}{\partial(\partial_\mu\Phi)}=0.
$$

For a quadratic kinetic term the equation is a wave equation with a mass term; for a gauge field it is a Yang–Mills equation with a current; for a fermion it is a Dirac equation. The equation is local, causal and independent of any state.

**From the field equation to the Hamiltonian.** The canonical Hamiltonian is

$$
H[\Phi,\mathsf{P}]=\int d^3x\left(\mathsf{P}\,\dot\Phi-\mathcal L\right),
$$

with $\mathsf{P}$ the momentum conjugate to $\Phi$. The Hamiltonian generates classical evolution by the Poisson bracket and, after promotion, by the commutator. The promoted Hamiltonian $\hat H$ is the operator that appears in the state equation.

**From the promoted Hamiltonian to the state equation.** On a density element the unitary flow is

$$
\tilde\rho(t)=\tilde U(t)\tilde\rho(0)\tilde U(t)^{*},
\qquad
\tilde U(t)=e^{-it\hat H/\hbar},
$$

which is equivalent to the von Neumann equation

$$
\partial_t\tilde\rho=-\frac{i}{\hbar}[\hat H,\tilde\rho].
$$

The equivalence is exact on any finite-dimensional factor and on a suitable domain for a field theory. The equation is linear in $\tilde\rho$ and preserves trace, positivity and the spectrum.

## The Finite-Dimensional Evolution

**The Bloch picture.** Write the state on the qubit factor as $\tilde\rho=\tfrac12(e_t+i\vec s\cdot\vec e)$. For a Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=\tfrac12(h_0 e_t+\vec h\cdot\vec e)$ the von Neumann equation is equivalent to

$$
\dot{\vec s}=\frac{1}{\hbar}\,\vec h\times\vec s.
$$

The Bloch vector precesses about the Hamiltonian axis $\vec h$ at angular frequency $\lvert\vec h\rvert/\hbar$, with $\lvert\vec s\rvert$ and the entropy constant. The equation is linear in $\vec s$ and is the exact finite-dimensional shadow of the unitary flow.

**What the field equation fixes here.** The operator $\tilde H_{\Psi,\mathrm{ham}}$: its axis, its gap and its zero of energy. Two Hamiltonians with the same spectrum and different axes give different rotations of the same state; the state's initial $\vec s$ is not fixed by the Hamiltonian.

**What the state fixes.** The initial vector $\vec s(0)$ and therefore the orbit. The field equation supplies the generator; the state supplies the point on which the generator acts. The entropy is a function of $\lvert\vec s\rvert$, so it is a constant of the flow and is not determined by the generator's spectrum alone.

## The Fluid Form in Detail

**Density and phase.** Write the carrier in polar variables $\Phi=\sqrt{\rho}\,e^{i\theta}$. The real and imaginary parts of the field equation give the continuity equation and the Hamilton–Jacobi equation:

$$
\partial_t\rho+\nabla\cdot(\rho\nabla\theta)=0,
\qquad
\partial_t\theta+\tfrac12\lvert\nabla\theta\rvert^2+V+\digamma_{\mathrm{qnt}}=0,
$$

where $\digamma_{\mathrm{qnt}}$ is the quantum potential. The continuity equation conserves the number current $j=\rho\nabla\theta$; the Hamilton–Jacobi equation governs the phase.

**The quantum potential.** The term $\digamma_{\mathrm{qnt}}$ is proportional to $\hbar^2$ and contains derivatives of $\sqrt{\rho}$:

$$
\digamma_{\mathrm{qnt}}=-\frac{\hbar^2}{2m}\frac{\nabla^2\sqrt{\rho}}{\sqrt{\rho}}.
$$

It is the noncommutativity of the promoted algebra written in the polar variables. It is not an entropy term, and its presence does not change the informational-thermodynamic ledger; it modifies the phase dynamics, not the definition of entropy.

**The entropy current.** The local state on a slice has an entropy density $s$; the associated current is $s_\mu=s u_\mu$ with $u_\mu$ the fluid four-velocity. Its divergence is the entropy production $\sigma\ge0$, with equality for reversible flow. The global entropy is the integral of $s$ over a slice; in the finite-dimensional case the same quantity is $S(\tilde\rho)=-\operatorname{tr}(\tilde\rho\log\tilde\rho)$.

**What the fluid adds and what it does not.** The fluid formulation localises the state, attaches the entropy to a current and writes the second law as a divergence inequality. It does not supply a new state functional: the entropy density is the local value of the same state entropy, and the production is fixed by the dissipative terms of the state. The quantum potential modifies the fluid's equations but not its entropy definition.

## Checks

- The Euler–Lagrange equation is local and independent of the state; changing $\tilde\rho$ does not change it.
- The promoted Hamiltonian is Hermitian; the von Neumann equation preserves trace, positivity and the spectrum.
- In the qubit shadow the Bloch equation $\dot{\vec s}=\vec h\times\vec s/\hbar$ preserves $\lvert\vec s\rvert$ and hence the entropy.
- The continuity equation conserves the number current; the stress-energy tensor is conserved by the Noether argument for translations.
- The entropy production $\sigma$ is non-negative for dissipative flow and vanishes for reversible flow.
- The quantum potential vanishes as $\hbar\to0$, recovering the classical Hamilton–Jacobi equation.

## The Limits

The field equation does not select a state, and the state does not modify the field equation. The finite-dimensional shadow is a qubit truncation and not the field theory's Hilbert space. The fluid form is a rewriting of the field equation and not a new theory; the quantum potential is not an entropy. The entropy current requires a local thermal state and a thermodynamic closure; without them the state's entropy has no local current. The article states the relation between the two equations and does not claim that one derives the other.

## The Interpretations

### I.18.k — The Field Equation Fixes the Generator, Not the State

Variation of the action gives the field equation; the canonical and promotion steps turn its Hamiltonian into the generator $\hat H$ of the state's flow. The field equation and $\hat H$ are fixed by the carrier. The state is the initial condition and the occupation; it is not an input to the field equation and does not change its form.

### I.18.l — The State Equation Is the Unitary Flow of a Density Element

The state obeys the von Neumann equation $\partial_t\tilde\rho=-i[\hat H,\tilde\rho]/\hbar$, equivalently the unitary congruence $\tilde\rho\mapsto\tilde U\tilde\rho\tilde U^{*}$. On the qubit factor this is precession of the Bloch vector at constant length. The flow is linear in the state and preserves trace, positivity and the spectrum.

### I.18.m — The Quantum Potential Is Noncommutativity in Polar Variables

The quantum potential in the Schrödinger fluid form is proportional to $\hbar^2$ and vanishes in the classical limit. It is the promoted algebra's noncommutativity written in density and phase. It is not an entropy term and does not alter the informational-thermodynamic ledger.

### I.18.n — The Entropy Is Conserved by the Unitary Flow and Is a State Functional

The unitary congruence preserves the eigenvalues of the state and therefore its entropy. The entropy is a function of the state, not of the generator; the field equation fixes the generator. The entropy current of the fluid is the local form of the same state functional and its production is non-negative.

## Summary

- The field equation follows from variation of the action and fixes the carrier dynamics, the wave operator and the interactions.
- After promotion its Hamiltonian $\hat H$ generates the unitary flow of the state; the finite-dimensional shadow is the von Neumann equation and Bloch precession.
- The field equation does not select the state; the state does not modify the field equation; the two meet at the promoted Hamiltonian.
- The polar rewriting gives continuity plus Hamilton–Jacobi with a quantum potential proportional to $\hbar^2$; the entropy current is the local flux of the state entropy.
- The unitary flow preserves the spectrum and the entropy, so the entropy is a state functional and not a dynamical output of the generator.
- The finite-dimensional and fluid descriptions are shadows and rewritings, not derivations of one another.

## Status Ledger

| Statement | Status |
|---|---|
| Field equation from variation of the action | standard |
| Promotion gives $\hat H$; von Neumann/Heisenberg flow | standard |
| Schrödinger fluid form; continuity and Hamilton–Jacobi | standard |
| Entropy is conserved by unitary flow and is a state functional | standard |
| Field equation does not fix state; state does not change field equation | boundary statement |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Phi$ | carrier field |
| $\delta S/\delta\Phi=0$ | field equation |
| $\hat H$ | promoted Hamiltonian |
| $\tilde\rho(t)$ | state, von Neumann evolution |
| $\tilde H_{\Psi,\mathrm{ham}}$ | finite-dimensional Hamiltonian |

## Further Reading

- [What the Promotion Adds to the Informational Sector](what-the-promotion-adds-to-the-informational-sector-peierls-brackets-commutators-and-the-state.html), the intermediate step.
- [Schrödinger Fluid Equations from the Polar Action](schrodinger-fluid-equations-from-the-polar-action.html), the fluid rewriting.
- [The Action and the Informational Sector](the-action-and-the-informational-sector-what-the-lagrangian-fixes-and-what-the-state-adds.html), the action's role.
- [The Fluid Equations and the Informational Sector](the-fluid-equations-and-the-informational-sector-the-local-entropy-current.html), the local entropy current.
