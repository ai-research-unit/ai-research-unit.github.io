# The Approximations of the Force-Free Layer

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Internal working note. No menu links it and no sitemap lists it. Companion to *The Approximations of the Standard
Model*, *The Approximations of the Primordial Phase*, *The Approximations of Quantum Electrodynamics* and *The
Approximations of Quantum Chromodynamics*.

The subject is *Biquaternion Universe Standard Model Force-Free* and nothing else. The density is the display's with
every vertex deleted:

$$-\tfrac14G_{a,\mu\nu}G_{a,\mu\nu}-\tfrac14F_{\mu\nu}F_{\mu\nu}-\tfrac12W_{+,\mu\nu}W_{-,\mu\nu}
-\tfrac14Z_{\mu\nu}Z_{\mu\nu}+m_W^2W_{+,\mu} W_{-,\mu}+\tfrac12m_Z^2Z_\mu Z_\mu
+\sum_{f=1}^{12}\bar\psi_f(i\mathbf{g}_{\mu}\partial_\mu-m_f)\psi_f
+\tfrac12\partial_\mu h\,\partial_\mu h-\tfrac12m_h^2h^2$$

Twenty-nine rows, no vertex, five blocks folded to four, ten parameters: the nine charged-fermion masses and $m_h$.
The two vector masses are carried as Proca masses and are the images of $g$, $g_{\mathrm Y}$ and $v$. The twelve
Dirac fields are the six quarks and the six leptons, colour being a multiplicity of three and not a symmetry that
acts; the three neutrinos are massless in the minimal content, which is why the count of masses is nine and not
twelve. One real scalar. Four leaves: Maxwell, Proca, Dirac, Klein–Gordon.

The question is the one the previous four notes trained: **which of the Standard Model's seven corners and twelve
refusals still mean anything here?** The answer is sharper than in any category so far. Four corners survive, one
dies, two stop being corners at all; and the count of corners equals the count of coordinates, which happens
nowhere else. The layer is also the only category in the corpus whose *approximations* are almost all exact, and
the note has to say repeatedly that an exact statement is not a corner.

## 1. What the layer is, and the three axes it inherits

The layer is reached by one move and constrained by one condition, and neither is a corner.

**The move is the ray.** $g_s,g,g_{\mathrm Y},y_f,\varpi\to0$ along the path that holds the masses fixed; the
literal $g\to0$ at fixed $v$ would send $M_W$, $M_Z$, $m_f$ and $m_h$ to zero and produce a massless theory, not
this one. The ray is a specialisation: it sets constants to zero and owes no error bar. The counts it closes are
$49\to29$ rows, $53\to0$ vertices, $20\to10$ folded rows and $19\to10$ parameters.

**The condition is the census.** The density is $\mathcal L^{(4)}$: the dimension-four term and nothing above it.
That cut is not produced by the ray, and §10's third article is about the one place where the difference shows.

**The third axis is the case tree**, whose floor is the four leaves. Asking the display's nine cases of this layer
is instructive, because five of the nine dissolve:

| the display's case | what it does | here |
|---|---|---|
| pure Yang–Mills, $N_f=0$ | deletes the twelve Dirac rows | a case; the twelve bosonic carriers alone |
| quenched | sets a fermion determinant to one | **no content**: there is no loop, hence no determinant and no sea; valence and sea are the same |
| chiral, $m_f\to0$ | deletes a mass row | a case, and *exact*: the massless free theory is chirally invariant, with no Goldstone and no condensate |
| heavy quark, $m_Q\to\infty$ | makes the carrier static | a case: the kinetic row goes and with it the pair content |
| lattice at finite $a$ | a regulator | not a case of this density |
| strong-coupling corner | $g_s$ large | **impossible**: the coupling is zero, and $1/0$ is not a limit |
| $N_f\ge17$ | flips the sign of $b_0$ | **no content**: there is no coefficient to flip |
| $\theta=0$ | deletes the topological row | **no content**: the row died with the ray, so $\theta$ is not one of the ten |
| de-gauging, $g_s\to0$ | deletes the gauge field | the layer *is* this case, so it is not a case of itself |

Five of the nine dissolve, and each dissolves for a different reason: no loop, no coupling, no coefficient, no
parameter, or no distance from itself. That table is the note in miniature. A layer with no vertex is not a small
version of an interacting theory; several of the theory's instruments have nothing to grip.

## 2. The audit: the seven corners of the Standard Model, tested here

