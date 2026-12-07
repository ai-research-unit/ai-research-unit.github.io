# __Debye Screening: $\lambda_D$ and Where the Action Constant Re-enters a Classical Length__

----> <a href="../articles_physics_simplified/debye-screening-the-debye-length-and-where-h-re-enters-a-classical-length_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the *Solutions* slot of the composite corner, and its question is what length the corner's
screening produces. The Debye length is a classical length: $\lambda_D=\sqrt{\epsilon_0kT/ne^{2}}$ contains no
power of the action constant. The article asks where the constant re-enters, and the answer is the degeneracy.

**The claim.** The Debye length is classical and contains no power of the action constant, but the same screening formula, written
through the compressibility, becomes the Thomas–Fermi length when the gas is degenerate, and the Thomas–Fermi
length contains the action constant explicitly: $\lambda_{TF}\propto n^{-1/6}/\sqrt{m}$. The constant re-enters through the
density of states, and the crossover is at $kT\sim E_F$.

**The answer.**

$$
\boxed{\;
\lambda_D=\sqrt{\frac{\epsilon_0kT}{ne^{2}}}=1.70\times10^{28}
\quad(n=6.65\times10^{-84},\ T=2.82\times10^{-29}),
\qquad
\lambda_{TF}=\sqrt{\frac{\epsilon_0E_F}{ne^{2}}}=2.47\times10^{24}
\quad(n=6.65\times10^{-76})
\;}
$$

**What this article is not.** It is not the kinetic theory of screening, which needs the dielectric function; it is
not the plasma-frequency article, which is the corner's dynamical mode; and it is not a claim that the corner's
Debye length is wrong. It is the corner's length, its classicality, and the place where the constant comes back.

**Standing.** The charge is $e$, the mass $m_e$, the density $n$, the temperature $T$. The Debye length's value is
for a laboratory plasma; the Thomas–Fermi length's is for a metal's conduction density with
$E_F=(\frac{1}{2m_e})(3n/8\pi)^{2/3}=5.88\times10^{-29}$. The screening length is the inverse of the screening wavenumber,
$k_s^{2}=\lambda_s^{-2}$.

## The Solutions

The screened potential is the corner's solution, and its length comes from the charge's response.

**The mechanism.** Place a test charge in the electron gas. The gas redistributes: electrons are attracted, the
potential is screened, and the screened potential is
$\phi=\frac{q}{4\pi\epsilon_0 r}e^{-r/\lambda_D}$. The length $\lambda_D$ is where the exponential has fallen by
$1/e$.

**The derivation.** Poisson's equation with the linearised Boltzmann response,
$\delta n=n(e\phi/kT)$, gives
$\nabla^{2}\phi-\lambda_D^{-2}\phi=-q\delta^{3}(\mathbf r)/\epsilon_0$, and the solution is the screened Coulomb
potential. The derivation uses the classical distribution, and that is where the classicality enters: the
Boltzmann factor is the $\varepsilon_{\mathrm{cls}}\to0$ limit of the Fermi distribution.

**The length's content.** $\lambda_D$ is the distance over which the gas can rearrange its charge. It grows with the
temperature, because a hotter gas has more thermal energy to spend on rearrangement, and shrinks with the density
and the charge, because a denser or more strongly charged gas screens more effectively.

**The degeneracy.** When $kT$ falls below the Fermi energy the Boltzmann response is replaced by the degenerate
response, $\delta n=\frac32n\,\delta\mu/E_F$, and the screening length becomes
$\lambda_{TF}=\sqrt{\epsilon_0E_F/ne^{2}}$. The two lengths are the same formula with the thermal energy replaced by
the Fermi energy.

**Where the action constant enters.** The Fermi energy carries it: $E_F\propto n^{2/3}/m_e$. The Thomas–Fermi length is
therefore $\lambda_{TF}\propto n^{-1/6}/\sqrt{m_ee^{2}/\epsilon_0}$, and the constant is explicit. The Debye
length's classicality is the classicality of the Boltzmann factor, not of the screening formula.

