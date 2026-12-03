# __The QCD Thermodynamics: The Quark–Gluon Plasma, the Confinement Transition, and the Equation of State__

----> <a href="../articles_physics_simplified/the-qcd-thermodynamics-the-quark-gluon-plasma-the-confinement-transition-and-the-equation-of-state_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The fluid of the previous article becomes a substance when a closure is supplied, and the closure the
strong sector supplies is a temperature. This article writes the thermodynamic identity that closes the system, states
what the plasma is, states what the transition is, and names the one quantity the category's own machinery does not
produce: the pressure.

**Why this section is not a formality.** Because the strong sector's thermodynamics is where the category's two
descriptions meet. At high temperature the quarks and gluons are the right variables and the plasma is a gas of them;
at low temperature the pions are the right variables and the vacuum is a condensate. The transition between the two is
a change of variables, and the equation of state is what shows the change.

## From the Fluid to the Substance

**The closure.** The fluid equations of the previous article are conservation laws with an undetermined pressure. The
thermodynamic closure supplies $p=p(\epsilon,n)$ and, with it, a temperature and an entropy current. The system then
closes: energy-momentum conservation, charge conservation, and an equation of state are three equations for three
unknowns.

**The two closures available.** The classical closure is a coherent mode's: a single fluid element with a definite
phase, for which the pressure is a function of the density alone. The quantised closure is a trace over the Fock space
built by the promotion: $p=T\partial\ln Z/\partial V$ with $Z=\mathrm{Tr}\,e^{-\beta H}$. The first is the fluid
article's; the second is this one's.

**What changes between them.** The classical closure has no notion of occupation and therefore no notion of
degeneracy pressure; the quantised one has both. The difference is visible in the number of degrees of freedom, which
is the quantity the equation of state measures.

## The Quark–Gluon Plasma

**What it is.** At temperatures well above the confinement scale the relevant variables are the quarks and gluons
themselves: a gas of coloured particles with the equation of state of a gas of $2(N_c^2-1)$ gluon polarisations and
$4N_cN_f$ fermionic states per momentum, weighted by the appropriate statistics.

**The degrees of freedom.** The gluon contributes $2\times8=16$; each quark flavour contributes
$4\times3=12$ counting particles and antiparticles and two spins, weighted by $\tfrac78$ for fermions. The Stefan–
Boltzmann limit is therefore
$g_*=16+\tfrac{21}{2}N_f$ in the normalisation where the pressure is $\pi^2g_*T^4/90$ — that is, forty-seven and
a half at $N_f=3$ — and the arithmetic is standard and is the one place the category's imported $N_c$ appears in a
thermodynamic number.

**The interaction corrections.** The leading correction is of order $\alpha_s$ and reduces the pressure; the
next-to-leading is of order $\alpha_s^{3/2}$ and is the plasmon effect; beyond that the perturbation series is not
convergent at accessible temperatures. This is why the numbers in this article are quoted from the lattice and not
computed from the Feynman rules.

**The one caveat that must be stated.** The plasma is a description of the *ultraviolet* degrees of freedom. Its
quasiparticles are not asymptotic states, and the statement that a quark propagates in the plasma is a statement about
a propagator and not about an observable.

## The Confinement Transition

**What happens.** As the temperature falls through a few hundred MeV the plasma ceases to be the right description: the
thermodynamic quantities change rapidly, the coloured degrees of freedom disappear from the spectrum, and the pions
become the relevant variables.

**The order parameter, and why there is not a clean one.** In the pure-gauge theory with $N_c=3$ the transition is
first order, and the Polyakov loop — the trace of the timelike Wilson line — is an exact order parameter, because the
centre $\mathbb Z_3$ of $\mathrm{SU}(3)$ is an exact symmetry of the pure-gauge action at finite temperature. With
quarks the centre symmetry is broken explicitly by the quark boundary conditions, the Polyakov loop ceases to be an
order parameter, and the transition becomes a crossover. The crossover temperature is about $156\ \mathrm{MeV}$ at
the physical quark masses in the lattice calculation, and the chiral limit's own crossover is nearer
$132\ \mathrm{MeV}$.

**The two coincident crossovers.** The chiral crossover — where the condensate melts — and the deconfinement crossover
sit at almost the same temperature. Whether they are one transition or two is a question the lattice answers by
showing that the two susceptibilities peak together; the category records the coincidence and does not explain it.

**The centre symmetry, stated once.** $\mathbb Z_3$ acts on the Polyakov loop by multiplication by a cube root of
unity; the confined phase has zero expectation and the deconfined phase nonzero. This is the only exact symmetry of
the finite-temperature pure-gauge theory, and it is the reason the transition can be called a transition at all.

## The Equation of State

**The quantities.** Pressure, energy density, entropy density and the trace anomaly
$\Delta=(\epsilon-3p)/T^4$. The last is the most informative: a conformal gas has $\Delta=0$, so $\Delta$ measures
exactly how far the plasma is from a gas of free massless particles.

**The shape.** $\Delta$ rises from zero at low temperature, peaks near the crossover at a value of order unity, and
falls slowly towards the Stefan–Boltzmann limit at high temperature. The peak is the interaction's fingerprint, and it
is the quantity lattice calculations determine most precisely.

**The two limits.** At low temperature the degrees of freedom are the three pion species, and the pressure is that of a
pion gas with exponentially suppressed massive corrections. At high temperature the degrees of freedom are the
partons, and the pressure approaches the Stefan–Boltzmann value from below. The category states both limits exactly and
the middle only numerically.

**The one gap this article names.** The category's block chart supplies the density and the flow of each carrier, and
it does not supply the pressure: pressure is not a component of a stress tensor read off a chart, it is a response of
the partition function to a change of volume. The thermodynamic identity closes the fluid, and the partition function
that would supply the closure from within the category does not exist. This is the honest boundary of the section, and
the numbers quoted above are the lattice's.

## What This Article Does Not Do

It does not compute the QCD phase diagram at nonzero chemical potential, where the sign problem blocks lattice
simulation. It does not treat the colour-superconducting phase at high density, which is a different effective theory.
And it does not derive the crossover temperature: it quotes it.

## Summary

The thermodynamic closure turns the three-chart fluid into a substance with an equation of state. Above the crossover
the substance is a plasma of coloured quasiparticles with a Stefan–Boltzmann limit and interaction corrections; at the
crossover the coloured degrees of freedom disappear, the chiral and deconfinement crossovers coincide, and the centre
symmetry of the pure-gauge theory stops being exact once quarks are present. The trace anomaly is the informative
quantity, the numbers are the lattice's, and the pressure is the one thing the category's own machinery does not
produce.

## Further Reading

- [The QCD Fluid: The Gluon, Quark and Condensate Charts, and the Multi-Fluid Rule](the-qcd-fluid-the-gluon-quark-and-condensate-charts-and-the-multi-fluid-rule.html) — the system this article closes.
- [The Electrodynamic Thermodynamics: The Photon Gas, the Pair Plasma, and the Fock Space Trace](the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.html) — the same construction where the trace can be done in closed form.
- [The Strong Sector Thermodynamics: The Block Chart, the Trace Anomaly and the Free Energy That Waits](the-strong-sector-thermodynamics-the-block-chart-the-trace-anomaly-and-the-free-energy-that-waits.html) — the centre symmetry, the order parameter and the missing pressure.
- [The Chiral Condensate and Dynamical Symmetry Breaking in Biquaternionic Form](the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.html) — the order parameter of the chiral crossover.
- [The Discrete Lattice and the Thermal Circle](the-discrete-lattice-and-the-thermal-circle.html) — the finite-temperature formulation the numbers come from.
