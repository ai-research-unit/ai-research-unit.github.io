# The Approximations of Quantum Chromodynamics

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Internal working note. No menu links it and no sitemap lists it. Companion to *The Approximations of the Standard
Model*, *The Approximations of the Primordial Phase* and *The Approximations of Quantum Electrodynamics*.

The subject is *Biquaternion Universe Quantum Chromodynamics* and nothing else. The Lagrangian is fixed once:

$$-\tfrac14G_{a,\mu\nu}G_{a,\mu\nu}+\sum_{f=1}^{6}\bar q_f(i\mathbf{g}_{\mu} D_\mu-m_f)q_f+\theta\,\frac{g_s^2}{32\pi^2}G_{a,\mu\nu}\tilde G_{a,\mu\nu}$$

with $D_\mu=\partial_\mu+ig_sA_{a,\mu} T_{a}$, one simple group of rank two, the triplet and the octet imported, six
flavours and one angle. Eight parameters: $g_s$, $\theta$ and six masses. $C_A=3$, $C_F=\tfrac43$, $T_R=\tfrac12$,
$N_c=3$.

The question this note answers is narrower than the QED note's, because it was asked first: **of the seven corners
and the twelve refusals that the Standard Model's note established, which still mean anything when the display is cut
down to its colour sector?** Nine of the twelve refusals survive, three fall for want of content, six of the seven
corners survive, and one of the six loses its independence. The count goes from seven corners on six coordinates to
six corners on five, and the coordinate that is lost is the decoupling limit — the only one the Standard Model could
not value. That trade is the note's subject.

**A note on size.** Thirty-four articles, in six groups, one per corner. None is a restatement of the twenty
category articles that exist; §5 lists them and says what each already holds. An article earns its place by one of
five tests: a term that exists only at the corner, a number only the corner supplies, a non-commutation or a lost
independence, a failure that marks where the corner stops, or an attribution that books a number to one coordinate
rather than another.

## 1. Cases, approximations, and the two axes that are not corners

The dimensional separation of the companion notes holds unchanged.

A **case** assigns a value to a coefficient. Set to zero, it deletes the row it owns, and what remains is exactly a
smaller density: no remainder, no error bar.

The category's own ledger names nine, and the mapping is short because a case and a corner are often one number read
twice: a corner's error is the case's deletion seen at one loop.

| the corpus's case | what it does | where it stands here |
|---|---|---|
| pure Yang–Mills, $N_f=0$ | deletes the six quark rows | a case; $b_0=11$ exactly |
| quenched | sets the fermion determinant to one; valence quarks kept | a case, and corner 1's error read at one loop: $-\tfrac23N_f$ of $b_0$ |
| chiral, $m_f\to0$ | deletes the mass rows | a case; its corners belong to the chiral effective theory, refused in §12 |
| heavy quark, $m_Q\to\infty$ | deletes the $1/m_Q$ terms | a case; its corners belong to NRQCD and HQET, refused in §12 |
| lattice at finite $a$ | a regulator, not a deletion | not a case of this density: the origin is the lattice Lagrangian, and §3 refuses its continuum limit |
| strong-coupling corner | $g_s$ large | corner 6 here; §15 records the disagreement with the ledger |
| $N_f\ge17$ | flips the sign of $b_0$ | a boundary marker, not a physical case |
| $\theta=0$ | deletes the winding weight | a case, exact to within $10^{-10}$ |
| de-gauging, $g_s\to0$ | deletes the gauge field | a case; the free layer |

Four more entries stand on the ledger's second axis — a finite spacing, the $\theta$ family, finite $T$, finite
$\mu_B$ — and a background is a state of this theory rather than a cut of it. Nothing below is one of the nine, and
nothing below is one of the four: the six corners are a third axis, and §4 says what it has that the other two do
not.

An **approximation** is a limit in a ratio: the content is held, one ratio goes to an endpoint, and the error is the
first neglected term. All six corners below are written at endpoint zero.

The classical corner is the vanishing of the action in units of the quantum, and it is written as a ratio:

$$
\varepsilon_{\mathrm{cls}}\equiv\frac{1}{2\pi S}=\frac{1}{\theta}\to0 .
$$

The short-wavelength corner is a second ratio and takes a second subscript:

$$
\varepsilon_{\mathrm{ad}}\equiv\frac{\lambda}{2\pi L}\to0 .
$$

On a free solution the two numbers agree, because the action over a length $L$ is $pL$ and $\lambda/(2\pi L)$ is the same product read the other way; the ratios stay two. Corner 1 deletes the quantum and is $\varepsilon_{\mathrm{cls}}$; corner 4 shorts the wavelength against the amplitude's length and is $\varepsilon_{\mathrm{ad}}$. They take different values here because the contexts differ and not because the parameters do.

**The two axes that reach this category are not corners.** The strong projection from the nineteen-parameter display,
the decoupling of $W$, $Z$, $h$ and the leptons, and the transcription into the algebra are how the category is
obtained: they move the count nineteen to eight and they are specialisations. The colour wall — the compact algebra's
real dimension four against $\mathfrak{su}(3)$'s eight, and the even module dimension against the triplet's three —
is stated in the category's first article and is not touched here. A note that counted the projection as a corner
would double-count the origin as a limit.

**One consequence, stated once.** Because the density is fixed, every corner's article must name the *term it deletes
or corrects inside this density*. A sentence of the form "the theory becomes non-perturbative" without that name is
not a statement about this note's subject.

## 2. The audit: the seven corners of the Standard Model, tested here

The Standard Model's note counts six coordinates and seven corners. Here is each one asked whether it is still a
corner of *this* density, and what it costs.

