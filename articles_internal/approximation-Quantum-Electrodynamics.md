# The Approximations of Quantum Electrodynamics

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Internal working note. No menu links it and no sitemap lists it. Companion to *The Approximations of the Standard
Model* and *The Approximations of the Primordial Phase*, which do the same job on the 49-row display and above
$M_{\mathrm{VR}}$.

The subject is *Biquaternion Universe Quantum Electrodynamics* and nothing else. The Lagrangian is fixed once:
$-\tfrac14F_{\mu\nu}F_{\mu\nu}+\sum_f\bar\psi_f(i\mathbf{g}_{\mu} D_\mu-m_f)\psi_f$, plus the optional charged scalar
line, with $D_\mu=\partial_\mu+ieA_\mu Q_f$, one abelian group and one charge. A limit counts here only if it can be
taken inside that expression. Anything that changes the group, the carriers or the charge is on the other axis and is
not a corner of this note.

The Standard Model's note counts six coordinates and seven corners. Two coordinates die in the restriction to this
Lagrangian: $1/N$ because $N=1$, and $\alpha_s$ because there is one coupling. What remains is four coordinates and
five corners, and the fifth is the composite. Four of the five print a remainder. The fifth prints an exact
kinematical coefficient and, beside it, the fourth power of corner 2's remainder.

**A note on size.** Thirty-two articles, not seventy-three. An approximation article earns its place only if it states
one of five things: a term that exists only at the corner; an exact number only the corner supplies; a
non-commutation; a failure that marks where the corner stops; or an attribution that books a known number to one
coordinate rather than another. A restatement of a general article fails all five, and the corpus already owns the
general articles: $8\pi r_e^2/3$, the Liénard–Wiechert field, the ALD runaway, the Coulomb and image-charge
solutions, geometric optics, the Euler–Heisenberg coefficient and birefringence are all written. §3 lists what is
already on the shelf, and each corner below is what remains once it is subtracted.

**The slugs are registered.** Every row below carries the slug the article will occupy, and the same thirty-two
slugs are written into `physics.md` under this category's `### Approximations`, as anchors with the same titles and
the same claims. The two files are checked title by title, so a row here and an anchor there are the same article
and one edit keeps them so.

## 1. Cases, approximations, and the two axes that are not corners

The dimensional separation of the two companion notes holds unchanged.

A **case** assigns a value to a coefficient. Set to zero, it deletes the row it owns, and what remains is exactly a
smaller Lagrangian: no remainder, no error bar. This Lagrangian has four cases worth naming. $m_f=0$ deletes a mass
term and makes the chiral current conserved. $Q_f=0$ removes a fermion from the covariant derivative, the current and
the vertex. Dropping the scalar line deletes three terms and the seagull vertex. $m_0=0$ leaves a conformally coupled
scalar with no mass term. Each is exact, and none is an approximation.

An **approximation** is a limit in a ratio: the content is held, one ratio goes to an endpoint, and the error is the
first neglected term. All five corners below are written at endpoint zero.

**The two axes that reach this category are not corners.** The projection onto $\mathrm{U}(1)_{\mathrm{em}}$ followed
by the decoupling of $W$ and $Z$ is how the category is obtained from the display; it moves the parameter count and
it is a specialisation. De-gauging to the free layer is the other specialisation. Neither is a limit of this
Lagrangian, and the inequality $e\le\min(g,g_{\mathrm Y})$ is why: no coupling limit reaches a photon that anything
couples to. A note that counted either as a corner would double-count the origin as a limit.

**One consequence, stated once.** Because the Lagrangian is fixed, every corner's article must name the *term it
deletes or corrects inside this density*. A sentence of the form "the sector becomes effective" without that name is
not a statement about this note's subject.

## 2. Four coordinates, five corners

