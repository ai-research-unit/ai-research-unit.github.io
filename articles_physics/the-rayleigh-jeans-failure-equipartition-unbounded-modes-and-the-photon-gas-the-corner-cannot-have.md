# __The Rayleigh–Jeans Failure: Equipartition, Unbounded Modes and the Photon Gas the Corner Cannot Have__

----> <a href="../articles_physics_simplified/the-rayleigh-jeans-failure-equipartition-unbounded-modes-and-the-photon-gas-the-corner-cannot-have_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the *From the Fluid Equations to the Thermodynamic Equations* slot of the classical
corner, and its question is what the corner's radiation field does when it is put in contact with a heat bath.
Every other slot of the corner states a small correction. This one states a divergence, and the divergence is not
a correction to a classical answer but the absence of any classical answer.

**The claim.** Equipartition assigns $kT$ to every mode of the Maxwell field, and the mode density
$8\pi\nu^{2}/c^{3}$ is unbounded, so the energy density $u=8\pi\nu^{2}kT/c^{3}$ integrates to infinity at every
positive temperature. The corner's radiation thermodynamics fails by a mechanism and not by a correction, and the
mechanism locates the action quantum in the count of accessible states of a mode rather than in the field's dynamics.

**The answer.**

$$
\boxed{\;
u(\nu)\,\mathrm d\nu=\frac{8\pi\nu^{2}}{c^{3}}\,kT\,\mathrm d\nu,
\qquad
u=\int_{0}^{\infty}\frac{8\pi\nu^{2}kT}{c^{3}}\,\mathrm d\nu=\infty
\;}
$$

**What this article is not.** It is not the derivation of the Planck spectrum, which belongs to the quantised
thermodynamics; it is not the Stefan–Boltzmann law, which is the same mode count with the correct occupation; and
it is not a statement that the classical field has no thermodynamics. It is the statement that the corner's
thermodynamics has no equilibrium, and the diagnosis of where the missing constant sits.

**Standing.** The corner is $\varepsilon_{\mathrm{cls}}\to0$ at fixed $e$ and fixed masses, so the Maxwell field is the classical field
of the density and the modes are its normal modes. The mode density $8\pi\nu^{2}/c^{3}$ counts two polarisations
per wave vector; $k$ is Boltzmann's constant and $T$ the temperature. The classical result is the Rayleigh–Jeans
law, and the comparison is with $u=aT^{4}$ with $a=163.3$.

## From the Element to the Fluid Equations

The radiation field's modes are the normal modes of the Maxwell equation in a box. In a volume $V$ the number of
modes with wave number below $\nu$ is $2\cdot4\pi\nu^{3}V/(3c^{3})$, the two counting the polarisations and the
$4\pi/3$ the sphere. Differentiating gives the density of modes

$$
\frac{1}{V}\frac{\mathrm dN}{\mathrm d\nu}=\frac{8\pi\nu^{2}}{c^{3}} ,
$$

and it is a purely classical object: it depends on $c$ and on the geometry and on nothing else.

**The fluid limit.** The radiation field's stress tensor is $\Theta_{\mu\nu}$, and for an isotropic distribution of
modes the fluid is perfect with $p=u/3$. The equation of state is the classical one, and it is exact for the
Maxwell field. The corner's radiation fluid therefore has a sound speed $c/\sqrt3$, and its stress is traceless.
None of that is in question. What is in question is the energy density $u$.

**The element's energy.** Each normal mode is a harmonic oscillator of frequency $\nu$. A classical harmonic
oscillator in contact with a bath at temperature $T$ has mean energy $kT$ by equipartition, independent of its
frequency and of its amplitude. That is the whole of the classical statistics, and it is exact for the classical
oscillator. Multiplying the mode density by $kT$ gives the Rayleigh–Jeans law.

**Why the product is the corner's own.** Both factors are theorems of the corner. The mode density is a theorem of
the Maxwell equation; equipartition is a theorem of classical statistical mechanics. The corner has no third
ingredient to alter either, so the product is not an approximation that a better calculation would improve. It is
the corner's answer.

## From the Fluid Equations to the Thermodynamic Equations

The energy density is the integral of the product, and the integral diverges at the upper end.