| # | Standard Model corner | coordinate | verdict here | why |
|---|---|---|---|---|
| 1 | classical limit | $\varepsilon_{\mathrm{cls}}\to0$ | **survives, with a remainder that is a constant** | there is no diagram to draw, so the only action-dependent piece is the Gaussian determinant; it shifts no row, and every quantity built from the rows is exact |
| 2 | non-relativistic limit | $v\to0$ | **survives, and cannot print a value** | the free reduction gives $m+p^2/2m-p^4/8m^3$; the Darwin, spin–orbit and magnetic terms all vanish with the field, and the remainder $v^2/4$ has no theory-side coefficient |
| 3 | classical non-relativistic | $1/(2\pi)$ then $v$ | **dies** | the $\tfrac12$ is Thomas precession, and precession needs an acceleration; with no force the two limits commute and the composite is their intersection |
| 4 | short-wavelength limit | $\varepsilon_{\mathrm{ad}}\to0$ | **survives on sixteen of twenty-five carriers** | a ratio needs a theory-side length, and the nine massless vectors have none; on the massive ones the corner is the ray limit, exact for a plane wave |
| 5 | decoupling limit | $p/\Lambda\to0$ | **becomes the origin** | the layer has no tower and no running, so the cut is its definition rather than a limit taken inside it |
| 6 | mean-field limit | $1/N\to0$ | **survives, degenerately** | the constraint $g^2N$ fixed cannot be imposed at $g=0$; what the corner still deletes is the quantum potential, and that is all it deletes |
| 7 | strong-coupling limit | $1/\alpha_s\to0$ | **undefinable** | the corner is reached by making a coupling large; here the coupling is zero |

**Four survive, one dies, two stop being corners.** The two that stop are the Standard Model's one valueless
corner and its most expensive one: the decoupling corner was the only corner it could not value, and here it is not
a corner but the premise;
its strong-coupling corner was empty above $M_{\mathrm{VR}}$ and full in the strong sector, and here it is not
empty but written with a denominator of zero.

**Why the composite dies, exactly.** The Standard Model's argument for seven corners from six coordinates is that
$\varepsilon_{\mathrm{cls}}\to0$ then $v\to0$ gives a spin–orbit coefficient of $\tfrac12$ while the reverse order gives $1$, and no higher
order restores the missing factor because a Galilean boost is exact at every order in $v$. The factor of $\tfrac12$
is Thomas precession, and Thomas precession is what a spin does when its frame is accelerated. In this layer nothing
is accelerated: the world lines are straight. The two limits therefore commute, the composite is the intersection of
two corners and not a third object, and the arithmetic of the layer is four corners on four coordinates.

**What that costs.** Every other category justifies an extra corner by a non-commutation, and this one cannot. If
the corpus's taxonomy is right, the free layer must be the case with no order-dependence anywhere, and it is: the
commutator of the two limits is proportional to the field strength, which is zero. That is a positive statement and
not a gap, and §10's first two articles are its two halves.

## 3. The audit of the twelve refusals

| # | refusal | verdict here | what changes |
|---|---|---|---|
| 1 | chiral, $m_q/\Lambda\to0$ | **stands, and becomes exact** | $\Lambda$ does not exist here, so the ratio loses its denominator; the massless case is a case, and the free chiral theory is exactly invariant with no Goldstone |
| 2 | heavy quark, $\Lambda/m_Q\to0$ | **stands, twice over** | $m_Q$ is a parameter, and $\Lambda_{\mathrm{QCD}}$ is not in the layer at all, so the candidate has neither numerator nor denominator |
| 3 | isospin, $m_u/m_d\to1$ | **stands** | $0.463$: the endpoint is order one, on a ratio of two of the ten |
| 4 | large $N_f$, $1/N_f\to0$ | **stands, and loses its teeth** | $N_f$ is content; in QCD the refusal had the sign of $b_0$ behind it, and here there is no $b_0$ |
| 5 | vacuum angle, $\theta\to0$ | **falls by absence** | $\theta$ is not one of the ten parameters: its row died with the topological block, so the candidate cannot be formulated |
| 6 | neutrino masslessness, $m_\nu/E\to0$ | **stands** | outside the ten, since the minimal content has no right-handed neutrino |
| 7 | Planck expansion, $E/m_P\to0$ | **stands** | no quantum gravity, hence no expression to expand |
| 8 | narrow width, $\Gamma/M\to0$ | **stands, and becomes vacuous** | every width is exactly zero: there is no vertex, so no carrier decays and the ratio is an identity rather than an approximation |
| 9 | thermal, $T/E\to0$ | **stands, and becomes exact** | a state and not a cut; the layer's thermodynamics is an ideal gas exactly, which is why the equation of state is a check and not a prediction |
| 10 | coupling ratio, $2\pi\alpha_u/\alpha_s\to0$ | **falls by absence** | both couplings are zero, so the ratio is $0/0$: not independent, and not defined |
| 11 | weak mixing, $\sin\theta_W\to0$ | **stands, and inverts** | $\theta_W$ survives only as the reading $M_W/M_Z=0.881$, a dial and not a knob — the exact failure the refusal names |
| 12 | mass ratio as a coordinate, $m_e/m_t\to0$ | **stands** | theory over theory: $3.4\times10^5$ from two of the ten, and zero knobs |

