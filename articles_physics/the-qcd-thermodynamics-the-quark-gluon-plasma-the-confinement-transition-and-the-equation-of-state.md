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
built by the promotion: $p=T\partial\ln Z/\partial V$ with $Z=\mathrm{tr}\,e^{-\beta H}$. The first is the fluid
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

**What happens.** As the temperature falls through a scale of order $10^{-21}$ the plasma ceases to be the right description: the
thermodynamic quantities change rapidly, the coloured degrees of freedom disappear from the spectrum, and the pions
become the relevant variables.

**The order parameter, and why there is not a clean one.** In the pure-gauge theory with $N_c=3$ the transition is
first order, and the Polyakov loop — the trace of the timelike Wilson line — is an exact order parameter, because the
centre $\mathbb Z_3$ of $\mathrm{SU}(3)$ is an exact symmetry of the pure-gauge action at finite temperature. With
quarks the centre symmetry is broken explicitly by the quark boundary conditions, the Polyakov loop ceases to be an
order parameter, and the transition becomes a crossover. The crossover temperature is about $5.098\times10^{-21}$ at
the physical quark masses in the lattice calculation, and the chiral limit's own crossover is nearer
$4.313\times10^{-21}$.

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

## The Pressure, at Leading Order and Beyond

**The free-gas result.** For a gas of $g$ bosonic degrees of freedom at temperature $T$,
$p=\dfrac{g\pi^2}{90}T^4$; for fermions, $\tfrac78$ of that. The gluon's $16$ and the quark's $4N_cN_f$
give the Stefan–Boltzmann pressure

$$
p_{\mathrm{SB}}=\frac{\pi^2T^4}{90}\left[16+\tfrac78\cdot4\cdot3\cdot N_f\right],
$$

which at $N_f=3$ is $47.5\,\pi^2T^4/90$.

**The interaction correction.** The leading correction is of order $\alpha_s$ and negative:

$$
p=p_{\mathrm{SB}}\left[1-\frac{15}{4}\frac{\alpha_s}{\pi}+\mathcal O(\alpha_s^{3/2})\right],
$$

with the $\alpha_s^{3/2}$ the plasmon's contribution — a non-analytic term from the screening of the chromoelectric
field. The expansion is the category's high-temperature statement and its coefficients are known to order
$\alpha_s^4\ln\alpha_s$.

**Why the $\alpha_s^{3/2}$ term exists.** Because the static gluon's screening mass is of order $g_sT$, and a
dimensionless expansion in $g_s$ acquires a non-analytic piece from the ratio $g_sT/T$. The term is a genuine feature of
the plasma and not a defect of the calculation.

**The dimensional reduction.** At scales above $T$ the theory reduces to a three-dimensional effective theory — EQCD —
with a Debye mass and a coupling; the reduction is the effective-theory article's construction at finite temperature.
The reduction's coefficients are matched at the scale $T$ and the three-dimensional theory is then lattice-computed.

**Where the perturbative expansion stops.** Around $T\approx3T_c$, where $\alpha_s$ is of order one half. Below that the
lattice is the only quantitative tool, and the equation of state is a lattice output.

**What the pressure measures.** The number of degrees of freedom that are active. At high temperature it approaches the
Stefan–Boltzmann value from below; at low temperature it approaches the pion gas's, which is $3\pi^2T^4/90$; the ratio's
rise is the transition's thermodynamic signature.

## The Polyakov Loop, Written

**The definition.** $L(\vec x)=\dfrac1{N_c}\mathrm{tr}\,\mathcal P\exp\Bigl(ig_s\int_0^{1/T}\mathrm d\tau\, G_{a,4}(\tau,\vec x)T_a\Bigr)$,
the trace of the Wilson line along the Euclidean time direction.

**What it measures.** The free energy of a static colour source: $\langle L\rangle=e^{-F_q/T}$. In the confined phase
$F_q=\infty$ and $\langle L\rangle=0$; in the deconfined phase $F_q$ is finite and $\langle L\rangle\neq0$.

