# __Information Thermodynamics: Erasure, Work and the Demon in Biquaternionic Form__

----> <a href="../articles_physics_simplified/information-thermodynamics-erasure-work-and-the-demon-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Information thermodynamics is the finite-dimensional accounting between entropy, work and measurement. Its two laws are Landauer's principle — erasing one bit costs at least $\beta^{-1}\ln2$ of work — and the Szilard/demon ledger, in which the work extracted by a feedback protocol is bounded by the information the record holds about the system. This article states the finite-dimensional quantum-information version on $\mathbb{B}_{\Psi}$; the absorbed Landauer and Maxwell articles state the material bridge in the biquaternion framework, and the Generic Model's thermodynamic section owns the field-level closure.

**Statement.** Let $\tilde H_{\Psi}$ be a finite-dimensional Hamiltonian and $\tilde\rho_\beta$ its Gibbs state. For a state $\tilde\rho$ with free energy $F(\tilde\rho)=2\,\mathrm{Sc}(\tilde\rho\tilde H_{\Psi})-\beta^{-1}S(\tilde\rho)$, the work extracted in a process ending in the Gibbs state is bounded by $W\le F(\tilde\rho)-F(\tilde\rho_\beta)$. Erasing a qubit in the maximally mixed state to a pure state costs $W_{\mathrm{erase}}\ge \beta^{-1}S(\tfrac12 e_t)=\beta^{-1}\ln2$. For a measurement record $X$ correlated with the system $S$, the work extractable by feedback is bounded by $W\le \beta^{-1}I(X:S)+\Delta F$.

**Status.** Standard finite-dimensional quantum thermodynamics (Landauer, Szilard, Sagawa–Ueda information–work relation), transcribed. The biquaternion reading is the transcription of the trace and of the Gibbs state; the absorbed Landauer and Maxwell articles provide the material-bridge reading.

## Erasure and Landauer's Principle

**The finite-dimensional erasure map.** Erasure resets a qubit to a fixed pure state, a CPTP map $\tilde\rho\mapsto\tfrac12(e_t\pm i\vec u)$. The map is not unitary on the system alone: the entropy $S(\tilde\rho)$ must go somewhere. Coupling to a bath at inverse temperature $\beta$ and demanding the total process be unitary and the bath return to Gibbs makes the work cost at least the free-energy difference, $W\ge \beta^{-1}S(\tilde\rho)-\beta^{-1}S(\text{final})$.

**The one-bit value.** For the maximally mixed qubit $\tilde\rho=\tfrac12 e_t$, $S=\ln2$ in nats, and $W_{\mathrm{erase}}\ge \beta^{-1}\ln2$ (in units $k_B=1$). This is Landauer's bound; it is saturated by an optimal coupling to the bath. The numerical check is the qubit case; the general-d version is the standard Landauer bound.

**What the statement does not say.** It does not say that erasure is impossible without a bath; it says the entropy must be transferred and the work cost is accounted by the total entropy increase. The "information is physical" reading is a statement about the ledger, not a new force.

## Work Extraction and the Szilard Engine

**Work from a single bit.** A Szilard engine holds one particle in a box with one bit of information about its side. An isothermal expansion, conditioned on the bit, extracts $\beta^{-1}\ln2$ per cycle. In the finite-dimensional model the bit is a qubit register $X$ correlated with the system $S$; the feedback protocol is a conditional operation on $S$ controlled by $X$.

**The ledger.** The information–work relation of Sagawa–Ueda reads

$$
W_{\mathrm{ext}}\le \beta^{-1}I(X:S) - \Delta F,
$$

with $I(X:S)$ the mutual information of the record and the system. If the record is erased and not reset, its own entropy cost balances the extracted work; if the record is retained, the memory's entropy is the price. The demon is an accountant, not an exception to the second law.

**The demon in the framework.** The absorbed *Maxwell's Demon and the Informational Sector* states the material reading: the demon's action is a measurement and a feedback operation, both channels in the sense of the channel article; the ledger is the mutual information between the record and the system. The absorbed *Landauer's Principle and the Material Informational Exchange* states the erasure side in biquaternionic form.

## Finite-Dimensional Checks

- Two-level system: $\tilde\rho_\beta$ populations $(1+e^{-\beta\omega})^{-1}$ and $e^{-\beta\omega}(1+e^{-\beta\omega})^{-1}$; the erasure cost from $\tilde\rho_\beta$ to the ground state is $\beta^{-1}S(\tilde\rho_\beta)$.
- Maximally mixed qubit: $W_{\mathrm{erase}}=\beta^{-1}\ln2$.
- Szilard with a maximally correlated bit: $I(X:S)=\ln2$ and the extractable work is $\beta^{-1}\ln2$, saturated by the ideal protocol.

## Status Ledger

| Statement | Status |
|---|---|
| Landauer erasure bound $\beta^{-1}\ln2$ | standard |
| Work extraction bounded by free-energy difference | standard |
| Szilard engine and information–work relation | standard (Sagawa–Ueda) |
| Absorbed Landauer and Maxwell articles | material-bridge readings, cited |
| Framework claim | transcription and check |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde H_{\Psi}$ | finite-dimensional Hamiltonian |
| $\tilde\rho_\beta$ | Gibbs state |
| $F(\tilde\rho)$ | free energy, $U-\beta^{-1}S$ |
| $W$ | work |
| $I(X:S)$ | mutual information of record and system |

## Further Reading

- [Biquaternion Information Thermodynamics: Erasure, Work and the Demon](../articles_maths/biquaternion-information-thermodynamics-erasure-work-and-the-demon.html), the proof primary.
- [Landauer's Principle and the Material Informational Exchange in Biquaternionic Form](landauers-principle-and-the-material-informational-exchange-in-biquaternionic-form.html), the absorbed bridge article.
- [Maxwell's Demon and the Informational Sector in Biquaternionic Form](maxwells-demon-and-the-informational-sector-in-biquaternionic-form.html), the absorbed bridge article.
- [Gibbs States and the Modular Hamiltonian in Biquaternionic Form](gibbs-states-and-the-modular-hamiltonian-in-biquaternionic-form.html), the finite-dimensional thermal state.