**Ten stand, two fall by absence.** The two that fall are the angle and the coupling ratio, and both fall because
the ray removed the parameter they act on. That is a different verdict from the previous notes, where refusals
failed by count, dimension, knob or origin: here two fail because the object is not in the layer.

**Three change character rather than verdict.** The chiral limit becomes exact, the narrow width becomes an
identity, and the weak mixing becomes a reading. Each still fails as a corner, and each
fails for a sharper reason than in the Standard Model.

## 4. Four coordinates, four corners

| # | coordinate | small when | what goes with it | the layer's value |
|---|---|---|---|---|
| 1 | $\varepsilon_{\mathrm{cls}}$ | one history replaces a superposition | the Fock structure; nothing in the density | no value: the remainder is a constant |
| 2 | $v$ | the carrier is slow | pairs, the small component, the kinetic tower above $p^2/2m$ | the formula $v^2/4$; no theory-side value |
| 3 | $\varepsilon_{\mathrm{ad}}=\lambda_m/(2\pi L)$ | the wavelength is short against the envelope | interference between separated paths | $6.1\times10^{-12}$ for the electron at $L=2.4683\times10^{32}$ |
| 4 | $1/N$ | the count is large | the quantum potential, and nothing else | $1/N=0.333$, a counting |

**Four corners and four kinds of budget**, which is the layer's signature:

| # | corner | what it prints | the kind of number |
|---|---|---|---|
| 1 | $\varepsilon_{\mathrm{cls}}\to0$ | $0$ | an exact zero: the remainder is a constant |
| 2 | $v\to0$ | $v^2/4$ | a formula with no coefficient |
| 3 | $\varepsilon_{\mathrm{ad}}\to0$ | $6.1\times10^{-12}$ | a bar that carries the length $L$ |
| 4 | $1/N\to0$ | $0.333$ | a counting |

**Not one of the four is a coupling.** The Standard Model's four bars were $\alpha_s/\pi$, $2\alpha_u$, $(2\pi Z\alpha_u)^2$
and $2\pi Z\alpha_u$, and the strong sector's were $\alpha_s/\pi$, $v^2$, $\alpha_s\ln(1/x)$ and $1/N$; all of them carried
a coupling or a charge. This layer has no coupling to carry, so its budgets must be built from an action, a speed, a mass
and a count. The substitution is visible in the third row: a bar that depends on $L$ is not a bar on the theory but
on the apparatus.

**No corner deletes a term, and one of them deletes nothing at all.** Corner 1 removes no row and its remainder
is a constant; corner 2 removes the kinetic tower above $p^2/2m$, which is a correction and not a row; corner 3
removes the interference between separated paths; corner 4 removes nothing, because its series terminates. So the
four corners are three numbers and one identity, and the identity is the strongest statement in the note: here a
limit costs nothing in the density.

## 5. What the shelf already holds

The layer has twenty-six articles and they are not to be rewritten. Ten of them bear directly on the corners and
fix their vocabulary.

| shelf | article | what it already establishes |
|---|---|---|
| the origin | *The De-Gauging of the Standard Model Display* | the ray, the four counts, the ten survivors, the four leaves, the radius |
| the roster | *The Fields and Admissible Terms of the Free Layer* | the four carrier types, the $49\to29$ ledger, the ten parameters |
| the promotion | *The Promotion of the Free Fields* and *The Free Fields' Second Quantisation* | four canonical quantisations, two statistics, the Fock space |
| the chain | *The Chain of the Free Layer* | the Gaussian functional and the four propagators |
| the emptiness | *The Empty Diagram: The Free S-Matrix and Why There Is No Cross Section* | the $S$-matrix is the identity, and the cross section is undefined rather than zero |
| the coefficient | *The Zero Coefficient: Why the Free Layer Has No Beta Function* | $\beta=0$, the counterterm, the anomalous dimension and the exactness |
| the regulator | *The Free Regulator: The Vacuum Energy and the Casimir Difference* | the zero-point sum and the one observable difference it leaves |
| the cut | *The Free Effective Theory: The Leading Term and the Interaction-Sized Error* | the layer as the SMEFT's dimension-four term and the matching |
| the fluid | *The Free Fluids*, *The Free Gases*, *The Thermal Field*, *The Entropy Current* | three charts, three statistics, one temperature, equilibrium without collisions |
| the leaves | *The Free Components: Maxwell, Proca, Dirac and Klein–Gordon* | the case tree's floor, leaf by leaf |