| # | coordinate | small when | what vanishes with it | this Lagrangian's value |
|---|---|---|---|---|
| 1 | $\varepsilon_{\mathrm{cls}}$ | the loop is off | vacuum polarisation, the vertex correction, the running, the anomaly, every width | $2\alpha_u=2.32\times10^{-3}$ |
| 2 | $v$, or $p^2/m^2$ | the fermion is slow | pairs, antiparticles, the small component; the positron into coefficients | $(2\pi Z\alpha_u)^2=5.3\times10^{-5}$ |
| 3 | $\varepsilon_{\mathrm{ad}}=\lambda_m/(2\pi L)$ | the wavelength is short | interference, the wave-optical correction; the amplitude's second derivative | $2\pi Z\alpha_u=7.3\times10^{-3}$ |
| 4 | $p/\Lambda$ | the momentum is low | every operator above dimension four | $(p/m_e)^4$, with $\Lambda=m_e$ named |

**Why four and not six.** $N=1$ makes $1/N$ the number one, and a ratio at one is the diagnostic of a void, not a
corner. There is no second coupling, so no coupling ratio and no strong-coupling corner with a content: the abelian
group has $\pi_3(\mathrm{U}(1))=0$, so no winding sector, no instanton weight and no confinement.

**Five corners from four coordinates, and the fifth is the composite.** Corners 2 and 3 both move the velocity
coordinate, and corner 3 moves it after the loop coordinate. The order is the content.

| # | corner | coordinates moved | endpoint | the number it prints |
|---|---|---|---|---|
| 1 | classical limit | $\varepsilon_{\mathrm{cls}}\to0$ | 0 | $2\alpha_u=2.32\times10^{-3}$, a remainder |
| 2 | non-relativistic QED | $v\to0$ | 0 | $(2\pi Z\alpha_u)^2=5.3\times10^{-5}$, a remainder |
| 3 | classical non-relativistic | $\varepsilon_{\mathrm{cls}}\to0$ then $v\to0$ | $(0,0)$ | the exact $\tfrac12$, plus $(2\pi Z\alpha_u)^4=2.8\times10^{-9}$ |
| 4 | short wavelength | $\varepsilon_{\mathrm{ad}}\to0$ | 0 | $2\pi Z\alpha_u=7.3\times10^{-3}$, a remainder |
| 5 | low energy | $p/\Lambda\to0$ | 0 | $(p/m_e)^4$, the one bar with a named cut |

**The sign of the first error.** $\beta(2\pi\alpha_u)=\frac{2}{3\pi}\sum_fQ_f^2(2\pi\alpha_u)^2$ is positive, so $2\pi\alpha_u$ grows
with the scale and the classical limit's remainder grows with it: $2.32\times10^{-3}$ at $m_e$,
$2.49\times10^{-3}$ at $M_Z$. The primordial phase's corner runs the other way. Same coordinate, opposite sign of
the remainder, and the reason is the sign of $b$.

## 3. What the shelf already holds

Five origin articles sit in `articles_internal/archives/Approximations/`, one per corner, off the menu. They are the
corner placed in the lattice: the coordinate, the arrow, the remainder, the refusal. **They are not to be rewritten.**
Each corner below begins one step later, and no article in this note repeats what these five establish.

| corner | archived article | what it already establishes |
|---|---|---|
| 1 | *Classical Relativity: The Corner with No Quanta* | $\varepsilon_{\mathrm{cls}}\to0$ on this density; what a classical field equation is; the remainder $2\alpha_u$ |
| 2 | *Quantum Non-Relativistic: $v\to0$ Alone, and the Terms That Survive* | the NRQED Lagrangian written out; the positron integrated out; $c_F$ and $c_D$ at order $1/m$ |
| 3 | *Classical Non-Relativistic: $\varepsilon_{\mathrm{cls}}\to0$ First, Then $v\to0$* | the order's content; the Thomas half derived; the naive coefficient's factor two |
| 4 | *WKB and Eikonal: The Adiabatic Corner and the Spin That Precesses* | the phase, the trajectory, the BMT spin along it |
| 5 | *Local and Low Energy: The Derivative Cut and the Fermi Theory* | the derivative cut as a truncation; the shape of the remainder |

Three further archived articles fix the machinery and are cited rather than repeated: *The Approximation Lattice*,
*The Coordinates of an Approximation* and *The Discipline of a Limit*.

**The subtraction.** What the five leave open is the arithmetic: which term is deleted, at what size, tested by which
measurement, and where the corner's own error bar stops it. That is the whole of what follows — and it is why corner 2
carries nine articles and corner 3 five: the loop survives in one and not in the other.