| # | Standard Model corner | coordinate | verdict here | why |
|---|---|---|---|---|
| 1 | classical limit | $\varepsilon_{\mathrm{cls}}\to0$ | **survives, and becomes the corpus's worst** | $\alpha_s/\pi=3.75\times10^{-2}$ against QED's $2.32\times10^{-3}$, a factor $16.2$; and the series is asymptotic, so the first neglected term is not a bound |
| 2 | non-relativistic limit | $v\to0$ | **survives on two of six flavours** | $v^2\approx0.25$ for charm and $0.1$ for bottom; the top decays before it binds; and $v\sim\alpha_s$, so the coordinate is not independent |
| 3 | classical non-relativistic | $\varepsilon_{\mathrm{cls}}$ then $v$ | **survives and gains** | the survivor is a colour vector that precesses (Wong), which no abelian composite can hold |
| 4 | short-wavelength limit | $\varepsilon_{\mathrm{ad}}\to0$ | **survives, re-valued** | there is no $Z$ in this density, so the value cannot be $2\pi Z\alpha_u$: the remainder is $\alpha_s\ln(1/x)$ |
| 5 | decoupling limit | $p/\Lambda\to0$ | **loses its independence** | $\Lambda$ is computed from $\alpha_s$, so $p/\Lambda\to0$ and $1/\alpha_s\to0$ are one move; the tower's content moves to the matching at $m_Q$, which is refused as a parameter limit |
| 6 | mean-field limit | $1/N\to0$ | **survives, with a job** | planar dominance, OZI, meson narrowness, baryon mass $\mathcal O(N)$ — the corner explains structure rather than truncating a series |
| 7 | strong-coupling limit | $1/\alpha_s\to0$ | **survives, and stops being empty** | in QED $\pi_3(\mathrm{U}(1))=0$ and the corner is empty; here it is where every hadron lives |

**Six of seven survive; one does not.** Corner 5 is the one lost, and the reason is not a defect of QCD but its chief
virtue: this is the only category in the corpus whose cut has a value, and the value is computed rather than assumed.
The Standard Model's note calls $p/\Lambda$ "the only corner whose distance is unknown" and "the one blank that would
become a number with a single measurement of $\Lambda$". QCD fills that blank — by not having $\Lambda$ as a
parameter — and the price of filling it is a coordinate, because a cut computed from the coupling is not independent
of the coupling.

**The verdict in one line.** The Standard Model's decoupling corner does not disappear here; it splits, and both
halves are accounted for. Its coordinate becomes corner 7, since $p\ll\Lambda$ *is* $\alpha_s$ large. Its content —
the dimension-five and -six tower — becomes the matching at $m_Q$, and the Standard Model's own rule refuses that:
$m_Q$ is one of the eight parameters, so sending it to zero changes the count.

## 3. The audit of the twelve refusals

The Standard Model's note refuses twelve candidates for reasons it can print. Each is re-tested here.

| # | refusal | verdict here | the reason, in this density |
|---|---|---|---|
| 1 | chiral, $m_q/\Lambda\to0$ | **stands, and sharpens** | $m_u/\Lambda=0.007$ is a genuinely small ratio and is still a case, because $m_q$ is one of the eight; the consequences live in the chiral effective theory, which this density *produces* by matching rather than borrowing |
| 2 | heavy quark, $\Lambda/m_Q\to0$ | **stands** | $m_Q$ is a parameter; the corner is NRQCD or HQET, reached by matching, and here that matching is this theory's own child rather than a foreign origin |
| 3 | isospin, $m_u/m_d\to1$ | **stands** | $0.463$: the endpoint is order one, the void diagnostic, on a ratio of two of the eight |
| 4 | large $N_f$, $1/N_f\to0$ | **stands, and gains teeth** | $N_f$ is content, and its range decides the sign of $b_0=11-\tfrac23N_f$: at $N_f\ge17$ asymptotic freedom is lost, so the refusal is a fact about the coefficient and not a bookkeeping rule |
| 5 | vacuum angle, $\theta\to0$ | **stands, and sharpens** | the parameter is bounded below $10^{-10}$ by the neutron's electric dipole moment and is still not a knob: an angle with a bound is a value |
| 6 | neutrino masslessness | **falls for want of content** | there is no lepton row to send anywhere |
| 7 | Planck expansion, $E/m_P\to0$ | **stands** | there is no quantum gravity in the corpus, hence no expression to expand |
| 8 | narrow width, $\Gamma/M\to0$ | **stands, and gains both extremes** | $\Gamma_\rho/M_\rho\approx0.19$ and $\Gamma_{J/\psi}/M_{J/\psi}\approx3\times10^{-5}$: one theory, six orders apart, zero knobs |
| 9 | thermal, $T/E\to0$ | **stands** | a state and not a limit of the vacuum density; the quark–gluon plasma is that state |
| 10 | coupling ratio, $2\pi\alpha_u/\alpha_s\to0$ | **stands** | a ratio of two categories' couplings, independent of neither |
| 11 | weak mixing, $\sin\theta_W\to0$ | **falls for want of content** | the projection removed the mixing; there is no angle here to send anywhere |
| 12 | mass ratio as a coordinate, $m_e/m_t\to0$ | **falls for want of content** | no lepton |

**Nine stand and three fall**, and the three fall for one reason: the content they would act on was deleted by the
projection. That is the cleanest result in this note, because it separates a refusal that is a *rule* from one that
is a *fact about content*.

**Two refusals are added here.** The first is the lattice's continuum limit, $a\to0$: a regulator and not a corner,
because the origin is the lattice Lagrangian and a spacing is not a ratio of a process quantity to a quantity of this
density. The second is finite baryon density, $\mu_B\to0$: a state, as the thermal corner is, and the sign problem
is a fact about the state and not about the density.

