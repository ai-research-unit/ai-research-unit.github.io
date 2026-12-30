# __The Action and the Informational Sector: What the Lagrangian Fixes and What the State Adds__

----> <a href="../articles_physics_simplified/the-action-and-the-informational-sector-what-the-lagrangian-fixes-and-what-the-state-adds_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Material Physics is built by four declarations: a carrier, an action, a promotion and a fluid. This article isolates the first two against the informational sector. The Lagrangian fixes the carrier, the wave operator and the interactions; the state is what carries the information about the system. The question is where the boundary lies: what does the action determine, and what does the state supply that the action alone does not?

**Statement.** An action $S[\Phi]=\int d^4x\,\mathcal L(\Phi,\partial\Phi)$ and a variational principle $\delta S/\delta\Phi=0$ fix the carrier fields, the kinetic and interaction terms, the wave operator and the classical equations of motion. They do not fix a state: the state is a positive functional on the algebra of observables, supplied by the framework's informational sector, evolving under the Hamiltonian that the action's promotion provides. The finite-dimensional information measures — entropy, relative entropy, mutual information, the Gibbs state — are properties of the state, not terms in the action.

**Status.** Framework statement, Informational-Material Relations (bridge article; the action-side statements are Material Physics's, the state-side statements Informational Quantum Physics's). The action's role is standard classical field theory; the state's role is standard quantum mechanics; the article's content is the boundary between them.

## What the Lagrangian Fixes

**Carrier and derivative structure.** The fields and their derivatives in $\mathcal L$ choose the carrier and the order of the wave operator. In the biquaternion corpus the density $\rho$ is the object on the frame; the action is written from the density on a frame, its measure, boundary and dimension, and the quadratic and interaction parts are fixed by the declaration.

**Equations and conservation.** Variation gives the field equations; Noether's theorem gives the conserved currents associated with the action's symmetries. The action therefore fixes the dynamics and the conservation laws of the carrier, and nothing about which state the system occupies.

**No entropy term.** The classical Lagrangian has no entropy term and no temperature: $S$ and $\beta$ are not functions of $\Phi$ alone. Entropy enters when a density on the carrier's configuration space is chosen; that choice is the informational sector's. A thermodynamic relation such as $F=U-\beta^{-1}S$ is a statement about the state and the Hamiltonian, not about the Lagrangian.

## What the State Adds

**The state as a positive functional.** On the finite-dimensional biquaternion algebra the state is a positive Hermitian element of trace one; on the field algebra it is a positive normalised functional. The action does not select it. The preparation, the bath and the constraint select it, and the framework's promotion and thermodynamic closure state how.

**The entropy and its relatives.** The von Neumann entropy, the relative entropy, the mutual information and the discord are functionals of the state. Their inequalities are the information-theoretic laws of the register; the informational-sector articles use them without rewriting the action.

**The thermal state.** The Gibbs state is selected by the free-energy variational principle, not by the action. The action supplies the Hamiltonian $H$ whose exponential is the Gibbs state; the principle that selects the exponential is thermodynamic and informational.

**What the state does not add to the action.** A state cannot change the carrier, the kinetic term, the interaction vertex or the conservation law. If a state could alter the field equation, the Lagrangian would depend on the state and the variational principle would no longer be over the carrier alone. The separation is therefore two-way: the action does not select a state, and a state does not rewrite the action. What a state changes is which solution or which occupation is realised, not the equations that the carrier obeys.

## The Boundary with the Promotion

The action becomes a quantum generator only after promotion: the Peierls bracket is replaced by the commutator and the symplectic space is quantised. The promoted Hamiltonian is the generator of the unitary evolution of the state. The three objects are therefore layered: the action fixes the classical dynamics; the promotion fixes the commutator algebra and the Hamiltonian operator; the informational sector fixes the state on that algebra and its information measures.

## The Four Declarations and Where the Action Sits

Material Physics is declared in four steps, and the action is the first of them:

1. **The carrier.** One algebra, one module and one set of fields. The carrier fixes what can be written in the action and what its terms are allowed to be.
2. **The action.** A scalar functional of the carrier and its derivatives, with a measure, a boundary condition and a truncation. Variation gives the field equations and the Noether currents.
3. **The promotion.** The classical bracket of the action is replaced by a commutator; the promoted Hamiltonian becomes the generator of the state's flow.
4. **The fluid.** The polar rewriting of the field equation produces the continuity equation, the Euler equation and the stress-energy tensor; the thermodynamic closure supplies the local state.

The boundary stated here is between the first two declarations and the last two. The action fixes declarations one and two. The state is supplied by the informational sector, lives on the algebra produced by declaration three, and is transported by the fluid equations of declaration four. A reader who looks for the entropy in the Lagrangian will not find it because the entropy belongs to a declaration that comes after the Lagrangian, not because an entropy term was forgotten.