## 4. Corner 1: the classical limit, $\varepsilon_{\mathrm{cls}}\to0$ — seven articles

Every term of the density survives, because the density has no loop-induced term. What the corner removes is the
correction to each coefficient. Seven articles, each priced.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *The Direction the Remainder Grows: $2\alpha_u$ at the Electron Mass and at $M_Z$* | `the-direction-the-remainder-grows-alpha-over-pi-at-the-electron-mass-and-at-m-z` | $2.32\times10^{-3}\to2.49\times10^{-3}$ across five decades of scale, growing because $b>0$; the primordial corner's remainder shrinks toward the UV and this one's grows, so “the classical limit” means opposite things on the two sides of $M_{\mathrm{VR}}$ |
| Fields, Representations and Admissible Terms | *The Four-Component Spinor Without Pair Production: What $\varepsilon_{\mathrm{cls}}\to0$ Keeps and What It Only Deletes* | `the-four-component-spinor-without-pair-production-what-the-classical-cut-keeps-and-what-it-only-deletes` | the negative-energy solutions are kept and their production is deleted, which is the difference from corner 2, where the states themselves go; the corner is not the Dirac theory with the loop off, it is the Dirac theory with no pair channel |
| The Density and the Action from the Force | *The Deleted $F^4$ Tower: Euler–Heisenberg as the Only Piece the Classical Limit Removes* | `the-deleted-f-four-tower-euler-heisenberg-as-the-only-piece-the-classical-limit-removes` | the corner's sole deletion is loop-induced, of size $(2\pi\alpha_u)^2(F/F_{\mathrm c})^4$; at one tesla the deleted piece is $10^{-48}$ of the Maxwell term, so the corner is exact for every field a laboratory has made |
| The One-Loop Coefficient | *The Empty Coefficients: No Beta, No Anomaly and a Charge That Does Not Run* | `the-empty-coefficients-no-beta-no-anomaly-and-a-charge-that-does-not-run` | three slots hold zero, and their emptiness is the corner's fingerprint: the $\beta$ slot, the anomaly's, the width's; $e$ is the Lagrangian's $e$ at every scale, which is why the corner needs no renormalisation group |
| From the Fluid Equations to the Thermodynamic Equations | *The Rayleigh–Jeans Failure: Equipartition, Unbounded Modes and the Photon Gas the Corner Cannot Have* | `the-rayleigh-jeans-failure-equipartition-unbounded-modes-and-the-photon-gas-the-corner-cannot-have` | $u=8\pi\nu^2kT$ integrated over all $\nu$ diverges; the corner's thermodynamics fails by a mechanism and not by a correction, and the mechanism locates $h$ in the mode count rather than in the dynamics |
| The Force on a Trajectory from the Guidance Equation | *Radiation Reaction Without $h$: The Runaway and Pre-Acceleration the Quantisation Does Not Cure* | `radiation-reaction-without-h-the-runaway-and-pre-acceleration-the-quantisation-does-not-cure` | the ALD pathology is $\mathcal O(e^2)$ and survives $\varepsilon_{\mathrm{cls}}\to0$ *and* survives the return of $h$; the cure is the extended charge, not the quantum, which is the sharpest statement the corpus can make about the difference between quantisation and regularisation |
| Neighbouring Objects, Deformations and Branches Not Taken | *The Classical Electron Radius and the Compton Wavelength: Two Lengths the Corner Cannot Reconcile* | `the-classical-electron-radius-and-the-compton-wavelength-two-lengths-the-corner-cannot-reconcile` | $r_e=6.9557\times10^{19}$ is the corner's only length and $\lambda_{m_e}/(2\pi)=9.5276\times10^{21}$ the one it cannot build; their ratio is $2\pi\alpha_u$, so the corner's missing length and its remainder are the same number |

**What this corner no longer needs.** *The Chain*, *The Regulator and the Subtraction* and *The Diagram and the Cross
Section* are covered by the archived origin: the corner has one propagator and one divergence, and both are stated
there. The promotion is one paragraph in *The Promotion of the Coupled Maxwell–Dirac System*: the Peierls bracket
survives and the commutator has no classical image. The four-term list and the stationary phase are in *The Complete
Action*, and Thomson's $8\pi r_e^2/3$ is in *The Tree Amplitudes of QED*.