**The subtraction.** What the shelf states, the corners price. The zero coefficient article establishes
$\beta=0$; the corner articles establish what a *limit* costs when the coefficient is zero, which is a different
question and has the surprising answer that the limit's remainder is a constant. The empty diagram article
establishes that the cross section is undefined; §10's third article establishes that the cut which would define it
is the census and not the ray. The regulator article computes the Casimir difference; the first corner's article
says why that difference is the only place the corner is observable at all.

**Nothing below repeats a derivation.** Each of the twenty-two states a number, an edge, a restriction of domain or
a lost independence that the shelf does not have.

## 6. Corner 1: the classical limit, $\varepsilon_{\mathrm{cls}}\to0$ — four articles

The corner cannot delete a term, because no row of the density carries the action. What it does is change the space of
solutions, and what it leaves behind is a constant.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *The First Neglected Term Is a Constant: What a Free Theory's Loop Expansion Leaves* | `the-first-neglected-term-is-a-constant-what-a-free-theory-s-loop-expansion-leaves` | with no vertex there is no diagram to draw, so the only $1/(2\pi)$-dependent piece of the layer is the Gaussian determinant, which is the vacuum energy: it shifts no row, no mass and no propagator, so every quantity built from the rows is exact at order zero and the corner's remainder is a constant, observable only as a difference between two boundary conditions and not as a truncation error |
| The Density and the Action from the Force | *The Density That Does Not Know the Action Constant: Where the Quantum Number Enters a Free Theory* | `the-density-that-does-not-know-h-where-the-quantum-number-enters-a-free-theory` | no kept row carries $1/(2\pi)$ and no vertex multiplies it, so the action survives only where a mass or a speed carries it: nothing in the layer measures it alone, the ten masses and the limiting speed absorb it, and the corner is therefore invisible in every formula of the density — it is a change of what the formulas describe, not of what they say |
| Fields, Representations and Admissible Terms | *The Classical Limit Does Not Make Fermions Commute: Grassmann Numbers and Twelve Dirac Fields* | `the-classical-limit-does-not-make-fermions-commute-grassmann-numbers-and-twelve-dirac-fields` | the anticommutator vanishes with the commutator, so the classical limit of the twelve Dirac fields is twelve Grassmann-valued fields and not twelve commuting ones: the spin-statistics distinction survives $\varepsilon_{\mathrm{cls}}\to0$ intact, and the corner therefore does not erase the one structural difference between the twelve bosonic and the twelve fermionic carrier fields |
| The Promotion | *The Collapse of the Fock Space: One History in Place of a Superposition* | `the-collapse-of-the-fock-space-one-history-in-place-of-a-superposition` | the mode amplitudes become $c$-numbers and the number operator's commutator goes to zero: the antisymmetric part of the two-point function, which is the transition amplitude, vanishes with it, and what survives is the symmetric part, a Green's function of the classical equation — which is why the free propagator can be read on both sides of the corner and the cross section cannot |

**What this corner no longer needs.** $\beta=0$ and the exactness are *The Zero Coefficient*; the vacuum energy and
the Casimir difference are *The Free Regulator*; the four quantisations are *The Promotion of the Free Fields*. The
four here are what none of those asks: where the corner's remainder sits in a budget, why the density is silent
about the constant, why the fermions stay Grassmann, and what the promotion's object becomes on the other side.

## 7. Corner 2: the non-relativistic corner, $v\to0$ — five articles