**The divergence.** $\int_{0}^{\infty}\nu^{2}\,\mathrm d\nu$ diverges as $\nu^{3}$, so the energy density is
infinite at every $T>0$. The divergence is not logarithmic and not soft: it is cubic, and it is the worst kind of
ultraviolet divergence a local field theory can produce in a thermodynamic quantity. Every extensive quantity
follows: the heat capacity is infinite, the pressure is infinite, and the free energy is minus infinity.

**A cutoff, for scale.** Cutting the integral at the inverse of a lattice spacing, $\nu_{\max}=c/a$ with
$a=2.468\times10^{24}$, gives $\nu_{\max}=4.053\times10^{-25}$ and

$$
u=\frac{8\pi kT}{3}\nu_{\max}^{3}
=8.378\times8.447\times10^{-31}\times6.658\times10^{-74}
=4.746\times10^{-103}
$$

at $T=8.447\times10^{-31}$. The measured value is $aT^{4}=8.27\times10^{-119}$, so the classical answer is too
large by $5.7\times10^{15}$. The number is a cutoff artefact — change the cutoff and it moves by its cube — which is
the diagnostic that the classical theory has no prediction here at all.

**No spectrum.** The Rayleigh–Jeans law rises as $\nu^{2}$ without a maximum, so the corner has no displacement
law, no peak frequency and no Stefan–Boltzmann coefficient. The three statements of the photon gas's
thermodynamics are all absent, and they are absent for one reason: the occupation of a mode is not $kT/\nu$ but
$kT$ at every frequency.

**The equation of state survives.** $p=u/3$ is a statement about the stress tensor and is independent of the
occupation. The corner therefore has a radiation fluid with the right equation of state and an infinite energy
density: a fluid that cannot be normalised. That combination — right stress, wrong normalisation — is the
corner's signature in this slot.

## The Informational Sector

The failure is usually booked to the ultraviolet, and the booking is correct but incomplete. The ultraviolet
divergence is where the infinity appears; the mechanism is that a classical mode has no minimal excitation.

**The mode's action.** A mode of frequency $\nu$ and energy $E$ has action $E/\nu$, and a classical oscillator can
carry any action down to zero. The number of states of the mode with energy below $kT$ is therefore infinite in
the classical counting, and equipartition distributes $kT$ over that continuum. In the quantised counting the
mode's action is an integer multiple of the action quantum, so the mode has a ground state of energy $\frac12\nu$ and its
excited states are spaced by $\nu$. A mode with $\nu\gg kT$ has no accessible excited state at all, so it is
frozen out and contributes nothing.

**Where the action quantum sits.** It sits in the size of the cell in the mode's action, which is the count of accessible states
per mode. The density of modes is untouched: $8\pi\nu^{2}/c^{3}$ is the same number in the classical and the
quantised theory. The corpus's phrasing — that the mechanism locates the action quantum in the mode count rather than in the
dynamics — is exact in this sense: the count of *accessible* modes is finite at temperature $T$, and the number of
accessible modes with $\nu\lesssim kT$ is of order $(kT)^{3}$ per unit volume. The dynamics of the Maxwell
field is the same in both theories; the counting of its states is not.

**The number of accessible modes.** Setting $\nu=kT$ gives $\nu=8.447\times10^{-31}$ at $T=8.447\times10^{-31}$. Modes
below that frequency are classical; modes above it are frozen. The crossover is the whole content of the Planck
spectrum's peak, and it moves linearly with $T$. A corner that has sent $\varepsilon_{\mathrm{cls}}\to0$ has sent the crossover to
infinity, which is the same statement as the divergence.

## Neighbouring Objects, Deformations and Branches Not Taken

The nearest neighbour is the electrodynamic thermodynamics article, which computes $u=aT^{4}$ from the same mode
count with the correct occupation. The second neighbour is the free regulator's Casimir difference, which is the
same zero-point sum with a boundary condition and is finite because it is a difference. The branch not taken is to
cut the mode sum at a lattice spacing and call the result a prediction: that is a regularisation without a
matching, and the cutoff dependence of the answer is the proof that it is not one.