## 5. Corner 2: non-relativistic QED, $v\to0$ — nine articles

The only corner where the loop survives, and therefore the only one whose numbers the corpus does not already hold:
there is no Lamb-shift article, no fine-structure article, no positronium article and no proton-radius article
anywhere in the shelf.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Fields, Representations and Admissible Terms | *Four Coefficients at the Electron Mass: $c_F$, $c_D$, $c_S$ and the Contact Term* | `four-coefficients-at-the-electron-mass-c-f-c-d-c-s-and-the-contact-term` | the table with its values, $c_F=1+2\alpha_u$, and the remainder $(2\pi Z\alpha_u)^2$; the corner's content *is* these four numbers, and no other corner has a coefficient that is a measured quantity |
| The Density and the Action from the Force | *The Positron Returned as a Coefficient: What the Antiparticle Costs When It Is Integrated Out* | `the-positron-returned-as-a-coefficient-what-the-antiparticle-costs-when-it-is-integrated-out` | the pair is deleted and its trace survives in $c_F$'s $2\alpha_u$ and in the contact term; the corner buys a two-component field at the price of a coefficient only a loop could have produced – the commerce corner 3 cannot make |
| The Density and the Action from the Force | *Three Orders of One Expansion: Darwin, Spin–Orbit and the Magnetic Moment* | `three-orders-of-one-expansion-darwin-spin-orbit-and-the-magnetic-moment` | $\mathbf p^4/8m^3$, $\nabla\!\cdot\!\mathbf E$ and $\boldsymbol\sigma\!\cdot\!\mathbf B$ are one series in three orders, each tested by a different measurement – fine structure, the Lamb shift and $a_e$; the article separates what one experiment can and cannot fix |
| The Applications | *The Lamb Shift in Three Terms: Uehling $-1.9981\times10^{38}$, Vertex $+7.5262\times10^{39}$ and the Sign of the Total* | `the-lamb-shift-in-three-terms-uehling-minus-three-point-six-four-eight-seven-times-ten-to-the-minus-thirty-six-vertex-plus-one-point-three-seven-four-four-times-ten-to-the-minus-thirty-four-and-the-sign-of-the-total` | the total is $+7.6964\times10^{39}$ and its sign is the vertex's; the vacuum polarisation screens and the vertex anti-screens at the same order, which is the one place in QED where the sign of a correction had to be measured rather than guessed |
| The One-Loop Coefficient | *The Lamb Log: $2\pi\alpha_u\log(m/\Delta E)$, the Scaling $(2\pi Z\alpha_u)^5$ and the Beta Inherited Unchanged* | `the-lamb-log-the-scaling-z-alpha-to-the-fifth-and-the-beta-inherited-unchanged` | the corner's one-loop number runs with $b=\frac{2}{3\pi}\sum Q^2$, the coefficient the relativistic theory has; the reduction changes the log's argument and not the log's slope |
| The Gauge Promotion, the Anomaly and the Axioms | *The Anomaly the Corner Cannot Compute: A Triangle That Needs the Deleted Antiparticle* | `the-anomaly-the-corner-cannot-compute-a-triangle-that-needs-the-deleted-antiparticle` | the corner can carry the anomaly coefficient and cannot produce it; the triangle's fermion line is closed by the antiparticle the corner integrated out, so the corner *matches* $a_e$'s $\alpha_u$ from below and derives none of it |
| Neighbouring Objects, Deformations and Branches Not Taken | *Positronium: The Bound State of the Pair the Corner Integrated Out* | `positronium-the-bound-state-of-the-pair-the-corner-integrated-out` | $2.222\times10^{-28}$ of binding between a particle and the antiparticle the corner deleted; the corner's error on such a state is not $(2\pi Z\alpha_u)^2$ but of order one, the sharpest statement of the corner's boundary |
| Neighbouring Objects, Deformations and Branches Not Taken | *The Proton Radius: A Length the Corner Cannot Supply and the Precision It Caps* | `the-proton-radius-a-length-the-corner-cannot-supply-and-the-precision-it-caps` | $2.0734\times10^{19}$ enters every bound-state number and is not in this Lagrangian; the article books the corner's stated precision to a hadronic input and shows where the $(2\pi Z\alpha_u)^2$ bar is not the limiting error |
| The Effective Theory | *The Cutoff at $m_e$: The Positron Threshold as the Corner's Own Error Bar* | `the-cutoff-at-m-e-the-positron-threshold-as-the-corners-own-error-bar` | the expansion's cutoff is the mass it integrated out, so the corner's error is its own coordinate and no new scale enters; the contact divergences are absorbed by the matching at $m_e$ and add no counterterm |