The corner is the strongest in the layer and the poorest in numbers: it has a clean reduction, an exact statement
about spin, and no coefficient to attach to any of it.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| The Solutions | *Foldy–Wouthuysen Without a Field: The Four Terms That Survive and the Three That Do Not* | `foldy-wouthuysen-without-a-field-the-four-terms-that-survive-and-the-three-that-do-not` | the free reduction keeps the mass, the kinetic term and the two relativistic corrections $p^4/8m^3$ and $p^6/16m^5$, while the Darwin term, the spin–orbit term and the magnetic-moment term all carry $\mathbf E$ or $\mathbf B$ and vanish identically: the corner keeps the kinetic tower and loses every term through which the reduction would touch the spin |
| The Force on a Trajectory from the Guidance Equation | *The Spin That Does Not Precess: BMT With No Field* | `the-spin-that-does-not-precess-bmt-with-no-field` | the BMT equation reduces to $dS/d\tau=0$ when the field strength vanishes, so the corner's spin content is one constant vector along the trajectory: helicity is conserved exactly and the precession that the guidance equation's slot is named for has nothing to act on |
| The Density and the Action from the Force | *The Corner With No Theory-Side Number: $v^2/4$ and Nothing Else* | `the-corner-with-no-theory-side-number-v-squared-over-four-and-nothing-else` | the relative size of the first deleted term is $p^2/4m^2\approx v^2/4$, a formula in the coordinate with no coefficient from the layer: QED's version printed $(2\pi Z\alpha_u)^2$ because a Coulomb problem supplied $Z$, and here the theory supplies only $c$, which sits in the arena and in none of the ten parameters — so the corner cannot print a value: it is the first corner in the corpus whose budget is empty for want of a quantity rather than for want of a symbol |
| Fields, Representations and Admissible Terms | *The Galilean Limit of a Dirac Field Is the Lévy-Leblond Field* | `the-galilean-limit-of-a-dirac-field-is-the-levy-leblond-field` | $v\to0$ of the free Dirac equation gives a four-component equation first order in space and time, and the two-component Schrödinger equation requires the further elimination of the small component: the corner's own content is that the non-relativistic limit of a spin-$\tfrac12$ carrier is not the Schrödinger equation, and the difference is a factor of two in the component count |
| The Applications | *The Nine Masses and the One Ratio: Which Carrier Obeys the Corner* | `the-nine-masses-and-the-one-ratio-which-carrier-obeys-the-corner` | at a fixed kinetic energy $v\propto 1/\sqrt m$, so $3.2676\times10^{-29}$ gives $2.0\times10^{-3}$ for the electron and $3.4\times10^{-6}$ for the top, a factor $582$: the corner's availability is a property of the process and not of the carrier, and the free layer is the only place this can be said without a binding energy setting $v$ |

**What this corner no longer needs.** The free Dirac solutions and the plane-wave basis are *The Solutions* slot of
the category; the helicity arithmetic is *Helicity in Biquaternionic Form*; the massless limit is *Conformal
Invariance and the Massless Limit*. The five here are what changes when the field the reduction usually couples to
is absent: two terms vanish, the spin stops precessing, the remainder has no coefficient, the Galilean limit is not
Schrödinger's, and the availability of the corner is set by the process.

## 8. Corner 3: the short-wavelength corner, $\varepsilon_{\mathrm{ad}}\to0$ — four articles

The corner's domain is a proper subset of the roster, which no other corner in the corpus has, and on that subset
it is the only corner whose entire remainder is a single named term.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *Nine Carriers Without a Wavelength: Why the Corner Cannot Be Stated for the Photon and the Gluons* | `nine-carriers-without-a-wavelength-why-the-corner-cannot-be-stated-for-the-photon-and-the-gluons` | $\varepsilon_{\mathrm{ad}}=\lambda_m/(2\pi L)$ needs a theory-side length, and the nine massless vectors have none: the corner exists on sixteen of the twenty-five carrier fields, the three massive vectors, the twelve fermions and the scalar, so its domain is a subset of the roster — a restriction no other corner of the corpus carries |
| The Solutions | *The Ray Limit of a Free Field Is Exact for a Plane Wave and Wrong by $\varepsilon_{\mathrm{ad}}$ for a Packet* | `the-ray-limit-of-a-free-field-is-exact-for-a-plane-wave-and-wrong-by-epsilon-for-a-packet` | with zero curvature the transport equation is trivial, the polarisation is constant along a straight ray, and the corner's entire remainder is the diffraction of a packet, of order $\varepsilon_{\mathrm{ad}}$: at $L=2.4683\times10^{32}$ the electron gives $\varepsilon_{\mathrm{ad}}=3.86\times10^{-13}/(2\pi\times10^{-2})=6.1\times10^{-12}$, and that single number is the whole budget of the corner |
| The Chain | *The Eikonal Phase of a Free Propagator: A Line and Not a Path-Ordered Matrix* | `the-eikonal-phase-of-a-free-propagator-a-line-and-not-a-path-ordered-matrix` | the eikonal phase is $e^{ip\cdot x}$, a number, because there is no connection to order along the path: the corner's object is one-dimensional where the strong sector's is $\mathrm{SU}(3)$-valued, and the only structure the phase keeps is the constant polarisation it transports |
| Neighbouring Objects | *Interference Without a Force: What the Corner Deletes and What Survives It* | `interference-without-a-force-what-the-corner-deletes-and-what-survives-it` | two paths in the layer are two straight lines and the corner deletes the term between them; what survives is the intensity transport, and the fringe spacing $\lambda L/d$ is $\varepsilon_{\mathrm{ad}}$ measured in the apparatus, so the corner is exact precisely when the fringes are unresolved — which locates its edge in the detector and not in the density |