**The measure and the frame.** The action is written on a frame with a density; the frame supplies the spacetime index, the measure and the dimension of the integral. The density is not yet a probability density: it is the carrier variable on the frame. The probability density is a state, and the passage from one density to the other is the passage from the action's carrier to the informational sector's density element. In the finite-dimensional shadow the carrier variable is the Hermitian element $\tilde Q$ and the probability density is the normalised positive element $\tilde\rho_\Psi$.

## The Finite-Dimensional Shadow: A Qubit

The finite-dimensional specialisation makes the boundary explicit. Let the informational algebra be $\mathbb{B}_\Psi$ and write a state as

$$
\tilde\rho=\tfrac12\left(e_t+i\vec s\cdot\vec e\right),
\qquad \lvert\vec s\rvert\le1.
$$

The state is positive, has unit trace, and has the two eigenvalues $\lambda_\pm=\tfrac12(1\pm\lvert\vec s\rvert)$. Its von Neumann entropy is

$$
S(\tilde\rho)=-\sum_{\pm}\lambda_\pm\log\lambda_\pm,
$$

which is zero at $\lvert\vec s\rvert=1$ and $\log2$ at $\lvert\vec s\rvert=0$. The norm is $N(\tilde\rho)=\tfrac14(1-\lvert\vec s\rvert^2)$, the product of the two weights.

**What the action supplies here.** A quadratic Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$ with a spectrum $\{E_+,E_-\}$. The action fixes the two energies and the operator whose eigenvectors carry the two orthogonal states. It does not fix $\vec s$: every $\vec s$ in the ball is a state on the same algebra and every one of them evolves under the same generator.

**What the state supplies here.** The vector $\vec s$. Its length fixes the entropy and the purity; its direction fixes the polarisation axis. Two states with the same length and opposite directions have the same spectrum and the same entropy and are not the same state. The action cannot distinguish them because the action is a functional of the carrier, not of the state.

**The thermal specialisation.** For the Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$ the Gibbs state is

$$
\tilde\rho_\beta=\frac{e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}}{Z(\beta)},
\qquad
Z(\beta)=\operatorname{tr}e^{-\beta\tilde H_{\Psi,\mathrm{ham}}},
$$

with free energy $F(\beta)=-\beta^{-1}\log Z(\beta)$. The Gibbs state is the stationary point of $F$ at fixed $\beta$; it is selected by the thermodynamic principle, not by the action. The action supplies $\tilde H_{\Psi,\mathrm{ham}}$; the principle supplies the exponential and the inverse temperature.

**A direct check.** For a two-level Hamiltonian with gap $\Delta$, the Gibbs weights are $e^{-\beta E_\pm}/Z$. Their ratio is $e^{-\beta\Delta}$, their sum is one, and the entropy is maximal at $\beta=0$ and tends to zero as $\beta\to\infty$. The check confirms that the exponential is a normalised positive state on the algebra the action fixed, and that its entropy is a functional of that state.

## The Boundary in Both Directions

**What the action determines.** The field content, the kinetic term, the interaction vertices, the wave operator, the symmetries and the conserved currents. It also fixes the Hamiltonian after the canonical and promotion steps; the promoted Hamiltonian is the generator of the state flow.

**What the action does not determine.** The occupation numbers, the initial state, the temperature, the entropy, the correlations between subsystems and the choice between a pure and a mixed preparation. These are properties of the state or of the preparation, not of the Lagrangian. A classical solution is a carrier configuration; it is not a density element and not a probability distribution.

**What the informational sector determines.** The state, its spectrum, its entropy and its relative entropy; the Gibbs state once a Hamiltonian and a temperature are fixed; the monotonicity of the entropy under coarse-graining; the inequalities between entropy, relative entropy and mutual information. The informational sector does not determine the carrier and does not change the Lagrangian.

**The overlap.** The Hamiltonian. The action produces it through the canonical and promotion steps; the informational sector uses it as the generator of the state flow and as the operator in the Gibbs exponential. The overlap is a single object used in two roles, not a mixed layer: the Hamiltonian is fixed by the carrier's dynamics, and the state is fixed separately.

## Checks

- The trace condition $2\,\mathrm{Sc}(\tilde\rho)=1$ is independent of $\vec s$; the action does not enter it.
- The eigenvalues $\lambda_\pm=\tfrac12(1\pm\lvert\vec s\rvert)$ are positive for $\lvert\vec s\rvert<1$ and non-negative on the boundary; the state space is the closed Bloch ball.
- The entropy $S(\tilde\rho)$ is a function of $\lvert\vec s\rvert$ alone; it is invariant under rotations of the Bloch ball and unchanged by any rephasing that leaves the density element fixed.
- The Gibbs state solves $\tilde\rho_\beta=e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}/Z$ with $Z$ the trace of the exponential; the trace is one and the state is positive for every real $\beta$ and every Hermitian $\tilde H_{\Psi,\mathrm{ham}}$.
- Varying the action with respect to the carrier gives the field equation; varying the free energy with respect to the state gives the Gibbs state. The two variations are over different objects and cannot be interchanged.