**The unified form.** Both lengths are the inverse square root of the charge's response:
$k_s^{2}=\frac{e^{2}}{\epsilon_0}\frac{\partial n}{\partial\mu}$, with $\partial n/\partial\mu=n/kT$ classical and
$\frac32n/E_F$ degenerate. The formula is the corner's, and the constant enters through $\partial n/\partial\mu$.

## The Field Equation

The screening is a solution of the corner's field equation with a constitutive response, and the response is where
the two regimes differ.

**The corner's equation.** $\nabla^{2}\phi=-\rho/\epsilon_0$ with $\rho=-e\,\delta n$ and $\delta n$ the gas's
response. The equation is the elliptic one of the previous articles, and the screening is its Green function's
long-distance behaviour.

**The linear response.** The response's coefficient is the compressibility, and the compressibility is a
thermodynamic quantity. The corner's thermodynamics supplies it: the ideal gas's $n/kT$ in the classical regime, the
degenerate gas's $\frac32n/E_F$ in the quantum regime. The field equation is the same; the constitutive relation
changes.

**The screening's self-consistency.** The linearised response is valid when $e\phi\ll kT$ or $E_F$, and the
screening length is then independent of the test charge. For a strong test charge the response is nonlinear and the
screening length becomes charge-dependent; the corner's linear theory is the weak-field limit, and the article
states the condition.

**The constant's reappearance.** The field equation has no action constant; the constitutive relation does. That is the general
structure of a classical field theory with a quantum equation of state, and the Debye–Thomas–Fermi pair is its
simplest example: the same Green function, two responses, one of which contains the constant.

## The Applications

The screening length is applied wherever a charge sits in a gas.

**The plasma.** The Debye length sets the scale below which the plasma is not neutral and above which it is. The
plasma parameter, the number of electrons in a Debye sphere, measures the plasma's ideality, and the corner's
screening is its basis.

**The electrolyte.** The same length with the ions' charges and the solvent's permittivity is the Debye–Hückel
length, and the activity coefficients' logarithm is the corner's screened potential evaluated at contact. The
application is the corner's with a different mass and charge.

**The metal.** The Thomas–Fermi length is the screening length of a metal's conduction electrons, and it sets the
thickness of the surface charge layer. The length carries the action constant, and the metal's screening is the corner's
constitutive relation with the degenerate response.

**The semiconductor.** The doping density and the temperature place the gas between the two regimes, and the
screening length interpolates. The interpolation is the corner's formula with the full $\partial n/\partial\mu$, and
the article records it as the application where the constant's re-entry is continuously visible.

**The corner's boundary.** The screening length is a static, classical quantity: no loop, no radiation, no
retardation. Its quantum content is entirely in the equation of state, and that is why the article can state the
constant's re-entry as a single sentence about the compressibility.

**The plasma's sheath.** A probe in a plasma is surrounded by a sheath of thickness a few $\lambda_D$, and the
sheath's thickness sets the probe's collected current. The application is the corner's, and its accuracy is the
linear-response approximation's.

**The colloid's stability.** Charged colloidal particles in an electrolyte repel through a screened Coulomb
potential whose range is $\lambda_D$, and the range sets whether the suspension flocculates. The application is
classical throughout and it uses the same length with the ions' charges.

**The semiconductor's depletion layer.** A doped semiconductor's depletion width is a Debye length with the doping
density in place of $n$, and it sets the junction's capacitance. The application is the corner's most precise use of
the length, and its error is the linearisation's.

## Neighbouring Objects, Deformations and Branches Not Taken

The neighbours are the dynamical screening and the kinetic corrections.

**The dynamical screening.** At finite frequency the response is the dielectric function, and the screening length
becomes frequency-dependent. The deformation is the time dependence, and the corner's static length is its
zero-frequency limit.

**The kinetic correction.** The Lindhard function replaces the compressibility by the full response, and the
screening length acquires oscillations (the Friedel oscillations) at the Fermi surface. The deformation is the
kinetic description, and it leaves the corner's formula as the long-wavelength limit.