**What this corner no longer needs.** Hydrogen at $(2\pi Z\alpha_u)^2$ is *The Hydrogen Atom in Biquaternionic Form: The
Non-Relativistic Case*; the Foldy–Wouthuysen transformation is *The Lagrangian and the Pauli Equation*; Stern–Gerlach,
Landau levels, Compton at order $1/m$ and the fixed-$N$ Fock space are written.

## 6. Corner 3: the composite, $\varepsilon_{\mathrm{cls}}\to0$ then $v\to0$ — five articles

The archived origin derives the Thomas half and the factor two. What it does not do is price the two collapses on this
Lagrangian, and that is where the corner is still productive: it is the only corner whose deletions are *exact*, so
its ledger is arithmetic rather than expansion.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *The Ledger of Two Collapses: Which Two of the Four Terms Survive* | `the-ledger-of-two-collapses-which-two-of-the-four-terms-survive` | $\tfrac12(\nabla A_0)^2+\tfrac12(\nabla\times\mathbf A)^2$ loses its magnetic half to the velocity cut and its magnetic *dynamics* to the loop cut; the two losses are at different orders and the ledger says which is which – a distinction no other corner can draw, because elsewhere a deletion is either exact or approximate and never both |
| The Density and the Action from the Force | *The Darwin Lagrangian: The Exact $1$ Current–Current Term and Its $(2\pi Z\alpha_u)^2$ Error* | `the-darwin-lagrangian-the-exact-inverse-c-squared-current-current-term-and-its-z-alpha-squared-error` | the $1$ interaction is exact at its order and *is* the classical face of the Darwin term in corner 2's tower; the two corners reach the same operator by two routes, and this is where the corpus can show it |
| The Field Equation | *Ampère Without Maxwell's Addition: Infinite Signal Speed and the Equation It Changes* | `ampere-without-maxwells-addition-infinite-signal-speed-and-the-equation-it-changes` | the corner keeps $\nabla\times\mathbf B=\mu_0\mathbf j$ and drops $\partial\mathbf E/\partial t$; the consequence is that the corner's electrodynamics has no light and no retardation, so its field is a force law and not a field – the one place in the corpus where a deletion removes a *degree of freedom* rather than a term |
| From the Element to the Fluid Equations | *The Plasma Frequency: The Corner's One Collective Mode and the Radiation It Cannot Have* | `the-plasma-frequency-the-corners-one-collective-mode-and-the-radiation-it-cannot-have` | $\omega_p=\sqrt{ne^2/\epsilon_0m}$ is the corner's only oscillation and it cannot decay, because the corner deleted the mode it would decay into; the undamped plasmon is a signature of the corner and not of a plasma |
| From the Fluid Equations to the Thermodynamic Equations | *Debye Screening: $\lambda_D$ and Where $h$ Re-enters a Classical Length* | `debye-screening-the-debye-length-and-where-h-re-enters-a-classical-length` | $\lambda_D=\sqrt{\epsilon_0kT/ne^2}$ is built from $k$ and $e$ and not from $h$, so the corner's one thermodynamic length is fully classical; the article shows where $h$ returns – the degeneracy pressure at high density – and why the corner's thermodynamics stops at the ideal gas |

**What this corner no longer needs.** Electrostatics, Poisson, the image charge, capacitance, Biot–Savart and the
Coulomb problem's $\mathrm{SO}(4)$ are the particular-cases shelf and the head article of *Biquaternion Universe Non
Relativistic Non Quantum Approximation*, which states the double cut, the order and the three error bars.