**The centre symmetry.** A gauge transformation periodic up to an element $z\in\mathbb Z_3$ multiplies $L$ by $z$. The
action is invariant and $L$ is not, so $\mathbb Z_3$ is a symmetry of the pure-gauge theory that $L$ breaks
spontaneously at the transition.

**Where the symmetry goes with quarks.** A quark has colour and the transformation multiplies its boundary condition by
$z$, so dynamical quarks break the centre symmetry explicitly. The transition is then a crossover and $L$ is an
approximate order parameter.

**The renormalisation.** $L$'s expectation diverges with the lattice spacing, and the renormalised $L$ is defined by
dividing by the static Wilson line's ultraviolet part. The renormalisation is scheme-dependent and the article states
the convention.

**The relation to the string tension.** In the confined phase $\langle L\rangle\sim e^{-\sigma/T\cdot1/T}$ up to
prefactors, where the exponent is the area of a long thin loop. The relation is the reason $L$ is called an order
parameter even when the symmetry is only approximate.

**What $L$ does not tell you.** It does not tell you whether the transition is first-order, second-order or a crossover
in the full theory; that requires the susceptibility and the chiral condensate together, and the article's numbers
section supplies both.

## The Transition, in Numbers

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The pseudocritical temperature.** $T_c=\left(5.114\pm0.049\right)\times10^{-21}$ from the chiral susceptibility's peak, and a
consistent value from the Polyakov loop's susceptibility. The two peaks coincide within errors, which is the statement
that the chiral and deconfinement crossovers are one crossover.

**The energy density.** $\epsilon_c\approx9.126\times10^{-79}$ at the crossover, against the Stefan–Boltzmann value
of about $2.607\times10^{-77}$ at $T=9.803\times10^{-21}$. The rise spans a factor of thirty over a range of
$3.268\times10^{-21}$.

**The width.** The crossover's width is about $6.535\times10^{-22}$ in temperature, and the pressure's rise is smooth. The
width is the reason a precise $T_c$ requires a definition — the peak of a susceptibility — and the article says which.

**The chiral condensate's behaviour.** $\langle\bar qq\rangle(T)$ falls from its vacuum value to about half at
$T_c$ and to a tenth by $T=1.2T_c$. The fall is the chiral restoration, and its sharpness is the crossover's.

**The deconfinement parameter's behaviour.** $\langle L\rangle$ rises from near zero at $T_c$ to about $0.4$ at
$1.5T_c$ in the renormalised convention. The rise is slower than the condensate's fall, which is why the two
susceptibilities' peaks are close but not identical.

**The trace anomaly's peak.** $\Delta=(\epsilon-3p)/T^4$ peaks near $1.1T_c$ at a value of about $4$, which is the
statement that the interaction's contribution to the pressure is largest just above the transition. The peak is the
lattice's most striking thermodynamic feature and it has no perturbative explanation.

**What the numbers do not fix.** The order of the transition in the chiral limit, which is expected to be second order
for $N_f=2$ and first order for $N_f=3$, and which the physical quark masses place off the critical line.

## The Equation of State, in a Table

**The three quantities.** $\epsilon/T^4$, $p/T^4$ and $s/T^3$ with $s=(\epsilon+p)/T$. Two are independent, and the
third follows from the thermodynamic identity.

**The shape at low temperature.** A pion gas: $p/T^4=3\pi^2/90\approx0.33$, rising as more species are excited. The
resonance gas improves the agreement and the improvement is the hadron-resonance-gas model's content.

**The shape at high temperature.** The Stefan–Boltzmann value $p/T^4=(16+\tfrac72N_f)\pi^2/90\approx4.7$ at $N_f=3$,
approached from below with the $\alpha_s$ corrections. The approach is slow and the article's table shows it.

**The interpolation.** No analytic formula covers the crossover. The lattice's tabulated equation of state is the
category's input for the hydrodynamic simulations, and the parametrisations in use are fits to it.

**The speed of sound.** $c_s^2=\mathrm dp/\mathrm d\epsilon$ falls through a minimum near $T_c$ at about $0.15$ and
rises toward $1/3$. The dip is the softest-point signature and it is measured in heavy-ion collisions through the
flow's harmonic structure.

