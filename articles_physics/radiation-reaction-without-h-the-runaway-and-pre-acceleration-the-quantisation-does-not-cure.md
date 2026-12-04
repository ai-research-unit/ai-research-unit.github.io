# __Radiation Reaction Without $h$: The Runaway and Pre-Acceleration the Quantisation Does Not Cure__

----> <a href="../articles_physics_simplified/radiation-reaction-without-h-the-runaway-and-pre-acceleration-the-quantisation-does-not-cure_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *Force on a Trajectory from the Guidance Equation* slot of the classical corner, and
its question is whether the quantum removes the disease of the classical radiating charge. The Abraham–Lorentz–Dirac
equation has runaway solutions and accelerates before the force is applied, and the reflex is to say that the
quantum must cure it. The article tests that reflex against the corner's own coordinate.

**The claim.** The radiation-reaction term is of order $e^{2}$ and carries no $h/2\pi$. It survives the corner,
because it is present at $h/2\pi=0$; it survives the return of $h/2\pi$, because the classical limit of the quantum
theory reproduces it. The cure is the extended charge — a cutoff at the charge's own size — and not the quantum.
That is the sharpest statement the corpus can make about the difference between quantisation and regularisation.

**The answer.**

$$
\boxed{\;
m a_{\mu}=F_{\mu}^{\ \mathrm{ext}}+\frac{e^{2}}{6\pi}\Bigl(\ddot a_{\mu}
+\frac{a^{2}}{c^{2}}a_{\mu}\Bigr),
\qquad
\tau_{0}\equiv\frac{e^{2}}{6\pi mc^{3}}=6.27\times10^{-24}\ \mathrm s,
\qquad
a(t)\propto e^{t/\tau_{0}}\ \text{for }F=0
\;}
$$

**What this article is not.** It is not a derivation of the Liénard–Wiechert field, which the radiation article
carries; it is not the classical self-energy, which is the mass renormalisation's; and it is not a claim that the
quantum theory has runaway solutions. It is the attribution of the pathology to a coordinate, and the identification
of the move that removes it.

**Standing.** The charge is $e$, the mass $m_e$, and the speed $c$. The radiation-reaction time is
$\tau_{0}=e^{2}/(6\pi mc^{3})=2r_e/(3c)=6.27\times10^{-24}$ s with $r_e=2.818\times10^{-15}$ m. The ALD equation is
written in the Landau–Lifshitz form unless the third derivative is being discussed explicitly. The frequency
$1/\tau_{0}=1.6\times10^{23}\ \mathrm{s^{-1}}$ corresponds to $h/(2\pi\tau_{0})=105$ MeV.

## The Force on a Trajectory from the Guidance Equation

The force on a trajectory is the Lorentz force plus the self-force, and the self-force is computed from the
charge's own retarded field.

**The self-force's expansion.** The retarded Liénard–Wiechert field of a point charge is singular on the charge's
world line. Expanding it about the world line in the charge's radius gives a $1/r^{2}$ piece that renormalises the
mass, a $1/r$ piece that vanishes by symmetry, and a finite piece proportional to the third derivative of the
position. The third-derivative term is the radiation reaction, and its coefficient is $e^{2}/6\pi$ in units with
$c=1$.

**Where $h$ would enter.** Nowhere. The expansion uses the classical field, the classical trajectory and the
classical charge; $h/2\pi$ does not appear at any step. The radiation-reaction force is therefore present at
$h/2\pi=0$, and the corner inherits it whole. This is the first half of the claim: the corner does not delete it,
because it is not a loop.

**Why the third derivative is the problem.** A second-order equation needs two initial data, position and
velocity. The ALD equation is third order, so it needs three, and the third is an acceleration that the physics
does not supply. The extra solution is the runaway, and its existence is a property of the order of the equation
and not of the size of $e^{2}$.

## The Solutions

The ALD equation's homogeneous solutions are the diagnostic.

