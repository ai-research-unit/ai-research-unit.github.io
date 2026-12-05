# __The Free Gases: Three Statistics and One Temperature__

----> <a href="../articles_physics_simplified/the-free-gases-three-statistics-and-one-temperature_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The free layer's Fock space is a gas of free particles. What is the gas's partition function, what
are its statistics, and why is there one temperature?

**The answer.**

$$
\boxed{\;
\ln Z=\mp\sum_k\ln\left(1\mp e^{-\beta\omega_k}\right),\qquad
\beta=\frac{1}{k_BT},\qquad
\text{three statistics, one temperature}.\;}
$$

The gas has three statistics — Bose–Einstein, Fermi–Dirac and Maxwell–Boltzmann — and one temperature. The temperature
is the same for every carrier, because the free layer has one thermal state.

**Where the result sits.**
This is the fifteenth rung. [The Fluids rung](the-free-fluids-three-charts-and-no-source.html) reads the field as a
fluid; this rung reads the gas as a thermal state. The gas is the free layer's thermodynamic face; the general functionals are
[*The Partition Function in Biquaternionic Form*](the-partition-function-in-biquaternionic-form.html) and
[*The Free-Energy Functional at Finite Temperature*](the-free-energy-functional-at-finite-temperature.html).

**What the article does not do.** It does not add a collision term or a chemical potential for a conserved charge;
the free layer has no interaction. It writes the partition function, the statistics and the equation of state.

## The Partition Function

The partition function is the trace of the exponential of the Hamiltonian:

$$
Z=\mathrm{Tr}\,e^{-\beta H}.
$$

For a free gas the trace factorises over the modes:

$$
\ln Z=\mp\sum_k\ln\left(1\mp e^{-\beta\omega_k}\right),
$$

with the upper sign for bosons and the lower for fermions. The sum is over the modes of the free field.

The partition function is exact, because the free Hamiltonian is quadratic. The interactions would change it; the free
layer has none.

## The Three Statistics

**Bose–Einstein.** The occupation number is

$$
n_k=\frac{1}{e^{\beta\omega_k}-1}.
$$

The photon, the gluon, the $W$, the $Z$ and the scalar are bosons.

**Fermi–Dirac.** The occupation number is

$$
n_k=\frac{1}{e^{\beta(\omega_k-\mu)}+1}.
$$

The fermions are fermions. The chemical potential $\mu$ is the fermion number's.

**Maxwell–Boltzmann.** The classical limit is

$$
n_k=e^{-\beta\omega_k},
$$

valid when the occupation is small. The free gas reduces to the classical gas at high temperature.

The three statistics are the three brackets of the Promotion rung. The gas rung is the brackets' thermodynamic face.

## The One Temperature

The temperature is one for every carrier, because the free Hamiltonian is the sum of the carriers' Hamiltonians:

$$
H=\sum_{\text{carriers}}H_{\text{carrier}} .
$$

The thermal state is the exponential of the total Hamiltonian, and the exponential factorises over the carriers. The
temperature is the parameter of the exponential, and there is one exponential.

The one temperature is not an assumption. It is the statement that the free layer is in a thermal state, and a thermal
state has one temperature. The carriers are in equilibrium with each other because there is no interaction to drive
them out of equilibrium.

## The KMS Condition

The thermal state satisfies the Kubo–Martin–Schwinger condition:

$$
\langle A(t)B\rangle=\langle B A(t+i\frac{h}{2\pi}\beta)\rangle .
$$

The condition is the definition of a thermal state. The free field satisfies it, because the free Hamiltonian is
quadratic and the trace factorises.

The KMS condition is the gas rung's version of the free equation. It is exact for the free layer, and it is the
statement that the free gas is a thermal state.

## The Equation of State

The equation of state relates the pressure, the energy and the temperature.

**Massless carriers.** For a gas of massless bosons,

$$
P=\frac{\pi^2}{90}gT^4,
\qquad
\varepsilon_{\mathrm{den}}=\frac{\pi^2}{30}gT^4,
\qquad
P=\frac13\varepsilon_{\mathrm{den}} .
$$

**Massive carriers.** For a massive gas, the pressure and the energy are

$$
P=gT\int\frac{\mathrm d^3k}{(2\pi)^3}\ln\left(1-e^{-\beta\omega_k}\right),
\qquad
\varepsilon_{\mathrm{den}}=g\int\frac{\mathrm d^3k}{(2\pi)^3}\frac{\omega_k}{e^{\beta\omega_k}-1}.
$$

The equation of state is the gas's thermodynamic content. The free layer's equation of state is exact, because the
partition function is exact.

## The Entropy

The entropy is the derivative of the free energy:

$$
S=-\frac{\partial F}{\partial T},
\qquad
F=-T\ln Z .
$$

For a massless gas,

$$
S=\frac{2\pi^2}{45}gT^3 .
$$

The entropy is the gas's thermodynamic potential. The free layer's entropy is exact, and it is the entropy of a gas of
free particles.

## The Case Tree

The gas rung is one branch of the case tree, and its position is fixed by the statistics.

**The parent.** The display's gas has the interactions and the chemical potentials; the free gas has neither.

**The children.** The three statistics are the three carriers' gases: the bosons' Bose–Einstein gas, the fermions'
Fermi–Dirac gas and the classical limit.

**The siblings.** The interacting gases have the collision term and the transport equation; the free gas has neither.
The difference is the vertex.

## Five Checks

**The partition check.** The partition function factorises over the modes. The check is the trace.

**The statistics check.** The three occupation numbers are the three statistics. The check is the bracket.

**The temperature check.** One temperature for every carrier. The check is the Hamiltonian's sum.

**The KMS check.** The thermal state satisfies the KMS condition. The check is the trace.

**The equation-of-state check.** The pressure and the energy satisfy $P=\varepsilon_{\mathrm{den}}/3$ for massless carriers. The check is
the integral.

## The Gas Ledger

| column | the free gas |
|---|---|
| partition function | factorised |
| statistics | three |
| temperature | one |
| equation of state | exact |
| entropy | exact |
| collision term | zero |

## Summary

The free layer's gas has three statistics and one temperature. The partition function factorises over the modes, the
KMS condition defines the thermal state, and the equation of state and the entropy are exact. The one temperature is
the statement that the free layer is in a thermal state, and the three statistics are the three brackets.

## Summary of Notation

| symbol | meaning |
|---|---|
| $Z$ | the partition function |
| $\beta$ | the inverse temperature |
| $n_k$ | the occupation number |
| $P$ | the pressure |
| $\varepsilon_{\mathrm{den}}$ | the energy density |
| $S$ | the entropy |

## Further Reading

- Lev D. Landau and Evgeny M. Lifshitz, *Statistical Physics, Part 1* (Pergamon, 3rd ed. 1980), for the free gas and the equation of state.
- Joseph I. Kapusta and Charles Gale, *Finite-Temperature Field Theory* (Cambridge University Press, 2nd ed. 2006), for the partition function and the KMS condition.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the free gas and the thermal field theory.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer gas branch.