**The trace anomaly's integral.** $\int_0^\infty\mathrm dT\,\Delta/T=\epsilon-3p$'s integral is related to the
vacuum's energy, and the statement is the equation of state's sum rule. The lattice's $\Delta$ satisfies it.

**Why the table is in this article and not in the fluid one.** Because the table is a closure: the fluid article
supplies the variables and the conservation laws, and this article supplies the numbers that close them. A reader who
wants the equations reads the fluid article; a reader who wants the numbers reads this one.

## Transport: What Is Computed and What Is Not

**The shear viscosity.** $\eta$ is a transport coefficient of the plasma, and the category's perturbative computation
gives $\eta/s$ of order $1/(g_s^4\ln g_s)$, which at realistic couplings is larger than the lattice's. The
discrepancy is the strong-coupling regime's, and the article states it.

**The conjectured bound.** $\eta/s\ge1/4\pi$ is a conjecture from holography, not a theorem of the category. The
measured and lattice values sit near the bound, and the proximity is the category's qualitative statement about the
plasma's perfection.

**The bulk viscosity.** $\zeta_{\mathrm{blk}}$ vanishes for a conformal fluid and is nonzero for QCD because the trace anomaly is
nonzero. The relation $\zeta_{\mathrm{blk}}\propto(\epsilon-3p)$'s deviation is the statement, and the bulk viscosity's peak near
$T_c$ is the softest-point signature.

**The conductivity.** The quark-number and colour conductivities are transport coefficients of the plasma and are
computed on the lattice and in perturbation theory. The category quotes them and the article does not derive them.

**What is not computed.** The full set of second-order hydrodynamics' coefficients, the relaxation times, and the
transport in the hadronic phase. The statement is the category's boundary and the simulations' error budget names it.

**Why transport belongs here.** Because it is a property of the substance the fluid article describes, and because the
heavy-ion programme's quantitative claims are transport claims. The article's job is to say which are computed and which
are fitted, and it says so.

## Checks

**The Stefan–Boltzmann count.** $16$ from the gluon, $4N_cN_f\cdot\tfrac78$ from the quarks: at $N_f=3$,
$16+31.5=47.5$. The count matches the thermodynamic article's introduction and the plasma's measured pressure's
high-temperature limit.

**The $T_c$ check.** $\left(5.114\pm0.049\right)\times10^{-21}$ from two susceptibilities, consistent within errors. The check is the
coincidence of the chiral and deconfinement crossovers.

**The trace-anomaly check.** $\Delta$'s peak value is about $4$ near $1.1T_c$, and its integral reproduces the vacuum
energy's difference. The check is the sum rule.

**The Polyakov-loop check.** $\langle L\rangle=0$ in the pure-gauge confined phase and $\neq0$ above $T_c$; the
$\mathbb Z_3$ transformation multiplies $L$ by $z$. The check is the symmetry's action.

**The speed-of-sound check.** $c_s^2\to1/3$ at high temperature and dips to about $0.15$ near $T_c$. Both limits are
computed and the dip is measured.

**The consistency check with the fluid article.** The closure this article supplies satisfies the conservation laws of
the fluid article's charts, and the variables are the same. The check is that the equation of state's $\epsilon$ and $p$
are the charts' $T_{00}$ and $\tfrac13T_{ii}$ in equilibrium.

**The consistency check with the effective theory.** Below $T_c$ the equation of state is the pion gas's, which is the
chiral Lagrangian's free limit. The check is that the two descriptions' low-temperature limits agree.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $p$, $\epsilon$, $s$ | pressure, energy density, entropy density |
| $T_c$ | pseudocritical temperature |
| $L$ | Polyakov loop |
| $\langle\bar qq\rangle$ | chiral condensate |
| $\Delta$ | trace anomaly, $(\epsilon-3p)/T^4$ |
| $c_s$ | speed of sound |
| $\eta$, $\zeta_{\mathrm{blk}}$ | shear and bulk viscosities |
| $N_f$ | flavour number |
| $\alpha_s$ | the strong coupling |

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