**The deformation.** Restoring the action quantum replaces $kT$ by $\nu/(e^{\nu/kT}-1)$, whose small-$\nu/kT$ limit is
$kT$ and whose large-$\nu/kT$ limit is $\nu e^{-\nu/kT}$. The Rayleigh–Jeans law is the first limit, and the
corner is the statement that the first limit is taken everywhere. The second limit is the Wien tail, and it is the
part the corner cannot reach at any frequency.

**What the failure is not.** It is not a failure of the Maxwell field, which is a perfectly good classical field.
It is a failure of the pair (classical field, classical statistics). Either member can be kept; the corner keeps
both, and the divergence is the price.

## The Regulator and the Subtraction

**There is no subtraction in the corner.** In the quantised theory the vacuum energy's divergence is removed by
normal ordering, and the thermal part that remains is finite. The corner has no such operation: the divergence is not
an artefact of a calculational scheme but a statement about the theory, and a subtraction that removed it would be a
subtraction of physics rather than of a regulator's residue.

**The cutoff as an admission.** Cutting the mode sum at a lattice spacing $a$ gives $u\sim kT/a^{3}$, a finite
number that depends on the spacing. A thermodynamic quantity that depends on the microstructure of the material is
not a thermodynamic quantity, and the dependence is the signal that the cutoff is standing in for a mechanism the
corner does not contain.

**Which divergence the subtraction would have to remove.** Zero-point subtraction removes the $T=0$ divergence and
leaves the thermal one untouched, because the thermal occupation grows with $\nu$ at fixed $T$ in the classical
count. The subtraction that is needed is therefore not the one the quantised theory performs; it is a subtraction of
the mode count itself.

**What the corner can still do.** With a cutoff held fixed, the corner's equation of state $p=u/3$ and its
$u\propto T^{4}$ scaling survive, because both are properties of the stress tensor and not of the mode count's
ultraviolet end. The corner's thermodynamics is therefore correct in its ratios and undefined in its overall scale,
which is the sharpest statement of what equipartition alone can deliver.

## The Chain

**The chain's links.** The corner's chain runs from the field element to the stress tensor, from the stress tensor to
the fluid equations, from the fluid equations to the thermodynamic identities. Each link is a theorem of the classical
field, and each is exact at $\varepsilon_{\mathrm{cls}}\to0$.

**Where the chain breaks.** It breaks at the mode sum, which is not a link of the field theory but a statistical
assumption laid on top of it. Equipartition is the assumption, and it is the only place in the chain where an action quantum would
have entered.

**The chain's lesson.** A failure inside a chain of exact links locates the missing physics precisely: everything
before the mode sum is right, everything after it inherits the error, and the error's shape is the assumption's
shape. That is why the Rayleigh–Jeans failure is more informative than a wrong coefficient would have been.

**The chain in the other direction.** Running the chain backwards, a measured Planck spectrum fixes the mode count and
therefore the action quantum, with no reference to the field equations at all. The constant is measured by the failure, which is the
sense in which the corner's thermodynamics locates the action quantum rather than merely missing it.

## The Applications

**The microwave background.** The measured spectrum is Planckian to a few parts in $10^{4}$ over three decades of
frequency, so the corner's prediction fails by a mechanism with a measured shape. The shape is exponential in
$\nu/kT$ and not a power, and a power is what any cutoff-based repair would produce.

**The specific heat of a solid.** The same equipartition argument gives $3k$ per atom for the lattice, and the
measured specific heat falls to zero at low temperature. The Debye cutoff repairs the number without changing the
mechanism, which is exactly the difference between a cutoff and a quantum: one truncates the count, the other
changes it.

**The thermal wavelength.** The length at which the mode count must be replaced is
$\lambda_T=c/(2\pi kT)^{1/2}$-scale, the thermal de Broglie wavelength of the photon gas; comparing it with the
interparticle spacing gives the degeneracy parameter, and the corner's classical count is the limit in which that
parameter is small.

**The corner's one correct thermodynamic prediction.** The radiation pressure of a classical field,
$p=u/3$, is exact and survives the repair, because it follows from the stress tensor's trace and not from the mode
count. The prediction is the corner's, and it is the one the quantised theory inherits unchanged.