**The relativistic correction.** For a relativistic gas the response changes and the screening length acquires
$kT/m_ec^{2}$ corrections. The deformation is the second collapse's undoings, and the corner's length is the
non-relativistic limit.

**The branch not taken.** A theory in which the screening length is a pure number times a length in the density
would have no equation of state and no action constant. The corner does not have that theory: its screening length is a
thermodynamic quantity, and the thermodynamics is where the constant lives.

## The Chain

**The chain's head.** The corner's Poisson equation with a classical charge density. No power of the action constant appears in the
equation, and that absence is the chain's starting point.

**The chain's response.** The electron gas's density responds to the potential through the Boltzmann factor, and the
linearised response is the compressibility. The Boltzmann factor is classical, so the chain is classical through its
second link.

**The chain's length.** Poisson's equation with the linear response gives
$\lambda_D=(\epsilon_0kT/ne^{2})^{1/2}$, a length built from $e$, $n$, $T$ and $\epsilon_0$ with no action constant.
The chain's output is therefore a classical length.

**The chain's re-entry point.** At degeneracy the Boltzmann response is replaced by the Fermi response, and the Fermi
energy carries the action constant: $E_F\propto n^{2/3}/m_e$. The Thomas–Fermi length that results carries it, and the
chain's classical output becomes a quantum one at the degeneracy's boundary.

**The chain's lesson.** A length can be classical in its mechanism and quantum in its regime. The Debye length's
mechanism is Boltzmann's, and its regime's boundary is Fermi's, and the article's title names the seam between them.

**The length's scale.** For a laboratory plasma at $T=2.82\times10^{-29}$ and $n=6.65\times10^{-86}$, the Debye length is
$5.43\times10^{30}$; for the ionosphere it is of order $2.47\times10^{32}$; for a metal's degenerate gas the Thomas–Fermi
length is $1.23\times10^{24}$. The formula is one, the regimes are three, and the constant's presence is the
difference between the last and the first two.

**The plasma parameter.** The number of electrons in a Debye sphere, $N_D=n\lambda_D^{3}$, must be large for the
screening picture to hold, and its inverse is the plasma's coupling. The corner's linearisation is the statement
$N_D\gg1$, and the condition is the same one that makes the fluid description legitimate.

**The screening's potential.** The screened potential is $\phi=(q/4\pi\epsilon_0r)e^{-r/\lambda_D}$, and its range is
the length. The exponential is the linearised Boltzmann response's, and its derivation needs the potential's energy
to be small compared with $kT$, which is the linearisation's other half.

**The length's divergence at $T\to0$.** As $kT\to0$ the classical $\lambda_D$ diverges, and the divergence is the
signal that the Boltzmann response has failed: the gas has become degenerate and the Fermi response replaces it. The
quantum length that results is finite at $T=0$, and the contrast is the article's re-entry point read as a limit.

**The response's linearity.** The linearised response is valid when $e\phi\ll kT$, so the screening length is a
property of the linear regime and not of a strong field. At a strong field the response saturates at the nonlinear
Debye–Hückel or the fully nonlinear Poisson–Boltzmann solution, and the length becomes an amplitude-dependent
concept.

**What the length is not.** It is not a screening *time*: the length is static and says nothing about how fast the gas
rearranges. The dynamical screening's time scale is $1/\omega_p$, which is the plasma article's mode, and the two
articles are the static and dynamic faces of one response.

**The derivation's two lines.** Gauss's law gives $\nabla^{2}\phi=-\rho/\epsilon_0$, the Boltzmann response gives
$\rho=-e^{2}n\phi/(kT)$, and the two together give $\nabla^{2}\phi=\phi/\lambda_D^{2}$ with
$\lambda_D^{2}=\epsilon_0kT/(ne^{2})$. The derivation is two lines and neither uses the action constant.

**The re-entry's precise point.** The Fermi energy's density dependence is the whole quantum content, and it enters through the
compressibility $\partial n/\partial\mu$ rather than through the field equation. The Debye length is therefore a
classical length whose quantum replacement shares its structure and differs in one constitutive coefficient.
## Checks