**What this corner no longer needs.** The eikonal and the adiabatic limit above $M_{\mathrm{VR}}$ are the primordial
note's, and the strong sector's path-ordered version is the QCD note's; the free layer's difference is that the
phase is a number and the transport is trivial. What is new here is the restriction of domain, the exactness for a
plane wave, the line-not-matrix statement, and the location of the corner's edge in the detector.

## 9. Corner 4: the mean-field corner, $1/N\to0$ — four articles

The corner keeps its variable and loses its mechanism: $1/N=0.333$ is a fact about content, and nothing in the layer
is organised by it. What the corner still does is delete the quantum potential, and that is worth four articles
only because the deleted set is exactly one term.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *The Constraint That Cannot Be Imposed: $g^2N$ Fixed at $g=0$* | `the-constraint-that-cannot-be-imposed-g-squared-n-fixed-at-g-equals-zero` | the planar limit is defined at fixed $g^2N$; with every coupling zero the product is zero for every $N$, so the constraint that defines the corner cannot be imposed and the limit degenerates into a limit of the content: the corner keeps its variable $1/N=0.333$ and loses the mechanism that made the variable small |
| From the Element to the Fluid Equations | *Wick's Theorem Is the Master Field: Factorisation at Large $N$ Without a Diagram* | `wick-s-theorem-is-the-master-field-factorisation-at-large-n-without-a-diagram` | for a Gaussian measure the colour-singlet four-point function factorises at finite $N_c$ and not merely at leading order, because factorisation is Wick's theorem applied to $N_c$ independent copies and not a resummation of planar diagrams: the $1/N$ series of a singlet correlator terminates at its first term, and the free energy is exactly $N_c$ times its one-colour value, so what QCD achieves only asymptotically is an identity here |
| The Informational Sector | *What the Counting Counts When There Is Nothing to Count: One Third and No Diagrams* | `what-the-counting-counts-when-there-is-nothing-to-count-one-third-and-no-diagrams` | $1/N=0.333$ at $N=3$ and no diagram is non-planar, because there are no diagrams: the corner's distance is a number about content and not about a truncation, so it fails the requirement that a corner's discarded piece be a term or a correction — for the opposite reason from the strong sector's, where the series is deleted rather than never having existed |
| The Particular Cases | *The Many-Colour Limit as a Case: Three Copies of Every Quark and Not a Limit of Anything* | `the-many-colour-limit-as-a-case-three-copies-of-every-quark-and-not-a-limit-of-anything` | in the layer colour is a multiplicity of three on each quark field and multiplies no vertex, so $N_c=3$ is content and $N_c\to\infty$ is a case of the content: it is the sharpest form of the refusal, because with no vertex nothing depends on $N$ except the degeneracy of print |

**What this corner no longer needs.** The three charts and the three statistics are *The Free Fluids* and *The Free
Gases*; the many-colour counting in the interacting case is the strong sector's, and the quantum potential and the
irrotational dust that go with it are already stated for the non-quantum scalar in *The Quantum Apparatus of a
Non-Quantum Scalar*, so nothing here repeats that. The four here are the degenerate constraint, the factorisation
that terminates, the counting with nothing to count, and the reason $N_c\to\infty$ is a case of the content rather
than a corner.

## 10. The corners the move removed — five articles

Three of the Standard Model's seven corners are not corners here, and the three negatives are the most informative
part of the audit. Each is a positive statement about the layer's structure, and one of the five articles is the
place where the census and the ray disagree about what they delete.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| The Force on a Trajectory from the Guidance Equation | *Why There Is No Thomas Half: A Composite Corner Needs an Acceleration* | `why-there-is-no-thomas-half-a-composite-corner-needs-an-acceleration` | the $\tfrac12$ of the composite corner is the non-commutativity of a boost with an acceleration; with no force there is no acceleration, the two limits commute exactly, and the composite is the intersection of two corners rather than a third — it is the only category that counts corners on coordinates and comes out with no composite, because it has nothing to accelerate |
| Origin of the Model | *Four Corners on Four Coordinates: The Only Category Without a Composite* | `four-corners-on-four-coordinates-the-only-category-without-a-composite` | the Standard Model counts seven corners on six coordinates, electrodynamics five on four and the strong sector six on five, while this layer counts four on four: the excess is one wherever an acceleration exists, and the price of this layer's arithmetic is that it cannot exhibit the order-dependence every coordinate-based category uses to justify its extra corner |
| The Effective Theory | *The Cut the Couplings Were Doing: Why Dimension Six Survives the Ray and Not the Census* | `the-cut-the-couplings-were-doing-why-dimension-six-survives-the-ray-and-not-the-census` | the ray zeroes $g$, $g_{\mathrm Y}$, $y_f$ and $\varpi$, but an operator such as $(H^\dagger H)^3/\Lambda^2$ carries none of them and survives the ray: what removes it is the census $d\le4$ alone, so the layer's truncation is load-bearing in a way the display's is not, and the two deletions must not be conflated |
| The Effective Theory | *Decoupling Without a Distance: The Corner That Became the Premise* | `decoupling-without-a-distance-the-corner-that-became-the-premise` | $p/\Lambda\to0$ has no content in a layer with neither running nor a tower: $\Lambda$ appears in none of the twenty-nine rows and none of the ten parameters, exactly as in the display, but here the statement is not a limit taken and a cut assumed — it is the definition of the object, which is why the Standard Model's only valueless corner is this category's origin |
| The Gauge Promotion, the Anomaly and the Axioms | *A Corner Needs a Coupling: $1/\alpha\to\infty$ Where $\alpha=0$* | `a-corner-needs-a-coupling-one-over-alpha-to-infinity-where-alpha-equals-zero` | the strong-coupling corner is reached by making a coupling large; here all five couplings are zero, and $1/0$ is not a limit: the corner is absent from the definition rather than empty of content, which gives the corpus three verdicts on one corner — void in its first form above $M_{\mathrm{VR}}$, full in the strong sector, and undefinable here |

