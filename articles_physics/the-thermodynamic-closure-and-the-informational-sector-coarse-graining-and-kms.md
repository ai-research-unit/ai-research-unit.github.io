# __The Thermodynamic Closure and the Informational Sector: Coarse-Graining and KMS__

----> <a href="../articles_physics_simplified/the-thermodynamic-closure-and-the-informational-sector-coarse-graining-and-kms_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The fluid equations leave the pressure and the temperature undetermined. The thermodynamic closure supplies them: it puts a local thermal state on the fluid, fixes the equation of state, and writes the free-energy functional whose stationarity is the local state. In the biquaternion framework the closure's finite-dimensional shadow is the Gibbs state, the KMS condition and the entropy functional of the informational sector. This article states the relation between the closure and that sector.

**Statement.** The closure takes the fluid data — a density, a frame and the pressure supplied by the action — together with the thermal parameter $\Theta=\beta\,\lvert\vec h_{\Psi}\rvert$, and returns a local thermal state: the local Gibbs state on the local algebra, with free-energy functional $F_{\mathrm{loc}}$, equation of state, KMS condition and entropy current. Its three tests are determinacy (exact for rigid flow, to zeroth order in the expansion otherwise), consistency (Euler and Gibbs–Duhem relations) and integrability (one potential per proper volume). The finite-dimensional specialisation is the Gibbs state of the informational sector; the field-level construction is Material Physics's thermodynamic section.

**Status.** Framework statement, Informational-Material Relations (bridge article), with the thermodynamic section of Material Physics owning the field-level theorems. The article boundaries the closure against the informational sector; no new thermodynamic identity is claimed.

## What the Closure Supplies

**The local state.** At each event the closure selects a density element on the local algebra — the local Gibbs state — from the fluid data and the thermal parameter. The temperature is not a term of the action; it is the parameter of the local state, fixed by the closure's consistency and the fluid's flow.

**The equation of state and the free-energy functional.** The closure's equation of state is the stationarity condition of the free-energy functional $F$, which makes Euler, Gibbs–Duhem and the Maxwell relations one functional's calculus. The closure therefore turns the equation of state from a stipulation into a variation.

**The three tests.** Determinacy fails to a stated order for the quantum part of the pressure; consistency needs the Euler and Gibbs–Duhem relations in the corpus's variable $\beta$; integrability needs one potential per proper volume and fails for a fitted equation of state. These tests are Material Physics's; the article states them and cites the thermodynamic section.

## The Informational Sector's Contribution

**The finite-dimensional laws.** The Gibbs state, the free-energy variational principle, the KMS condition, the modular Hamiltonian and the relative entropy are proved in the informational sector on $\mathbb{B}_{\Psi}$ and its register. They are the finite-dimensional specialisations of the closure's local thermodynamic state: a local algebra is a factor, and a local Gibbs state is its Gibbs density element.

**The entropy functional and coarse-graining.** The entropy is a functional of the local state, not a field in the action. Coarse-graining is the operation that produces the local state from the more detailed quantum state; the entropy of the coarse-grained state is larger, the statement of the data-processing inequality. The closure uses this monotonicity in its consistency tests. The absorbed *Coarse-Graining and the Biquaternion Entropy Functional* states the construction; this article records the relation.

**What the closure adds to the sector.** Spacetime: the closure is local, covariant and tied to the fluid frame. The informational sector on $\mathbb{B}_{\Psi}$ is the finite-dimensional, non-covariant specialisation. Conversely the closure has no entropy without the sector's state functionals; the two are layered.

## The Boundary with the Thermodynamic Section

Material Physics's thermodynamic section owns: the definition of thermality, the local thermal state, the free-energy functional at finite temperature, the chemical potential as the phase's frequency, the count of independent local data and the quantum part of the pressure. This article owns the boundary statement: the closure's local Gibbs state is the field-level image of the finite-dimensional Gibbs state; the finite-dimensional KMS is the shadow of the field-level KMS; the informational sector is the finite-dimensional state theory on which the closure's counting rests. The article does not restate the field-level theorems.