**And the case a reader will look for is not $N_f\to0$.** Quenching is not $N_f=0$: it keeps the valence quarks and
sets the fermion determinant to one, which is why the corpus's ledger lists it separately from pure Yang–Mills. Its
error is the $\tfrac23N_f$ that corner 1's one-loop article prices; pure Yang–Mills is $N_f=0$ with $b_0=11$ exactly;
and neither is the $N_c\to\infty$ limit, which keeps every row and appears as corner 5.

## 4. Five coordinates, six corners

| # | coordinate | small when | what vanishes with it | this density's value |
|---|---|---|---|---|
| 1 | $\varepsilon_{\mathrm{cls}}$ | the loop is off | running, the anomaly, the widths, every loop-induced operator | $\alpha_s/\pi=3.75\times10^{-2}$ |
| 2 | $v$, or $p^2/m_Q^2$ | the quark is slow | pairs, the small component, the magnetic exchange | $v^2\approx0.25$ (charm), $0.1$ (bottom) |
| 3 | $\varepsilon_{\mathrm{ad}}=\lambda/(2\pi L)$ | the wavelength is short | interference, the longitudinal exchange | $\alpha_s\ln(1/x)$, order one at $x=10^{-2}$ |
| 4 | $1/N$ | the rank is large | non-planar diagrams, meson widths, OZI violations | $1/N=0.333$ |
| 5 | $p/\Lambda$, equivalently $1/\alpha_s$ | the coupling is large | the expansion itself and not a term of it | $\alpha_s(M_Z)=0.1179$; $\Lambda_3=4.6375\times10^{-21}$ |

**Five and not six, and the fifth is two.** Coordinates 5 and the Standard Model's seventh are one, by dimensional
transmutation: $b_0=11-\tfrac23N_f$ converts the dimensionless coupling into a scale, so a process far below
$\Lambda$ is a process at large $\alpha_s$. There is no value of $p$ at which one is small and the other is not. The
Standard Model could keep them apart only because it could not name $\Lambda$.

**Six corners from five coordinates, and the excess is the composite.**

| # | corner | coordinates moved | endpoint | the number it prints |
|---|---|---|---|---|
| 1 | classical limit | $\varepsilon_{\mathrm{cls}}\to0$ | 0 | $\alpha_s/\pi=3.75\times10^{-2}$ |
| 2 | non-relativistic | $v\to0$ | 0 | $v^2=0.25$ and $0.1$; $(C_F\alpha_s)^2$ for the Coulombic pair |
| 3 | classical non-relativistic | $\varepsilon_{\mathrm{cls}}\to0$ then $v\to0$ | $(0,0)$ | the exact $\tfrac12$, with the colour multiplying it |
| 4 | short wavelength | $\varepsilon_{\mathrm{ad}}\to0$ | 0 | $\alpha_s\ln(1/x)$ |
| 5 | planar | $1/N\to0$ | 0 | $1/N=0.333$, a counting and not a bar |
| 6 | strong coupling | $1/\alpha_s\to0$ | 0 | none: the series is deleted |

**The excess is one, and the test is the Standard Model's.** Two limits commute if a further order in the same
coordinate restores what the wrong order lost. Send $\varepsilon_{\mathrm{cls}}\to0$ first and the classical colour vector precesses; send
$v\to0$ first and a Galilean colour charge does not. Can a further order restore the precession? No: a Galilean
boost is exact at every order in $v$, so no higher term brings back a frame that turns. That is an irrecoverable
deficit, and it makes two corners out of two coordinates.

**Two lost independencies, and they are not the same kind.** The first is $p/\Lambda$ against $1/\alpha_s$: exact,
because one quantity is a function of the other. The second is $v$ against $\alpha_s$ on Coulombic content, where
$v\sim\alpha_s(m_Qv)$: not exact, because the limits are taken at fixed content and the tie is a property of the
bound state rather than of the move. A budget may add the first as one and must add the second with care, since a
$v^2$ error and an $\alpha_s$ error on the same state are the same series read twice.

## 5. What the shelf already holds

Twenty articles stand in the category, and they are not to be rewritten. Three archived articles fix the machinery.

| shelf | article | what it already establishes |
|---|---|---|
| the density | *The Density and the Action of QCD* | the four pieces, the theta normalisation, the boundary at the fixing and the ghost |
| the beta function | *The One-Loop Coefficient of QCD: The Gluon Self-Energy, the Ghost and the Sign* | $b_0=\tfrac{11}{3}C_A-\tfrac43T_RN_f=11-\tfrac23N_f$, and why the sign is asymptotic freedom |
| the running | *What the Coefficient Is For in QCD* | $\alpha_s(M_Z)=0.1179$, the thresholds, the content meter |
| the transmutation | *Asymptotic Freedom and the Running of the Strong Coupling* | $\Lambda_5=2.8428\times10^{-21}$, $\Lambda_3=4.6375\times10^{-21}$, the trade of a coupling for a scale |
| the corner | *(archived) The Large-Coupling Corner: The Non-Perturbative Limit and What It Refuses* | the corner's Lagrangian verbatim, the empty deleted set, the three controlled exceptions |
| the counting | *(archived) Large $N_c$ in QCD: The Worked Counting* | the $N_c^{V_3+2V_4-E}$ power, mesons at $1/\sqrt{N_c}$, the $\eta'$, the baryon at $N_c$ |
| the cases | *The Particular Cases of QCD: Pure Yang–Mills, the Chiral Limit and Heavy Quarks* | the nine-entry ledger, mapped onto the six corners in §1, and the statement that large $N_c$ is an approximation and not one of them |
| the eikonal | *Jets: The QCD Cross Section and the Infrared Structure* | the two divergences, the splitting functions, the eikonal and the double logarithm, the Sudakov form factor |
| the fluid | *The QCD Fluid* and *The QCD Thermodynamics* | the gluon, quark and condensate charts; the plasma, the transition and the equation of state |
| the confinement | *Confinement and the Loss of Partonic Information* | what confinement is as a statement about information |