## 7. Corner 4: the short-wavelength limit, $\varepsilon_{\mathrm{ad}}\to0$ — five articles

The archived origin states the phase, the trajectory and the precessing spin. What it does not do is separate the two
ratios, and that separation is the corner's content in QED: the photon's length and the electron's are different
numbers, and only the electron's is $2\pi Z\alpha_u$.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *Two Ratios That Are Not One: $\lambda/L$ for the Photon and $\lambda_m/(2\pi L)=2\pi Z\alpha_u$ for the Electron* | `two-ratios-that-are-not-one-the-wavelength-ratio-of-the-photon-and-the-compton-wavelength-of-the-electron` | the corner's coordinate is $\varepsilon_{\mathrm{ad}}$, but the photon's is $\lambda/L$ and the electron's is $\lambda_m/(2\pi L)$; in hydrogen the second is $7.3\times10^{-3}$ and the first is not, and no other category can state the difference because no other has a massive carrier and a massless one in the same density |
| The Solutions | *The Coulomb Phase Exact in $2\pi Z\alpha_u$: The Eikonal That Reproduces Rutherford* | `the-coulomb-phase-exact-in-z-alpha-the-eikonal-that-reproduces-rutherford` | $\chi=-2\eta\ln b$ with $\eta=2\pi Z\alpha_u/v$ gives the exact Coulomb cross section at every $2\pi Z\alpha_u$, so the corner's expansion in $\varepsilon_{\mathrm{ad}}$ is exact in the coupling; that accident belongs to $1/r$ alone, and the article says what fails when the potential is not Coulombic |
| The Chain | *The Ladder and the Cancelling Log: The Eikonal as Exponentiated Exchange* | `the-ladder-and-the-cancelling-log-the-eikonal-as-exponentiated-exchange` | the eikonal is the sum of ladder exchanges in the impact-parameter representation, and its infrared log cancels between the real and the virtual contributions; the corner carries its own exponentiation, which no finite-order diagram article can show |
| The Force on a Trajectory from the Guidance Equation | *The Spin Along the Ray: BMT and the Coincidence $\varepsilon_{\mathrm{ad}}=v$ on a Massive Carrier* | `the-spin-along-the-ray-bmt-and-the-coincidence-of-the-two-ratios-on-a-massive-carrier` | on a massive carrier the short-wavelength ratio and the velocity ratio are the same number, which is why the primordial note's spin refusal becomes usable here; the coincidence is the bridge between the two notes and exists in no other corner |
| The One-Loop Coefficient | *Bloch–Nordsieck at One Loop: The Double Log the Corner Produces* | `bloch-nordsieck-at-one-loop-the-double-log-the-corner-produces` | the soft double log $-2\alpha_u\ln^2$ falls out of the eikonal at one loop without a diagram being drawn, which is the corner's own route to a loop coefficient and the reason its exponentiation is not an assumption |

**What this corner no longer needs.** Geometric optics, the ray equation, amplitude transport, the optical metric,
rays as streamlines and the semiclassical density of states are written — the last appears in *The Electrodynamic
Thermodynamics*, which produces Stefan–Boltzmann from the same mode count.

## 8. Corner 5: the low-energy limit, $p/\Lambda\to0$ — six articles