**Why these belong in this section at all.** The corpus's other notes state what a corner *is*; this one has to
state, three times, why a corner is *not*, and each negative is a check on the taxonomy: the composite dies because
a non-commutation is a physical effect and this layer has no source for it, the strong-coupling corner dies because
a limit needs a variable, and the decoupling corner dies because a cut that is the definition cannot also be a move.
A taxonomy that could not say these three things would be a vocabulary and not a classification.

## 11. What the four corners refuse

The layer inherits twelve refusals, three of which change character in §3. It adds three of its own, and all three
presuppose a force.

**The Born approximation.** It expands in the potential, and there is no potential.

**The impulse approximation.** It freezes the spectators during a collision, and there are no collisions.

**The optical theorem as a computational tool.** It relates a forward amplitude to a total cross section, and both
are undefined, as *The Empty Diagram* states.

**The sharpest inherited refusal is the narrow width.** Every width is exactly zero, so $\Gamma/M=0$ is an identity
and the approximation it licenses has nothing to approximate. That is stronger than the Standard Model's version,
where the ratio was small and the approximation exact in practice; here it is exact and vacuous.

**And the four a reader will look for and not find**, because they belong to the display and not to the layer: the
chiral expansion in $m_\pi/(4\pi f_\pi)=0.121$, the heavy-quark expansion in $\Lambda/m_Q$, the lattice spacing,
and the topological expansion in $\theta$. Each is a coordinate of a different origin, and in this layer their
coefficients would be constants rather than running quantities.

## 12. Master table

| # | corner | coordinate | endpoint | deleted or corrected | the number | articles |
|---|---|---|---|---|---|---|
| 1 | classical limit | $\varepsilon_{\mathrm{cls}}$ | 0 | the Fock structure; nothing in the density | $0$, exact | 4 |
| 2 | non-relativistic | $v$ | 0 | pairs, the small component, $p^4/8m^3$ and above | $v^2/4$, no value | 5 |
| 3 | short wavelength | $\varepsilon_{\mathrm{ad}}$ | 0 | interference; the diffraction of a packet | $6.1\times10^{-12}$ at $2.4683\times10^{32}$ | 4 |
| 4 | mean-field | $1/N$ | 0 | the quantum potential | $0.333$, a counting | 4 |
| — | the composite | $1/(2\pi)$ then $v$ | does not exist | — | — | 2 |
| — | the cut | $p/\Lambda$ | is the premise | — | — | 2 |
| — | the strong coupling | $1/\alpha$ | is undefined | — | — | 1 |

Twenty-two articles: four corners and three negatives. Four print a budget of four different kinds — an exact zero,
a formula, a bar carrying a length, and a counting — and the count of independent numbers is three, because corner
1's budget is a zero and a zero is not a measurement.

## 13. Against the four companion notes

| | primordial | Standard Model | QED | QCD | this layer |
|---|---|---|---|---|---|
| coordinates | 0 | 6 | 4 | 5 | 4 |
| corners | 9 | 7 | 5 | 6 | 4 |
| corners minus coordinates | — | 1 | 1 | 1 | **0** |
| printed bars | 2 (one a bound) | 4 | 5 | 4 | 1 |
| candidates refused | 13 | 12 | 7 | 12 | 12 |
| carriers that decay | — | yes | yes | yes | **none** |
| the tree theory interacts | no | yes | no | yes | no |
| the cut is valued | no | no | yes ($m_e$) | yes, computed | is the definition |