1. The Debye length. $\lambda_D=\sqrt{\epsilon_0kT/ne^{2}}$.
2. The value. $1.70\times10^{28}$ at $n=6.65\times10^{-84}$, $T=2.82\times10^{-29}$.
3. The screened potential. $\frac{q}{4\pi\epsilon_0r}e^{-r/\lambda_D}$.
4. The response. $\delta n=n\,e\phi/kT$, the Boltzmann limit.
5. The Thomas–Fermi length. $\sqrt{\epsilon_0E_F/ne^{2}}=2.47\times10^{24}$ at $n=6.65\times10^{-76}$.
6. The Fermi energy. $E_F=(\frac{1}{2m_e})(3n/8\pi)^{2/3}=5.88\times10^{-29}$.
7. The degenerate response. $\delta n=\frac32n\,\delta\mu/E_F$.
8. The unified form. $k_s^{2}=\frac{e^{2}}{\epsilon_0}\partial n/\partial\mu$.
9. The action constant's entry. Through $E_F\propto n^{2/3}/m_e$.
10. The scaling. $\lambda_{TF}\propto n^{-1/6}/\sqrt{m_ee^{2}/\epsilon_0}$.
11. The crossover. $kT\sim E_F$.
12. The linearity condition. $e\phi\ll kT$ or $E_F$.
13. The plasma parameter. The electrons per Debye sphere.
14. The electrolyte. The Debye–Hückel length, the same formula.
15. The corner's status. Static, classical, with the constant in the equation of state.

## Summary

The Debye length is the corner's classical screening length, $\sqrt{\epsilon_0kT/ne^{2}}$, and it contains no
power of the action constant. The same formula written through the compressibility gives the Thomas–Fermi length when the gas is
degenerate, and that length contains the action constant through the Fermi energy. The constant re-enters through the density of
states, and the crossover is at $kT\sim E_F$.

| quantity | classical | degenerate |
|---|---|---|
| response | $n/kT$ | $\frac32n/E_F$ |
| length | $\lambda_D$ | $\lambda_{TF}$ |
| value | $1.70\times10^{28}$ | $2.47\times10^{24}$ |
| action constant | absent | explicit |
| regime | $kT\gg E_F$ | $kT\ll E_F$ |

The article's point is that a classical length can hide a quantum constant in its equation of state, and the
corner's screening is the cleanest place to see it.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\lambda_D$ | the Debye length |
| $\lambda_{TF}$ | the Thomas–Fermi length |
| $E_F$ | the Fermi energy |
| $\partial n/\partial\mu$ | the compressibility |
| $k_s$ | the screening wavenumber, $\lambda_s^{-1}$ |
| $k_B$ | Boltzmann's constant, written $k$ in the text |

## Further Reading

- [The Plasma Frequency](the-plasma-frequency-the-corners-one-collective-mode-and-the-radiation-it-cannot-have.html). The corner's dynamical mode.
- [Ampère Without Maxwell's Addition](ampere-without-maxwells-addition-infinite-signal-speed-and-the-equation-it-changes.html). The elliptic equation the screening solves.
- [The Classical Scalar Fluid](the-classical-scalar-fluid-a-perfect-fluid-whose-density-is-the-energy-and-whose-flow-is-the-gradient.html). The fluid whose compressibility supplies the response.
- [The Classical Fluid Thermodynamics](the-classical-fluid-thermodynamics-a-barotropic-fluid-is-isentropic-and-the-heat-it-cannot-convert.html). The equation of state the length uses.
- [Four Coefficients at the Electron Mass](four-coefficients-at-the-electron-mass-c-f-c-d-c-s-and-the-contact-term.html). The quantum coefficients the degenerate response mirrors.
- [The Direction the Remainder Grows](the-direction-the-remainder-grows-alpha-over-pi-at-the-electron-mass-and-at-m-z.html). The other place a classical bookkeeping meets a quantum constant.