**The subtraction.** What the shelf states, the corners below price. The archived large-coupling article establishes
that the corner deletes no term; the article here establishes that the corner's coordinate is the same one as the
decoupling limit's. The archived counting establishes the $N_c$ power; the article here compares $1/N$ with
$\alpha_s/\pi$ and finds the first nine times the second. Nothing below repeats a derivation; each row states a
number, an edge or a lost independence that the shelf does not have.

## 6. Corner 1: the classical limit, $\varepsilon_{\mathrm{cls}}\to0$ — six articles

No row of the density is deleted: a loop corrects a coefficient, so the corner is the same eight parameters at one
order lower. What it deletes is the correction to every coefficient, and here that costs more than anywhere else.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *The Sixteenfold Weight: $\alpha_s/\pi=3.75\times10^{-2}$ and the Worst Classical Limit in the Corpus* | `the-sixteenfold-weight-alpha-s-over-pi-and-the-worst-classical-limit-in-the-corpus` | the loop weight is $0.1179/\pi=3.75\times10^{-2}$ against QED's $2.32\times10^{-3}$, a factor $16.2$, and every mixed QCD–QED budget is therefore set by the strong sector: no amount of electromagnetic work recovers what the loop cut already spent |
| Origin of the Model | *Asymptotic But Not Convergent: Why $\alpha_s/\pi$ Is a Weight and Not a Remainder* | `asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder` | a factorially divergent series is expected to stop improving at an order of about $1/\alpha_s\approx8.5$, where the terms are of order $e^{-1/\alpha_s}\approx2\times10^{-4}$: this is the one classical limit in the corpus whose first neglected term is not an upper bound on the error |
| The Density and the Action from the Force | *The Classical Limit That Is Not Free: Gluon Self-Coupling at Tree Order* | `the-classical-limit-that-is-not-free-gluon-self-coupling-at-tree-order` | the tree density carries the three- and four-gluon vertices inside $G^2$, so $\varepsilon_{\mathrm{cls}}\to0$ leaves an interacting theory: QED's classical limit is Maxwell and this one is Yang–Mills, and the difference is a term the loop did not make |
| The Density and the Action from the Force | *The Angle the Classical Limit Cannot See: Why $\theta$ Is a Total Derivative Until the Loop* | `the-angle-the-classical-limit-cannot-see-why-theta-is-a-total-derivative-until-the-loop` | the corner keeps the coefficient $\theta g_s^2/32\pi^2$ and deletes everything it multiplies, because $G\tilde G$ contributes only through the integer winding and the winding is not a classical field configuration of the truncated density |
| Fields, Representations and Admissible Terms | *The Dimension-Six Operator Count: $\operatorname{tr}F^3$ and Its Siblings* | `the-dimension-six-operator-count-tr-f-cubed-and-its-siblings` | at dimension six the colour structure admits more invariants than the abelian one, and the count of them is the price of the corner: the loop-induced tower QED deletes as a single $F^4$ splits here into sectors the classical density already half-occupies |
| The Particular Cases | *The Quark Loop Is the Whole Difference: What Quenching Removes From the Coefficient* | `the-quark-loop-is-the-whole-difference-what-quenching-removes-from-the-coefficient` | quenching sets the fermion determinant to one, which at one loop deletes exactly $-\tfrac23N_f$ of $b_0=11-\tfrac23N_f$: the corner's error and the case's error are one number, $2$ of $11$ at three flavours and $4$ of $11$ at six, and the case is the corner read at one loop with a row removed |

**What this corner no longer needs.** The beta function is *The One-Loop Coefficient of QCD*; the tree amplitudes are
*The QCD Feynman Rules: Four Vertices, Three Propagators*; the theta term's normalisation is *The Density and the
Action of QCD*; the instantons are *The Solutions of QCD*. The corner's own expense — that $\alpha_s/\pi$ is the
largest loop weight in the corpus and that its series does not converge — is what the six add.

## 7. Corner 2: the non-relativistic corner, $v\to0$ — six articles

The corner is available on two flavours and refused on a third, and on the two it acts the coordinate is not
independent of corner 1's. That double restriction is the corner's content, and no QED article can state it because
$Z$ is a knob and the quark's mass is not.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *The Corner Whose Expansion Parameter Is Another Corner's: $v$ Against $\alpha_s$* | `the-corner-whose-expansion-parameter-is-another-corner-s-v-against-alpha-s` | for a Coulombic bound state $v\sim\alpha_s(m_Qv)$, so on the only content where the velocity corner is available its two coordinates are one: QED's $(2\pi Z\alpha_u)^2$ and $2\alpha_u$ are independent because $Z$ is a knob, and QCD's are not because the knob is the coupling itself |
| The Density and the Action from the Force | *Colour–Coulomb: $C_F=\tfrac43$ and the Potential That Sets the Tower* | `colour-coulomb-c-f-equals-four-thirds-and-the-potential-that-sets-the-tower` | every coefficient of the non-relativistic tower is the abelian one multiplied by $C_F=\tfrac43$, so the corner's whole content is one number: the strong charge of a triplet is four thirds of a unit colour charge, not one |
| Fields, Representations and Admissible Terms | *Four Coefficients and One Casimir: The NRQCD Table for a Coloured Carrier* | `four-coefficients-and-one-casimir-the-nrqcd-table-for-a-coloured-carrier` | the four matched coefficients keep their QED values and acquire colour factors, so the corner buys its precision at the price of a Casimir per coefficient rather than a charge per coefficient |
| Neighbouring Objects, Deformations and Branches Not Taken | *Why the Top Quark Has No Velocity Limit: A Lifetime Against a Binding Energy* | `why-the-top-quark-has-no-velocity-limit-a-lifetime-against-a-binding-energy` | $\Gamma_t=4.5746\times10^{-20}$ against a level spacing of order $\Lambda$, so the top decays before it can be bound and the coordinate has no content to act on: the corner is available on two of the six flavours and refused on the third heavy one |
| The Applications | *The Hyperfine Splitting as a Corner-Only Number: $3.6924\times10^{-21}$ and the Scaling That Fails* | `the-hyperfine-splitting-as-a-corner-only-number-three-point-six-nine-two-times-ten-to-the-minus-twenty-one-and-the-scaling-that-fails` | $M(J/\psi)-M(\eta_c)=3.6924\times10^{-21}$ against $M(\Upsilon)-M(\eta_b)\approx1.9606\times10^{-21}$, a ratio of $1.9$ where a $1/m^2$ law predicts $(m_b/m_c)^2=10.8$: the corner supplies the operator and cannot supply the wavefunction at the origin, which is the sharpest statement of where it stops |
| The Field Equation | *The Octet Is Repulsive: $+\tfrac16$ Against $-\tfrac43$* | `the-octet-is-repulsive-plus-one-sixth-against-minus-four-thirds` | the same corner that binds the singlet at $-\tfrac43\alpha_s/r$ repels the octet at $+\tfrac16\alpha_s/r$, and no abelian theory can produce a sign flip from the same exchange because a $\mathrm{U}(1)$ charge has no second channel |