**The one line that carries the difference.** The corpus's arithmetic has been "one more corner than coordinates",
in three categories that index corners on coordinates and for one reason each time: a pair of limits that does not
commute. The primordial phase's nine corners are not indexed that way, so its column records a dash and not an
exception. This layer is the
counter-example that proves the rule, because the non-commutation is proportional to the field strength and the
field strength is zero. Four and four is not a defect of the count; it is the count working.

**The second line.** QED's cut is a parameter with a value, QCD's is an output with a value, the Standard Model's is
a parameter without one, and this layer's is its definition. Four categories, four statuses for one symbol, and only
the two in the middle can be priced.

**Where this note is poorer than all four.** One bar, and it carries the length of the apparatus. A layer with no
coupling has nothing to put in a remainder, so its approximations are exact where they are available and unavailable
where they are not; and the interval between "exact" and "undefined" is where every one of the twenty-two articles
lives.

## 14. One disagreement in the corpus, recorded

**Twelve masses or nine?** *The Fields and Admissible Terms of the Free Layer* says in its roster section that "the
twelve Dirac fields are twelve independent fields with twelve masses", and in its ledger section that "the ten
parameters are the nine fermion masses and $m_h$". Both cannot hold: twelve masses plus $m_h$ is thirteen, and the
count $19\to10$ that the Origin article closes requires ten. The ledger is right and the roster sentence is loose,
for the reason the Standard Model's note gives: the minimal content has no right-handed neutrino, so the three
neutrinos are massless and the masses are nine. The sentence should read twelve fields, nine masses and three
massless neutrinos when the article is next opened; it is not corrected here because the corpus is not this note's
remit.

**What the disagreement costs a reader of this note.** Nothing, because every article below uses the ledger's count:
the ten parameters are the nine masses and $m_h$, and the corner that turns on a mass ratio (corner 2) uses the
nine. But a reader who took the roster sentence seriously would compute eleven parameters to the layer's ten, and
would then mis-price corner 2's availability by one carrier.

## 15. What this note does not claim

It does not claim the four exhaust the subject. They exhaust this origin: the chiral expansion, the heavy-quark
expansion, the lattice and the topological expansion are coordinates of four other Lagrangians, each reached by
matching.

It does not claim the layer is interesting in the way the others are. It is the corpus's control: a case where the
machinery of limits can be run with the couplings set to zero, and the run's value is that it tells you which parts
of that machinery needed something the move removed. Three of the seven corners fail here, each for want of a
different thing: an acceleration, a coupling, a distance. That is a fact about the taxonomy which no interacting
category could have supplied, because in an interacting category all three are present.

It does not claim the twenty-two are written. They are a plan, one claim each.

## Notation

A **coordinate** is one of four expansion ratios. A **corner** is a region of the four-dimensional lattice. A
**case** assigns a value to a coefficient and deletes the row it owns when the value is zero. The **ray** is the
de-gauging path; the **census** is $d\le4$. $\mathcal L_{\mathrm{free}}$ is the twenty-nine-row density. The ten
parameters are the nine charged-fermion masses and $m_h$; $M_W$ and $M_Z$ are Proca masses carried as the images of
$g$, $g_{\mathrm Y}$ and $v$, and $\theta_W$ is the reading $M_W/M_Z=0.881$. $1/N=0.333$ is a counting. The
**radius** is the interaction the move deleted.

## Further reading

[The Approximations of the Standard Model](approximations-of-the-standard-model.html). The seven corners and twelve
refusals audited in §2 and §3.
[The Approximations of Quantum Electrodynamics](approximation-Quantum-Electrodynamics.html). The interacting sibling
whose corner this layer cannot have, and the comparison §13's second line draws.
[The Approximations of Quantum Chromodynamics](approximation-Quantum-Chromodynamics.html). The other interacting
sibling, and the corner that is undefinable here.
[The Approximations of the Primordial Phase](approximations-of-the-primordial-phase.html). The same job above
$M_{\mathrm{VR}}$, where no coupling is small either.
[The Approximation Lattice](Archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html).
The six coordinates and the two non-commutations — the second of which this layer does not have.
[The De-Gauging of the Standard Model Display](../articles_physics/origin-of-the-model-the-de-gauging.html). The
ray, the counts and the four leaves.
[The Fields and Admissible Terms of the Free Layer](../articles_physics/the-fields-and-admissible-terms-of-the-free-layer.html).
The roster and the $49\to29$ ledger.
[The Zero Coefficient: Why the Free Layer Has No Beta Function](../articles_physics/the-zero-coefficient-why-the-free-layer-has-no-beta-function.html).
$\beta=0$, and the exactness the corner articles price.
[The Free Regulator: The Vacuum Energy and the Casimir Difference](../articles_physics/the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html).
The one observable place where corner 1 is visible.