**The boundary in one sentence.** The closure is the field-level rule that turns fluid data into a local thermal state; the informational sector is the finite-dimensional theory of the state and its entropy; the two meet because a local algebra is a factor and its Gibbs state is the finite-dimensional Gibbs density element.

## The Local Gibbs State in Detail

**The construction.** The closure is given the fluid data: the density, the four-velocity frame and the pressure supplied by the action. It is also given the thermal parameter $\Theta=\beta\lvert\vec h_\Psi\rvert$. It returns the local thermal state

$$
\tilde\rho_{\mathrm{loc}}
=\frac{e^{-\beta\tilde H_{\mathrm{loc}}}}{Z_{\mathrm{loc}}},
\qquad
Z_{\mathrm{loc}}=\operatorname{tr}e^{-\beta\tilde H_{\mathrm{loc}}}.
$$

The operator $\tilde H_{\mathrm{loc}}$ is the local Hamiltonian constructed from the fluid frame and the carrier; the coefficient $\beta$ is the inverse temperature.

**What is fixed by the closure.** The temperature, the equation of state, the free-energy functional and the local entropy. The temperature is not a term of the action and is not a function of the carrier alone: it is the parameter of the local state, fixed by the closure's consistency and by the flow.

**What is not fixed by the closure.** The global state when correlations cross regions, the preparation history and the value of the transport coefficients. The closure is local; it supplies a density element at each event and a consistency condition between neighboring events, not a single global state.

**The thermal parameter.** On the informational side, writing the local state as $\tilde\rho=\tfrac12(e_t+i\vec s\cdot\vec e)$, the inverse temperature is the ratio of the Hamiltonian gap to the thermal parameter. The notation $\Theta=\beta\lvert\vec h_\Psi\rvert$ records the dimensionless combination that the local Gibbs weights depend on. At $\Theta\to\infty$ the state approaches the maximally mixed centre; at $\Theta\to0$ it approaches the pure ground state when the gap is non-zero.

## The KMS Condition

**The statement.** For a thermal state at inverse temperature $\beta$ the correlation functions satisfy the Kubo–Martin–Schwinger condition

$$
\langle A(t)B(0)\rangle_\beta
=\langle B(0)A(t-i\hbar\beta)\rangle_\beta,
$$

with the analytic continuation in the complex time plane. The condition characterises thermal equilibrium: it is the statement that the thermal state is invariant under the modular flow generated by $\tilde H_{\mathrm{loc}}$.

**The finite-dimensional shadow.** On a finite-dimensional factor the KMS condition is an identity for the Gibbs state $\tilde\rho_\beta=e^{-\beta\tilde H}/Z$. For any two operators $A,B$,

$$
\operatorname{tr}\left(\tilde\rho_\beta A B(t)\right)
=\operatorname{tr}\left(\tilde\rho_\beta B(t-i\hbar\beta)A\right),
$$

which follows by cyclicity of the trace and the commutation of $e^{-\beta\tilde H}$ with the time translation. The finite-dimensional statement is exact, not a limit.

**The modular Hamiltonian.** On the Gibbs state the modular Hamiltonian is $\tilde K=\beta\tilde H$; the modular flow is the same unitary flow as the Hamiltonian one, with the time rescaled by $\beta$. The relative entropy to the Gibbs state is the free-energy difference:

$$
D(\tilde\rho\Vert\tilde\rho_\beta)
=\beta\left(F(\tilde\rho)-F(\tilde\rho_\beta)\right)\ge0.
$$

The modular Hamiltonian is therefore the bridge between the thermodynamic free energy and the information-theoretic relative entropy.

## The Three Tests

**Determinacy.** Given the fluid data and the thermal parameter, is the local state fixed? The closure is exact for rigid flow, and to zeroth order in the gradient expansion otherwise. The failure at higher order is the quantum part of the pressure, which is not determined by the classical fluid data alone. The test therefore has a stated domain and a stated order of accuracy.

**Consistency.** Does the closure agree with the Euler equation and the Gibbs–Duhem relation? The equation of state, the free-energy functional and the entropy density must satisfy the thermodynamic identities in the corpus's variable $\beta$. A closure that does not satisfy them would not be a thermodynamic state and would not preserve the second law.