**What this corner no longer needs.** The Foldy–Wouthuysen reduction and the Pauli equation are written for the
abelian case and carry over term by term; the hydrogen solution's structure is *The Hydrogen Atom in Biquaternionic
Form*. What is new here is that every coefficient acquires a Casimir, that the singlet and the octet have opposite
signs, and that the expansion parameter is the coupling itself.

## 8. Corner 3: the composite, $\varepsilon_{\mathrm{cls}}\to0$ then $v\to0$ — six articles

The order is the content, as in QED, and the survivor is different: not a static Coulomb plus a current, but a
Coulomb plus a charge that turns. Wong's equation is the corpus's statement of the turning, and the corner's six
articles are what the two collapses do to it.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *The Ledger of Two Collapses in a Non-Abelian Theory: Terms That Survive and Charges That Precess* | `the-ledger-of-two-collapses-in-a-non-abelian-theory-terms-that-survive-and-charges-that-precess` | the two collapses remove the magnetic half and then its dynamics, and what is left is not QED's Coulomb plus a static current but a theory whose colour vector turns while it moves: the survivor of the double cut is a precessing charge, which the abelian composite cannot have |
| The Force on a Trajectory from the Guidance Equation | *Wong's Equation as the Thomas Half's Non-Abelian Twin* | `wong-s-equation-as-the-thomas-half-s-non-abelian-twin` | the composite corner's whole content is the order: $\varepsilon_{\mathrm{cls}}\to0$ first keeps the classical colour precession that $v\to0$ first destroys, exactly as it keeps the Thomas half in QED, and the precession is measurable whereas $e$ is not a vector |
| The Solutions | *Static Chromo–Coulomb: Exact at Zeroth Order and Wrong at First* | `static-chromo-coulomb-exact-at-zeroth-order-and-wrong-at-first` | dropping $\partial\mathbf E/\partial t$ makes the static potential exact rather than approximate, so the corner's error is not in the $1/r$ but in the $v^2$ correction it cannot represent: the first thing it gets wrong is the magnetic exchange, at order $v^2$ and never at order zero |
| The Field Equation | *The Factor of Two Survives and the Coefficient Does Not* | `the-factor-of-two-survives-and-the-coefficient-does-not` | the Thomas half is kinematical and comes through the double cut unchanged, while everything multiplying it acquires a colour factor: the corner separates what is a property of boosts from what is a property of the group, and that separation is the article |
| From the Element to the Fluid Equations | *The Undamped Colour Plasmon and the Eight Directions It Oscillates In* | `the-undamped-colour-plasmon-and-the-eight-directions-it-oscillates-in` | the corner's one collective mode is degenerate across the eight adjoint directions at the abelian frequency with $e\to g_s$, and it cannot decay because the corner deleted the transverse modes it would decay into: the plasmon is a signature of the double cut, not of a plasma |
| From the Fluid Equations to the Thermodynamic Equations | *Electric Screening Without Magnetic Screening: The Corner's One Classical Length* | `electric-screening-without-magnetic-screening-the-corner-s-one-classical-length` | $\lambda_D$ is built from $kT$, $n$ and $g_s$ and is fully classical, while the magnetic screening length is not classical at all: it is generated at one loop and vanishes at the corner, so the corner has one screening length where QED's plasma is usually credited with two |

**What this corner no longer needs.** Wong's equation itself is *The Force on a Trajectory in QCD: The Wong Equation
and the Limit of the Probe*; the static chromo–Coulomb problem and the colour factors are in the category's first two
articles. The six here start from Wong and ask what the double cut leaves of it.

## 9. Corner 4: the short-wavelength corner, $\varepsilon_{\mathrm{ad}}\to0$ — five articles