**The runaway.** With $F=0$ the equation is $\dot a=a/\tau_{0}$, whose solution is $a(t)=a(0)e^{t/\tau_{0}}$. The
acceleration grows exponentially with the time constant $\tau_{0}=6.27\times10^{-24}$ s, so a charge with any
initial acceleration radiates without bound. The solution is unphysical and it is not removable by a choice of
initial data that the theory licenses: the physical solution is a set of measure zero in the space of solutions.

**Pre-acceleration.** A force switched on at $t=0$ produces, in the physical solution, an acceleration before
$t=0$ over a time of order $\tau_{0}$. The effect is acausal, and its duration is the same $\tau_{0}$.

**The size of the acausality.** $\tau_{0}=6.27\times10^{-24}$ s corresponds to a length $c\tau_{0}=1.88\times10^{-15}$ m,
which is two thirds of the classical electron radius. The pre-acceleration therefore extends over a distance
smaller than any structure the classical theory resolves, and that is the clue to the cure.

**The order-reduced solution.** The Landau–Lifshitz form substitutes the zeroth-order equation into the
third-derivative term and keeps the first correction, giving a second-order equation with no runaway and with
pre-acceleration only at the order of the neglected terms. The reduction is a prescription, not a derivation, and
it is the standard way to use the ALD equation without its pathological solutions. It does not remove the
pathology; it selects the physical branch.

## The Applications

The three applications are the ones where the radiation reaction is measurable, and each shows the same
attribution.

**The synchrotron.** The radiation-reaction force's leading effect is the radiation damping of the orbit, and for
an electron in a magnetic field the damping time is long compared with $\tau_{0}$ by the ratio of the energy to
$mc^{2}$. The classical calculation is accurate and the quantum correction is a fractional change of order
$\alpha/\pi$ times the recoil parameter, which is the corner's remainder in a different guise.

**The beam.** In a linear accelerator the radiation reaction is the beamstrahlung, and its classical description is
the ALD force. The quantum correction is the discrete photon emission, and it is a correction of order
$h\nu/E$ and not a cure of the runaway.

**The radiating charge in a strong field.** At fields approaching $B_{\mathrm c}=4.4\times10^{9}$ T the classical
radiation reaction is comparable with the Lorentz force, and the classical description fails because the radiation
is hard enough to produce pairs, not because the runaway appears. The failure is again a short-distance failure,
and it is the same short distance.

**What the quantum does.** It gives the electron a width and a form factor at the Compton wavelength, and it makes
the trajectory an approximate object rather than an observable. It does not change the coefficient of the third
derivative, which is fixed by gauge invariance and the charge. The classical limit of the quantum theory is the
ALD equation, with the runaway, for motions slow compared with $mc^{2}/h$ but fast compared with $\tau_{0}^{-1}$.
There is no window in which the quantum has removed the third derivative and the classical limit has not restored
it.

## Neighbouring Objects, Deformations and Branches Not Taken

The nearest neighbour is the radiation article, which derives the Liénard–Wiechert field and states the radiated
power. The second is the classical self-energy, which supplies the mass renormalisation that sits beside the
third-derivative term. The branch not taken is to treat the ALD equation as fundamental: it is an effective
equation, valid at distances large compared with the charge's size, and its runaway modes live at distances where
it is not valid.

**The deformation that cures it.** Replace the point charge by a charge distribution of radius $R$. The self-force
becomes an integral over the retarded field of the distribution, the third derivative is replaced by a term with a
form factor $F(\omega R)$ that falls off above $\omega\sim1/R$, and the runaway modes are removed because the
equation is no longer a polynomial of degree three in the frequency. The cure is a regularisation, and its parameter
is $R$, not $h$. In the quantum theory the same form factor appears at $R\sim\lambda_{m_e}/(2\pi)$, which is where
the pair channel opens; the quantum supplies the value of $R$ and not the mechanism.

**The distinction, stated once.** Quantisation discretises the action and changes the algebra of observables.
Regularisation removes the short-distance structure and changes the equation's order. The ALD pathology is a
short-distance artefact, so it is removed by the second and not by the first. A theory that quantised a point
charge without regularising it would have both the runaway and the quantum.

## Checks