**The failure's order in the coupling.** The Rayleigh–Jeans law is independent of $e$: it counts modes and assigns
$kT$ to each, and neither step uses the coupling. The corner's thermodynamic failure is therefore not a weak-coupling
failure, and no improvement in the treatment of the electromagnetic interaction moves it.

**The failure's location in temperature.** The classical law is the high-temperature limit $\nu\ll kT$ of the
Planck law, so the corner's thermodynamics is correct in the regime where the photon's action per mode is small
compared with $kT$, and wrong everywhere else. The regime's boundary is the one number the corner cannot supply.

## Checks

1. The mode density. $8\pi\nu^{2}/c^{3}$, two polarisations per wave vector.
2. The equipartition energy. $kT$ per mode, frequency-independent.
3. The Rayleigh–Jeans law. $u(\nu)=8\pi\nu^{2}kT/c^{3}$.
4. The integral. $\int_{0}^{\infty}\nu^{2}\,\mathrm d\nu$ diverges as $\nu^{3}$.
5. The energy density. Infinite at every $T>0$.
6. The heat capacity. Infinite; the free energy is minus infinity.
7. The cut-off value. $\nu_{\max}=4.053\times10^{-25}$ gives $u=4.746\times10^{-103}$ at $T=8.447\times10^{-31}$.
8. The measured value. $aT^{4}=163.3\times5.087\times10^{-121}=8.27\times10^{-119}$.
9. The ratio. $3.5\times10^{10}/6.1\times10^{-6}=5.7\times10^{15}$.
10. The equation of state. $p=u/3$, traceless, correct and independent of the occupation.
11. The peak. None; no displacement law.
12. The Stefan–Boltzmann coefficient. Absent; no $a$ from the corner.
13. The crossover frequency. The crossover of the corner sits at $T=8.447\times10^{-31}$ and equals $kT$ there.
14. The accessible-mode count. Of order $(kT)^{3}$ per unit volume.
15. The mode density's invariance. $8\pi\nu^{2}/c^{3}$ in both the classical and the quantised theory.

## Summary

The corner's radiation thermodynamics fails by mechanism. Equipartition gives every mode $kT$, the mode density is
unbounded, and the energy density is infinite. The mode density itself is classical and correct; what the corner
lacks is a minimal excitation, so every mode is excitable by an arbitrarily small amount and the count of
accessible states is infinite.

| statement | classical corner | quantised theory |
|---|---|---|
| mode density | $8\pi\nu^{2}/c^{3}$ | $8\pi\nu^{2}/c^{3}$ |
| mean energy per mode | $kT$ | $\nu/(e^{\nu/kT}-1)$ |
| energy density | $\infty$ | $aT^{4}$ |
| peak | none | $\nu_{\max}=2.82kT$ |
| equation of state | $p=u/3$ | $p=u/3$ |

The equation of state survives because it is a statement about the stress tensor; the normalisation does not,
because it is a statement about the occupation. The failure locates the action quantum in the counting of states, which is where
the next corner's one-loop coefficient will also put it, in a different guise.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\nu$ | the mode frequency |
| $u(\nu)$ | the energy density per unit frequency |
| $u$ | the total energy density |
| $T$ | the temperature |
| $k$ | Boltzmann's constant |
| $a$ | the Stefan–Boltzmann constant, $163.3$ |
| $\nu_{\max}$ | a cutoff or the Planck peak |
| $p$ | the radiation pressure |

## Further Reading

- [The Electrodynamic Thermodynamics](the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.html). The same mode count with the correct occupation, and $aT^{4}$.
- [The Photon Gas and the Pair Plasma](the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.html). Two statistics at one temperature.
- [The Free Regulator, the Vacuum Energy and the Casimir Difference](the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html). The zero-point sum that is finite only as a difference.
- [The Mode Expansion](the-mode-expansion-peter-weyl-the-fourier-transform-and-the-character-expansion.html). The normal modes the count is built on.
- [The Electrodynamic Fluid](the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.html). The fluid whose $p=u/3$ survives.
- [The Photon Gas at Dimension Eight](the-photon-gas-at-dimension-eight-alpha-squared-t-over-m-e-to-the-fourth-and-the-casimir-coefficient.html). The corner that keeps the Planck count and corrects it.