The corner keeps the phase and one history and deletes interference. In QED its value is $2\pi Z\alpha_u$; here there is no
$Z$, so the value has to come from somewhere else, and where it comes from is the corner's subject: from $\alpha_s$
and a logarithm, which means the remainder grows as the coordinate shrinks.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *Two Ratios and Neither Is $2\pi Z\alpha_u$: The Photon and the Parton in One Corner* | `two-ratios-and-neither-is-z-alpha-the-photon-and-the-parton-in-one-corner` | there is no $Z$ in this density, so the corner's value cannot be $2\pi Z\alpha_u$: the photon's ratio is $\lambda/L$ and the parton's is $\lambda_m/(2\pi L)$, and the parton's is set by $\alpha_s$ and a logarithm rather than by a nuclear charge — the one place where QED's sharpest number has no analogue |
| The One-Loop Coefficient | *$\alpha_s\ln(1/x)$: The Remainder That Grows With the Energy* | `alpha-s-log-one-over-x-the-remainder-that-grows-with-the-energy` | the corner's neglected term grows as the phase space does, so raising the energy improves the ratio and worsens the remainder: this is the only corner in the corpus whose error grows while its coordinate shrinks, and it defines where the corner stops |
| The Chain | *The Wilson Line as the Eikonal: A Phase That Is an Element of $\mathrm{SU}(3)$* | `the-wilson-line-as-the-eikonal-a-phase-that-is-an-element-of-su-three` | the eikonal phase is path-ordered rather than a number, so two trajectories do not commute and the exponentiation is a matrix statement: the corner carries a non-abelian object that no QED eikonal can hold |
| The Solutions | *The Glauber Gluon: The Mode the Corner Keeps and the Coulomb One It Drops* | `the-glauber-gluon-the-mode-the-corner-keeps-and-the-coulomb-one-it-drops` | the corner keeps the transverse-momentum exchange and drops the longitudinal one, which in a non-abelian theory splits the exchanged gluon into two modes with different scaling: the mode classification is the corner's content and it does not exist for a photon |
| The Diagram and the Cross Section | *Colour Transparency: Why the Singlet Exponentiates and the Octet Does Not* | `colour-transparency-why-the-singlet-exponentiates-and-the-octet-does-not` | the exponentiation survives only in the colour-singlet channel, so the corner's own resummation carries a selection rule: the same eikonal that sums for a colour-neutral pair fails for a coloured one, a refusal no abelian theory can state |

**What this corner no longer needs.** The eikonal and the double logarithm are *Jets: The QCD Cross Section and the
Infrared Structure*, which states the abelian-style exponentiation and the Sudakov form factor. The five here are
what changes when the phase is a matrix, the exchanged object splits into two modes, and the remainder runs the
wrong way.

## 10. Corner 5: the planar corner, $1/N\to0$ — five articles

$N_c=3$ is a fact about the group and not one of the eight parameters, so sending $1/N$ to zero leaves the count
where it was. That is what makes it a corner and not a case, and it settles a disagreement recorded in §15.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *'t Hooft's Planar Limit: The Two Small Parameters at $N=3$* | `the-planar-limit-and-the-two-small-parameters-at-n-equals-three` | $1/N=0.333$ against $\alpha_s/\pi=3.75\times10^{-2}$: the planar correction is $8.9$ times the loop correction, so at $N=3$ the two expansions are not comparable in size and a planar resummation that keeps one loop is not an improvement over one that keeps none |
| The Chain | *The OZI Rule: A Theorem at $N=\infty$ and a Rule at $N=3$* | `the-ozi-rule-a-theorem-at-n-equals-infinity-and-a-rule-at-n-equals-three` | the corner turns a selection rule into a theorem and then hands it back as an approximation: disconnected diagrams are suppressed by $1/N$, which is exact at infinity, violated at three, and the size of the violation is the corner's distance |
| The Fields, Representations and Admissible Terms | *The Baryon as $N$ Quarks: Why Only One Mass Grows* | `the-baryon-as-n-quarks-why-only-one-mass-grows` | at fixed $g_s^2N$ the meson's mass is $\mathcal O(N^0)$ and the baryon's is $\mathcal O(N)$, so the corner predicts that one sector's spectrum is stable and the other's runs away — a statement about which states survive the limit, not about a term deleted |
| The Gauge Promotion, the Anomaly and the Axioms | *The $\eta'$ and the Anomaly's $1/N$: The Ninth Goldstone That Is Heavy* | `the-eta-prime-and-the-anomaly-s-one-over-n-the-ninth-goldstone-that-is-heavy` | the would-be ninth Goldstone is heavy by exactly the amount the anomaly's $1/N$ suppression allows, so the corner predicts the order of a mass that no symmetry fixes: the only corner in the corpus that assigns a number by counting rather than by expanding |
| Neighbouring Objects, Deformations and Branches Not Taken | *What the Planar Limit Does Not Do: Confinement at $N=3$* | `what-the-planar-limit-does-not-do-confinement-at-n-equals-three` | the planar limit reorganises the series and confines nothing: it makes the meson narrow and the baryon heavy and leaves the string unexplained, which is why the corpus keeps the lattice beside it and why the corner's failure is a statement about what a counting can and cannot buy |

**What this corner no longer needs.** The $N_c$ power counting, the meson's $1/\sqrt{N_c}$ coupling and the baryon's
$\mathcal O(N_c)$ mass are the archived *Large $N_c$ in QCD: The Worked Counting*. The five here are what the
counting does not do: compare the two small parameters, price OZI, and mark where a counting stops being a
truncation.

## 11. Corner 6: the strong-coupling corner, $1/\alpha_s\to0$ — six articles

This is the corner where the theory lives. Every hadron is a resident, no order of the series is available, and the
corpus's three substitutes are each licensed by an assumption the density does not contain. It is also the corner
that absorbed corner 5 of the Standard Model.