**Integrability.** Is there one potential per proper volume? The free-energy functional must be a single functional whose variation gives the equation of state, the entropy and the pressure. A fitted equation of state need not be integrable; the closure's test excludes such fits and requires the potential to exist.

**Why three tests.** The tests check three different things: determinacy checks that the state is well-defined, consistency checks that it satisfies the thermodynamic identities, integrability checks that it comes from a single functional. Passing all three is the closure's notion of a valid local thermal state.

## Coarse-Graining and the Entropy Functional

**The coarse-graining map.** Start with a fine-grained state $\tilde\rho$ on a detailed algebra and apply a channel $\mathcal E$ that forgets some data. The coarse-grained state is $\tilde\rho'=\mathcal E(\tilde\rho)$. The channel is a completely positive trace-preserving map on the finite-dimensional factor, and on the field algebra it is a conditional expectation or a partial trace.

**Data processing.** The von Neumann entropy is non-decreasing under coarse-graining, and the relative entropy is non-increasing:

$$
S(\mathcal E(\tilde\rho))\ge S(\tilde\rho),
\qquad
D(\mathcal E(\tilde\rho)\Vert\mathcal E(\tilde\sigma))
\le D(\tilde\rho\Vert\tilde\sigma).
$$

The first inequality says that forgetting cannot lower the entropy; the second says that forgetting cannot increase distinguishability. The entropy of the coarse-grained state is the local thermodynamic entropy on the coarse algebra.

**What coarse-graining adds to the closure.** The closure needs a notion of local state; coarse-graining produces it from a more detailed state. The entropy functional is the quantity whose monotonicity guarantees that the closure's entropy production is non-negative. Without the state theory the closure would have a local Gibbs ansatz but no information-theoretic justification for its entropy.

**What the closure adds to coarse-graining.** Spacetime. The finite-dimensional coarse-graining is a map on a factor; the closure makes it local, covariant and tied to the fluid frame. The closure's local algebra varies from event to event, while the finite-dimensional register is a single factor.

## The Finite-Dimensional Shadow: A Worked Case

Let the local Hamiltonian on the qubit factor be $\tilde H=\tfrac12(\Delta\,\tilde\sigma_z+\ldots)$ with gap $\Delta$. The Gibbs state is diagonal in the energy basis with weights

$$
\lambda_\pm=\frac{e^{\mp\beta\Delta/2}}{2\cosh(\beta\Delta/2)}.
$$

The free energy is $F=-\beta^{-1}\log Z$ with $Z=2\cosh(\beta\Delta/2)$. The entropy is

$$
S(\beta)=\log\left(2\cosh\frac{\beta\Delta}{2}\right)
-\frac{\beta\Delta}{2}\tanh\frac{\beta\Delta}{2}.
$$

At $\beta=0$ the weights are equal and $S=\log2$; as $\beta\to\infty$ the lower weight dominates and $S\to0$. The relative entropy to the Gibbs state is the free-energy difference divided by $\beta$, non-negative and zero exactly at $\tilde\rho=\tilde\rho_\beta$.

**The KMS check.** For any operator $A$, the two-point function $\langle A(t)A(0)\rangle_\beta$ is a sum of two exponentials with weights $\lambda_\pm$; the analytic continuation $t\mapsto t-i\hbar\beta$ swaps the weights and gives the KMS identity. The check is exact on the two-dimensional factor.

## Checks

- The local Gibbs state has trace one and positive spectrum for every real $\beta$ and Hermitian $\tilde H_{\mathrm{loc}}$.
- The KMS identity holds for the Gibbs state by cyclicity of the trace and the commutation of $e^{-\beta\tilde H}$ with time translation.
- The relative entropy to the Gibbs state equals $\beta(F-F_\beta)\ge0$, vanishing exactly at the Gibbs state.
- Coarse-graining increases the entropy and decreases the relative entropy; the production of the fluid entropy current is non-negative.
- The thermal parameter $\Theta=\beta\lvert\vec h_\Psi\rvert$ controls the dimensionless Gibbs weights; at $\Theta\to\infty$ the state approaches the maximally mixed centre, at $\Theta\to0$ the ground state.
- The three tests are satisfied by the Gibbs state of a quadratic local Hamiltonian and fail for a non-integrable fitted equation of state.