1. The radiation-reaction time. $\tau_{0}=e^{2}/(6\pi mc^{3})=6.27\times10^{-24}$ s.
2. The length. $c\tau_{0}=1.88\times10^{-15}$ m, two thirds of $r_e=2.818\times10^{-15}$ m.
3. The runaway. $a\propto e^{t/\tau_{0}}$ for $F=0$.
4. The pre-acceleration. Of order $\tau_{0}$ before a switched-on force.
5. The order. Third; three initial data; one unphysical branch.
6. The coefficient. $e^{2}/6\pi$, of order $e^{2}$ and independent of $h/2\pi$.
7. The corner. The term is present at $h/2\pi=0$.
8. The return of $h$. The classical limit reproduces the same third-derivative coefficient.
9. The frequency. $1/\tau_{0}=1.6\times10^{23}\ \mathrm{s^{-1}}$.
10. The energy. $h/(2\pi\tau_{0})=105$ MeV, above the pair threshold $1.022$ MeV.
11. The Landau–Lifshitz form. Second order, no runaway, a prescription and not a derivation.
12. The extended charge. A form factor $F(\omega R)$ falling above $1/R$ removes the runaway modes.
13. The quantum's $R$. $\lambda_{m_e}/(2\pi)=3.862\times10^{-13}$ m, where the pair channel opens.
14. The distinction. Quantisation discretises; regularisation changes the order; the pathology is short-distance.
15. The strong-field failure. At $B_{\mathrm c}=4.4\times10^{9}$ T the failure is pair production, not the runaway.

## Summary

The radiation-reaction term is of order $e^{2}$, carries no $h/2\pi$, and is a short-distance artefact of the point
charge. It survives the corner because it is classical, and it survives the return of the quantum because the
classical limit restores it. Its runaway and its pre-acceleration are properties of a third-order equation with a
coefficient fixed by the charge, and the move that removes them is the extended charge, whose radius is the
regularisation parameter.

| statement | value |
|---|---|
| $\tau_{0}$ | $6.27\times10^{-24}$ s |
| $c\tau_{0}$ | $1.88\times10^{-15}$ m |
| runaway | $e^{t/\tau_{0}}$ |
| order | third |
| cure | extended charge, radius $R$ |
| quantum's $R$ | $\lambda_{m_e}/(2\pi)=3.862\times10^{-13}$ m |

The corner's statement is therefore negative and sharp: quantisation is not regularisation, and a pathology that
lives below the theory's resolution is not cured by discretising the action.

## Summary of Notation

| symbol | meaning |
|---|---|
| $a_{\mu}$ | the four-acceleration |
| $\tau_{0}$ | $e^{2}/(6\pi mc^{3})$, the radiation-reaction time |
| $r_e$ | $2.818\times10^{-15}$ m, the classical electron radius |
| $F(\omega R)$ | the form factor of an extended charge |
| $R$ | the charge's radius, the regularisation parameter |
| $B_{\mathrm c}$ | $4.4\times10^{9}$ T |
| $h/(2\pi\tau_{0})$ | $105$ MeV, the runaway's energy scale |

## Further Reading

- [Radiation from Accelerated Charges](radiation-from-accelerated-charges-in-biquaternionic-form.html). The Liénard–Wiechert field and the radiated power.
- [The Classical Electron Radius and the Compton Wavelength](the-classical-electron-radius-and-the-compton-wavelength-two-lengths-the-corner-cannot-reconcile.html). The two lengths that bound the runaway.
- [The Complex Displaced Singularity and the Circle Electron](the-complex-displaced-singularity-and-the-circle-electron.html). An extended object that removes the point.
- [The Promotion of the Coupled Maxwell–Dirac System](the-promotion-of-the-coupled-maxwell-dirac-system-one-substitution-two-statistics-and-the-fock-space.html). What quantisation actually changes.
- [The Classical Spinning Particle](the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form.html). The other classical force law with a short-distance disease.
- [The Density and the Action of Electrodynamics](the-density-and-the-action-of-electrodynamics.html). The density whose self-interaction supplies the coefficient.