| slot | article | slug | the claim, and why it is only here |
|---|---|---|---|
| Origin of the Model | *Dimensional Transmutation Makes Two Coordinates One* | `dimensional-transmutation-makes-two-coordinates-one` | $\Lambda$ is computed from $\alpha_s$ by $b_0=11-\tfrac23N_f$, so $p/\Lambda\to0$ and $1/\alpha_s\to0$ are the same move read from two sides: the Standard Model spends a coordinate on a cut it cannot name and this density names it by not having it as a parameter |
| The Solutions | *The Weight and the Ambiguity: The Instanton Against the Renormalon* | `the-weight-and-the-ambiguity-the-instanton-against-the-renormalon` | $e^{-2\pi/\alpha_s}=7\times10^{-24}$ and $e^{-1/\alpha_s}=2\times10^{-4}$ differ by $2.9\times10^{19}$: the series' own smallest term and the instanton weight are two different exponentials, and conflating them misplaces the corner's characteristic number by nineteen orders |
| The Regulator and the Subtraction | *The Three Substitutes and None General: Symmetry, Lattice Spacing and Large $N$* | `the-three-substitutes-and-none-general-symmetry-lattice-and-large-n` | with no expansion the corpus has three substitutes and each is licensed only by an assumption the density does not contain: a symmetry with a breaking pattern, a lattice with a spacing and a continuum limit nobody proves, and a rank sent to infinity |
| The Gauge Promotion, the Anomaly and the Axioms | *Confinement Is a Statement About the Spectrum, Not a Term of the Density* | `confinement-is-a-statement-about-the-spectrum-not-a-term-of-the-density` | no term can be added to the density that would confine, because a confining term would have to break the gauge invariance that makes the density, so the corner's content is a property of the solution set and not of the Lagrangian |
| The Effective Theory | *The Chiral Condensate: An Order Parameter the Corner Produces and Cannot Compute* | `the-chiral-condensate-an-order-parameter-the-corner-produces-and-cannot-compute` | the corner produces a condensate and cannot compute its value, and the shortfall is the same shortfall as the hadron spectrum's: the matching at $\Lambda$ supplies what the expansion cannot, which fixes the boundary between this corner and the chiral effective theory |
| The Density and the Action from the Force | *Why the Angle Is a Parameter and Not a Corner* | `why-the-angle-is-a-parameter-and-not-a-corner` | $\theta$ is bounded below $10^{-10}$ by the neutron's electric dipole moment and is still not a coordinate: an angle with a bound is a value, and its smallness is a fact about the vacuum rather than a knob a process turns |

**What this corner no longer needs.** The corner's Lagrangian verbatim, the empty deleted set and its refusal of an
error bar are the archived *Large-Coupling Corner*. The six here are the transmutation read as a coordinate collapse,
the two exponentials that must not be confused, the substitutes, and three things the corner produces and cannot
compute.

## 12. What the six refuse

**$1/N_f\to0$.** Content, not a knob, and its range decides the sign of $b_0$.

**$m_q/\Lambda\to0$.** A case. The chiral effective theory is a different origin, reached by matching, and this
density is its parent rather than its instance.

**$\Lambda/m_Q\to0$.** A parameter limit, so a case; the corner that uses it belongs to NRQCD and HQET.

**$\theta\to0$.** An angle with a bound is a value, not a ratio.

**$N_f=0$, and its quenched cousin.** Pure Yang–Mills deletes six rows and leaves $b_0=11$ exactly; quenching sets
the determinant to one and keeps the valence lines. Both are cases, and neither has a remainder.

**$T/E\to0$.** A state. The plasma is a solution and not a cut of the vacuum density.

**$\Gamma/M\to0$.** A dial reading: $\Gamma_\rho/M_\rho$ and $\Gamma_{J/\psi}/M_{J/\psi}$ differ by four orders in
one theory.

**$E/m_P\to0$.** No quantum gravity, hence no expression to expand.

**$2\pi\alpha_u/\alpha_s\to0$.** A ratio of two categories' couplings.

**$\sin\theta_W\to0$, $m_e/m_t\to0$, $m_\nu/E\to0$.** No content: the projection removed each.

## 13. Master table

| # | corner | coordinate | endpoint | deleted or corrected | the number | articles |
|---|---|---|---|---|---|---|
| 1 | classical limit | $\varepsilon_{\mathrm{cls}}$ | 0 | every loop correction; the dimension-six tower | $\alpha_s/\pi=3.75\times10^{-2}$ | 6 |
| 2 | non-relativistic | $v$ | 0 | pairs, the small component, the magnetic exchange | $v^2=0.25$, $0.1$ | 6 |
| 3 | classical non-relativistic | $\varepsilon_{\mathrm{cls}}$ then $v$ | $(0,0)$ | radiation, induction, the dynamical colour field | $\tfrac12$ exact, times a Casimir | 6 |
| 4 | short wavelength | $\varepsilon_{\mathrm{ad}}$ | 0 | interference and the longitudinal exchange | $\alpha_s\ln(1/x)$ | 5 |
| 5 | planar | $1/N$ | 0 | non-planar diagrams; the meson's width | $1/N=0.333$, a counting | 5 |
| 6 | strong coupling | $1/\alpha_s$ | 0 | the expansion itself | none; the series is deleted | 6 |

Thirty-four articles. Four print a bar — $\alpha_s/\pi$, $v^2$ twice and $\alpha_s\ln(1/x)$ — one prints a counting,
and one prints nothing. Against the QED note's five bars and no counting, and the Standard Model's four bars on seven
corners, this list is the one whose budget is dominated by a single number: $\alpha_s/\pi=3.75\%$ sets every entry
that involves a loop, which is every entry but corner 5.

## 14. Against the three companion notes

| | primordial | Standard Model | QED | this density |
|---|---|---|---|---|
| coordinates | 0 | 6 | 4 | 5 |
| corners | 9 | 7 | 5 | 6 |
| printed bars | 2 (one a bound) | 4 | 5 | 4 |
| candidates refused | 13 | 12 | 7 | 12 |
| named scales inside the density | 0 | 2 | 1 | 1, computed |
| tree theory interacting | no | yes | no | yes |
| the cut is valued | no | no | yes ($m_e$) | yes, and computed |