## The Limits

The thermodynamic closure is a framework statement, not a derivation of thermodynamics from the algebra. The local Gibbs state is exact for rigid flow and to zeroth order in the gradient expansion otherwise; it does not supply the quantum part of the pressure. The finite-dimensional Gibbs, KMS and modular Hamiltonian are the shadow of the field-level construction, not its derivation. Coarse-graining is a state-level operation and does not select a dynamics. The three tests are Material Physics's consistency conditions; they are not a proof that every fluid admits a closure.

## The Interpretations

### I.18.s — The Local Gibbs State Is the Field-Level Image of the Finite-Dimensional Gibbs State

The closure selects a density element at each event from the fluid data and the thermal parameter. Its formula is the exponential of the local Hamiltonian divided by its trace, exactly the Gibbs form of the finite-dimensional state theory. The finite-dimensional Gibbs state is the specialisation when the local algebra is a single factor and the frame is fixed.

### I.18.t — The KMS Condition Is the Thermal Equilibrium Condition

The KMS identity relates the two-point function at time $t$ to the same function at $t-i\hbar\beta$. It characterises the Gibbs state and is exact on a finite-dimensional factor. The modular Hamiltonian $\tilde K=\beta\tilde H$ generates the modular flow, and the relative entropy to the Gibbs state is $\beta$ times the free-energy difference.

### I.18.u — Coarse-Graining Is the Entropy-Monotone Operation

A channel that forgets data increases the entropy and decreases the relative entropy. The coarse-grained state is the local state of the closure; its entropy is the local thermodynamic entropy. The monotonicity is the information-theoretic content of the second law used by the closure's consistency tests.

### I.18.v — The Closure Adds Spacetime, the Sector Adds the State Functionals

The closure is local, covariant and tied to the fluid frame; the informational sector supplies the entropy, relative entropy and modular Hamiltonian on the local algebras. Neither alone gives the thermodynamic state: the closure has no entropy without the state theory, and the state theory has no local current without the closure.

## Summary

- The closure turns fluid data and the thermal parameter $\Theta=\beta\lvert\vec h_\Psi\rvert$ into a local Gibbs state, an equation of state, a free-energy functional, a KMS condition and an entropy current.
- Its three tests are determinacy, consistency and integrability; determinacy is exact for rigid flow and to stated order otherwise.
- The finite-dimensional Gibbs state, KMS condition, modular Hamiltonian and relative entropy are the shadow of the closure's local thermal state.
- Coarse-graining raises the entropy and lowers the relative entropy; the closure uses this monotonicity in its consistency tests.
- The closure adds spacetime, covariance and the fluid frame to the finite-dimensional sector; the sector adds the state functionals the closure needs.
- The closure is a framework statement; it does not derive thermodynamics from the algebra or supply the quantum part of the pressure.

## Status Ledger

| Statement | Status |
|---|---|
| Local Gibbs state from fluid data and $\Theta$ | framework (Material Physics thermodynamic section) |
| Free-energy functional and equation of state | framework (thermodynamic section) |
| Three tests: determinacy, consistency, integrability | framework (thermodynamic section) |
| Finite-dimensional Gibbs, KMS, entropy as the shadow | standard; proved in the informational sector |
| Coarse-graining monotonicity | standard data processing |
| No entropy term in the action | boundary statement |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ | thermal parameter |
| $F_{\mathrm{loc}}$ | local free-energy functional |
| $\tilde\rho_\beta$ | local Gibbs state, finite-dimensional shadow |
| KMS | Kubo–Martin–Schwinger condition |

## Further Reading

- [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html), the closure's place in the chain.
- [Coarse-Graining and the Biquaternion Entropy Functional](coarse-graining-and-the-biquaternion-entropy-functional.html), the absorbed coarse-graining article.
- [Gibbs States and the Modular Hamiltonian in Biquaternionic Form](gibbs-states-and-the-modular-hamiltonian-in-biquaternionic-form.html), the finite-dimensional state.
- [Thermality: KMS States and the Modular Flow in Biquaternionic Form](thermality-kms-states-and-the-modular-flow-in-biquaternionic-form.html), the finite-dimensional KMS condition.