The archived origin states the cut. What it does not do is name the scale, and naming it is the corner's whole
advantage: $\Lambda=m_e$ is a parameter of this Lagrangian, so the remainder is a number and not a symbol.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *$\Lambda=m_e$ Against the Projection's $M_W$: Two Cuts That Must Not Be Confused* | `lambda-equals-the-electron-mass-against-the-projections-m-w-two-cuts-that-must-not-be-confused` | the category has two cuts and only one is a corner; the projection's decoupling at $M_W$ is how the density was reached, the electron's threshold is where its tower is truncated, and conflating them books the same number twice – the error this article exists to prevent |
| The Promotion | *The Two Cuts' Order: $p/\Lambda$ Before $1/(2\pi)$ and the Anomaly It Buys* | `the-two-cuts-order-the-derivative-cut-before-epsilon-and-the-anomaly-it-buys` | cutting the tower first gives $a_e=\alpha_u$; sending $\varepsilon_{\mathrm{cls}}\to0$ first gives zero and no anomaly to return to; the difference between the two answers is the whole anomalous moment |
| The Chain | *Matching the Electron Out: The Wilson Coefficients at $1/m$* | `matching-the-electron-out-the-wilson-coefficients-at-inverse-m` | the matching produces two coefficient sets, $2(2\pi\alpha_u)^2/45m_e^4$ and the four-fermion one, and the article states which diagrams feed which; the corner's chain is one step long, which is why its coefficient is exact |
| The Diagram and the Cross Section | *The Box Behind the Four-Photon Vertex: Six Diagrams Contracted to One* | `the-box-behind-the-four-photon-vertex-six-diagrams-contracted-to-one` | the dimension-eight vertex *is* the one-loop box with the electron line shrunk to a point; the article shows the contraction and why the contact term has no imaginary part below the pair threshold |
| The Effective Theory | *Dimension Six: Four-Fermion Operators Allowed, $F^3$ Forbidden* | `dimension-six-four-fermion-operators-allowed-f-cubed-forbidden` | the abelian selection rule admits $(\bar\psi\psi)^2/m^2$ and forbids $\operatorname{tr}F^3$; the corner's truncation deletes operators that *exist*, which is a different statement from a symmetry forbidding them, and the article keeps the two apart |
| From the Fluid Equations to the Thermodynamic Equations | *The Photon Gas at Dimension Eight: $(2\pi\alpha_u)^2(T/m_e)^4$ and the Casimir Coefficient* | `the-photon-gas-at-dimension-eight-alpha-squared-t-over-m-e-to-the-fourth-and-the-casimir-coefficient` | Stefan–Boltzmann acquires a relative correction of order $(2\pi\alpha_u)^2(T/m_e)^4$, and the Casimir free energy is the same coefficient at $T\to0$; the corner's thermodynamics is the free photon gas plus one number, and that number is the corner's |

**What this corner no longer needs.** The four-term list, the EH coefficient, birefringence, light-by-light, the
Casimir effect and the vacuum-as-medium are *The Electrodynamic Effective Theory: Euler–Heisenberg, the Derivative
Cut and the Media Background*, one article covering all six.

## 9. What the five refuse, and why

**$1/N\to0$.** $\mathrm{U}(1)$ has $N=1$. The ratio is one, and one is the diagnostic of a void. No QED article may
quote $1/N$ as an error.

**$1/(2\pi\alpha_u)\to0$.** There is no non-perturbative sector to reach. $\pi_3(\mathrm{U}(1))=0$, so no winding, no
instanton weight, no monopole and no confinement. The endpoint exists and it is a breakdown: the one-loop pole sits
at $4.9014\times10^{70}$ with the three charged leptons, seventy-one orders above the Planck mass, so gravity closes
the theory long before the corner is reached.

**A mass ratio, $m_e/m_\mu\to0$.** Sending a parameter to zero deletes the row it owns. That is a case, and it is
exact.

**The chiral limit $m_f\to0$.** A case: the mass term is deleted, the chiral current becomes conserved, and the
anomaly's coefficient does not move.

**The pair-free truncation.** Dropping the positron is not a limit. It is corner 2's integration-out, and the cost is
the four coefficients.

**Heavy-flavour limits.** No confined quark, so no HQET corner and no $1/m_Q$ expansion. The heavy carriers here are
$W$, $Z$ and the top, and they are not in this density.

**$v\to0$ on a population.** The bath is photons, which move at the light speed at every temperature. The ratio points the wrong
way, as above $M_{\mathrm{VR}}$.

**The sudden corner, $\varepsilon_{\mathrm{ad}}\to\infty$.** The complement of corner 4: a formula and no licensed background.

## 10. Master table