**The one line that carries the difference.** QED's cut is a parameter with a value and QCD's cut is an output with a
value; the Standard Model's cut is a parameter without one. Of the four notes, only this one can say what its own
cutoff is worth without a measurement of new physics, and it pays a coordinate for the privilege.

**The second line.** Six corners on five coordinates against QED's five on four: the same arithmetic of one excess,
and the same cause — a composite whose order matters. The corpus now has four lists that agree on the rule and
disagree on the content, which is the test that they come from one taxonomy rather than four vocabularies.

**Where this note is poorer than QED's.** QED's five corners print five remainders of which five are numbers a
measurement can test. Here corner 5 prints a counting, corner 6 prints nothing, and corner 4's remainder grows with
the energy rather than shrinking — three of six corners have a deficient budget of the kind the Standard Model's
note calls failing R6 or R7. That is not a defect of the note; it is the difference between an abelian theory with a
small coupling and a non-abelian one without.

## 15. Three disagreements in the corpus, recorded

**Large $N_c$: case or corner?** The category's menu states that the expansion "is not one of the nine cases … it is
an approximation and stands in *Approximations*". The archived counting states the opposite: "Why the limit is a
case and not an approximation. Because it changes the group and not the truncation." Both cannot hold. The menu is
right and the archived sentence is wrong, by the Standard Model note's own rule: a coordinate's theory-side quantity
is never one of the parameters, and $N_c=3$ is a fact about the group and not one of the eight. A case assigns a
value to a coefficient and deletes a row; $1/N\to0$ keeps every row. The sentence should be corrected when the
archive is next opened, and it is not corrected here because the archive is not in this note's remit.

**$\Lambda$: $9.8028\times10^{-21}$ or $4.64\times10^{-21}$?** The Standard Model's note writes that $\alpha_s$ reaches order one at
$\Lambda_{\mathrm{QCD}}\approx9.8028\times10^{-21}$. The corpus's running article writes $\Lambda_5=2.8428\times10^{-21}$ and
$\Lambda_3=4.6375\times10^{-21}$, which is $4.64\times10^{-21}$, and its hadron-structure article insists that
$\Lambda$ is never quoted without its subscript and that three values of one symbol differ by the order at
which each is defined. The $9.8028\times10^{-21}$ is a round figure at the wrong flavour number; the number this note uses
is $\Lambda_3=4.6375\times10^{-21}$, and the subscript is not decoration.

**The strong-coupling corner: case or corner?** The case article lists it among the nine with the fifth column's
error "qualitative", and the archived large-coupling article calls it a corner and says so: calling it a corner is,
in its words, "a deliberate abuse". The ledger's own rule decides against the ledger. A case deletes a row or sends a
coefficient to zero; $g_s\to\infty$ deletes neither, the eight parameters survive with one of them infinite, and the
count does not move. It is corner 6 here, and the corpus cannot keep both statements.

## 16. What this note does not claim

It does not claim the six exhaust the subject. They exhaust this origin: the chiral effective theory expands in
$m_\pi/(4\pi f_\pi)=0.121$, NRQCD in $v$, HQET in $\Lambda/m_Q$, and each is a coordinate of a different
Lagrangian.

It does not claim the six are the six calculations people perform. A calculation that composes two of them along a
path does something the six do not enumerate.

It does not claim the audit is generous. Six of seven corners survive and nine of twelve refusals stand; a less
sympathetic reading would say that QCD keeps a corner it cannot value (corner 4), a counting it cannot improve
(corner 5), and a corner it cannot expand (corner 6), and that only three of the six print a bar that means what a
bar means. That reading is defensible and is not answered here.

It does not claim the thirty-four are written. They are a plan, one claim each.

## Notation

A **coordinate** is one of five expansion ratios, each a process quantity over a theory quantity. A **corner** is a
region of the five-dimensional lattice. A **case** assigns a value to a coefficient and deletes the row it owns when
the value is zero. $\mathcal L_{\mathrm{QCD}}$ is the fixed density. $C_A=3$, $C_F=\tfrac43$, $T_R=\tfrac12$ are the
Casimirs of the adjoint, the triplet and the normalisation. $\Lambda_3=4.6375\times10^{-21}$ is the three-flavour
scale, always with its subscript. $1/N=0.333$ is a counting and not an error bar. The **other axis** is the strong
projection, the decoupling at the order of the display, and the transcription into the algebra.

## Further reading

[The Approximations of the Standard Model](approximations-of-the-standard-model.html). The seven corners and twelve
refusals audited in §2 and §3.
[The Approximations of Quantum Electrodynamics](approximation-Quantum-Electrodynamics.html). The abelian comparison, and
the corner this density loses.
[The Approximations of the Primordial Phase](approximations-of-the-primordial-phase.html). The same job above
$M_{\mathrm{VR}}$, where the strong-coupling corner is empty and here it is full.
[The Approximation Lattice](Archives/Approximations/the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html).
The six coordinates and the two non-commutations.
[The Large-Coupling Corner: The Non-Perturbative Limit and What It Refuses](Archives/Approximations/the-large-coupling-corner-the-non-perturbative-limit-and-what-it-refuses.html).
Corner 6's origin article.
[Origin of the Model: The Strong Projection and the Colour Wall](../articles_physics/origin-of-the-model-the-strong-projection-and-the-colour-wall.html).
The two axes, and $C_F$, $C_A$, $T_R$.
[The One-Loop Coefficient of QCD](../articles_physics/the-one-loop-coefficient-of-qcd-the-gluon-self-energy-the-ghost-and-the-sign-of-the-beta-coefficient.html).
$b_0$, and the sign that makes corner 6 full.
[Asymptotic Freedom and the Running of the Strong Coupling](../articles_physics/asymptotic-freedom-and-the-running-of-the-strong-coupling.html).
$\Lambda$ with its subscript.