## The Limits

The boundary stated here is a separation of roles, not a derivation of the informational sector from the action or of the action from the informational sector. The finite-dimensional shadow does not construct the field theory's Hilbert space; it illustrates the state layer on the algebra that the promotion produces. The action is a classical functional; the state is a positive functional on the promoted algebra. The article does not claim that every action admits a unique promotion, nor that every state is Gibbs; it claims only that the action and the state answer different questions and meet in the Hamiltonian.

## The Interpretations

### I.18.a — The Action Fixes the Dynamics, Not the Occupation

The Lagrangian fixes the carrier, the wave operator, the interactions and the conservation laws. The state chooses which occupation, which polarisation and which entropy the system carries. Two solutions of the same field equation with different initial data have the same dynamics and different states; the action cannot tell them apart because it is a functional of the carrier and not of the density element.

### I.18.b — The State Is a Positive Functional on the Promoted Algebra

A state is a normalised positive functional, represented on the finite-dimensional factor by a density element $\tilde\rho_\Psi$ with $2\,\mathrm{Sc}(\tilde\rho_\Psi)=1$. The action does not supply the positivity or the normalisation; those are conditions on the state. The algebra on which the state is defined is supplied by the promotion, not by the Lagrangian alone.

### I.18.c — Entropy Is Not a Term in the Action

The von Neumann entropy, the relative entropy and the mutual information are functionals of the state. They do not appear in the Lagrangian and cannot be obtained by varying it. An entropy term would make the action depend on the state, which would turn the variational principle into a self-consistent equation for the state rather than a statement about the carrier.

### I.18.d — The Gibbs State Is Selected by Free Energy, Not by the Action

The action supplies the Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$; the Gibbs state is the exponential $e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}/Z$ selected by stationarity of the free energy. The inverse temperature is a property of the preparation or the bath, not a coefficient of the Lagrangian. The exponential is a state-level object, while the Hamiltonian is a carrier-level object.

### I.18.e — The Hamiltonian Is the Single Point of Contact

The promoted Hamiltonian is at once the generator of the state's unitary flow and the operator in the Gibbs exponential. It is fixed by the action through the canonical and promotion steps and used by the informational sector as a generator and as a weight. The contact is a shared object, not a shared derivation: neither side derives the other.

## Summary

- The action fixes the carrier, the kinetic and interaction terms, the wave operator, the conservation laws and, after promotion, the Hamiltonian.
- The action does not fix the state: the state is a positive normalised functional supplied by the informational sector.
- Entropy, relative entropy, mutual information and the Gibbs state are state functionals; none is a term in the Lagrangian.
- The Gibbs state is selected by the free-energy principle with the Hamiltonian supplied by the action.
- In the qubit shadow the state is $\tilde\rho=\tfrac12(e_t+i\vec s\cdot\vec e)$ with $\lvert\vec s\rvert\le1$; the action fixes $\tilde H_{\Psi,\mathrm{ham}}$ and the state supplies $\vec s$.
- The action and the state meet in the Hamiltonian; they do not derive each other.

## Status Ledger

| Statement | Status |
|---|---|
| Action fixes carrier, wave operator, interactions, conservation | standard classical field theory |
| State is a positive functional; not fixed by the action | standard quantum mechanics |
| Entropy, relative entropy, mutual information are state functionals | standard |
| Gibbs state selected by the free-energy principle | standard finite-dimensional thermodynamics |
| Boundary statement with promotion and informational sector | framework statement |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S[\Phi]=\int d^4x\,\mathcal L$ | action |
| $\Phi$ | carrier fields |
| $\delta S/\delta\Phi=0$ | field equation |
| $\tilde\rho_{\Psi}$ | state, a positive functional |
| $H$ | Hamiltonian, generator from the promoted action |

## Further Reading

- [The Lagrangian of a Model: Four Declarations Fix One Density](the-lagrangian-of-a-model-four-declarations-fix-one-density.html), the action declaration.
- [The Action as Input: The Quadratic Part, the Interaction Part and the Truncation](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html), the structure of the action.
- [What the Promotion Adds to the Informational Sector](what-the-promotion-adds-to-the-informational-sector-peierls-brackets-commutators-and-the-state.html), the quantisation step.
- [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html), the action-to-fluid chain.