| # | corner | coordinate | endpoint | deleted or corrected | the number | articles |
|---|---|---|---|---|---|---|
| 1 | classical limit | $\varepsilon_{\mathrm{cls}}$ | 0 | every loop correction; the $F^4$ tower | $2\alpha_u=2.32\times10^{-3}$ | 7 |
| 2 | non-relativistic QED | $v$ | 0 | the small component, the pair; the positron into four coefficients | $(2\pi Z\alpha_u)^2=5.3\times10^{-5}$ | 9 |
| 3 | classical non-relativistic | $1/(2\pi)$ then $v$ | $(0,0)$ | radiation, induction, the dynamical magnetic field | $\tfrac12$ exact, $(2\pi Z\alpha_u)^4=2.8\times10^{-9}$ | 5 |
| 4 | short wavelength | $\varepsilon_{\mathrm{ad}}$ | 0 | interference and the amplitude's second derivative | $2\pi Z\alpha_u=7.3\times10^{-3}$ | 5 |
| 5 | low energy | $p/\Lambda$ | 0 | every operator above dimension four | $(p/m_e)^4$, $\Lambda$ named | 6 |

Thirty-two articles against the seventy-three of the first draft. The forty-one dropped were duplicates of written
articles or of one another, and §3 to §8 name the article that already holds each claim.

## 11. Against the two companion notes

| | primordial phase | Standard Model | this Lagrangian |
|---|---|---|---|
| coordinates | 5 limits, no composite | 6 | 4 |
| corners | 5, or 9 with additions | 7 | 5, one composite |
| named scales inside the Lagrangian | 1 | 2 | 1 ($m_e$) |
| printed remainders | 1 bar, 1 bound | 4 bars, 3 independent | 5 bars, 4 independent |
| refused by a count | many | 12 | 7 named in §9 |

**The one line that carries the difference.** The Standard Model's list has seven entries because it has six
coordinates; this list has five because the group is abelian and there is one coupling.

**And the one place this note is richer.** Its cut is named. $\Lambda=m_e$ is a parameter of the Lagrangian, so the
low-energy corner's remainder is $(p/m_e)^4$ and not a symbol.

## 12. What this note does not claim

It does not claim the five corners exhaust the approximations of the category: §1's cases are exact moves with no bar.

It does not claim the articles are written. §4 to §8 are a plan, thirty-two rows, one claim each.

It does not claim the numbers are new. $2\pi\alpha_u$, $r_e$, $\sigma_T$, $B_{\mathrm c}$, $m_e$ and the Lamb shift's three
terms are the corpus's own, quoted so that each row's remainder is fixed before the row is written.

It does not claim the Landau-pole figure is a prediction. It is content-dependent — $3.2676\times10^{257}$ for one charged
species, $3.2676\times10^{70}$ for the three leptons — and both are quoted only to place the endpoint beyond the Planck
mass.

## Notation

A **coordinate** is one of four expansion ratios, each a process quantity over a theory quantity. A **corner** is a
region of the four-dimensional lattice. A **case** assigns a value to a coefficient and deletes the row it owns when
the value is zero. $\mathcal L_{\mathrm{em}}$ is the fixed density. $2\pi Z\alpha_u=7.3\times10^{-3}$ is the bound-state
velocity ratio in hydrogen. $B_{\mathrm c}=m^2/e=5.1\times10^{-44}$ in Planck field units (the SI value $4.4\times10^{9}\,\mathrm{T}$ is quoted for comparison). The **other axis** is the projection onto
$\mathrm{U}(1)_{\mathrm{em}}$, the decoupling at $M_W$ and the de-gauging to the free layer.

## Further reading

[The Approximations of the Standard Model](approximations-of-the-standard-model.html). The seven corners of the
49-row display, of which this note's five survive the restriction to one abelian group.
[The Approximations of the Primordial Phase](approximations-of-the-primordial-phase.html). The same job above
$M_{\mathrm{VR}}$, where the corner that fails is $v\to0$.
[The Approximation Lattice](Archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html).
The six coordinates and why the limits do not commute.
[The Electromagnetic Projection](../articles_physics/the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html).
The two axes, and $e\le\min(g,g_{\mathrm Y})$.
[The Density and the Action of Electrodynamics](../articles_physics/the-density-and-the-action-of-electrodynamics.html).
The fixed Lagrangian every corner acts on.
[The Electrodynamic Effective Theory](../articles_physics/the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html).
Corner 5's number, its birefringence and its critical field.
