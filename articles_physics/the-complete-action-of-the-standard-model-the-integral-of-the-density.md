# __The Complete Action of the Standard Model: The Integral of the Density__

## Introduction

**The question.** [The Complete Lagrangian Density of the Standard Model](the-census-in-one-display-forty-seven-terms-fifty-three-vertices-twenty-blocks-and-nineteen-parameters.html) writes the broken-phase density once: eight lines, forty-nine rows, fifty-three vertices, twenty blocks and nineteen parameters. **What is added when that expression is integrated over the four coordinates of the material four-position, and in what sense does the result carry the dimension of action?**

**The answer.**

$$
\boxed{\;S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal L,\qquad [S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h]\;}
$$

**Three statements, and the article is their explanation.** The integral is linear, so every count of the density survives it: the forty-nine rows, the fifty-three vertices, the twenty blocks and the nineteen parameters are counts of the integrand, and not one of them is a count of the integration. The dimension is fixed twice over — by the density, which is an energy per volume, and by the measure, which is four lengths with the conversion $1/c$ beside them, a volume times a time — so the product carries the dimension of $h$, the dimension of $\frac{h}{2\pi}$: the ratio $2\pi S/h$ is a pure number, and it is the same pure number as $S/(h/2\pi)$. And the integral is not a convenience: the action is the object that is varied, exponentiated and continued, while the density is only its integrand.

**Where the result sits.** The action written here is $S_{\mathrm{SM}}$, the integral of the dimension-four truncation. It is the leading term of the SMEFT action and not the whole of it: the tower above dimension four adds integrals of higher-dimension operators, changes the value of $S$ and leaves its dimension alone. **The word "complete" in the title has the same scope it has in the density article** — complete at dimension four, in unitary gauge, for the broken-phase content — and it does not claim to be the full effective action.

**What this article does not do.** It does not re-derive the density, and it does not reproduce its row-by-row audit. It does not quantise the theory: the path integral is named only to say what the dimension is for. And it does not add gravity: the measure is $d^{4}r_{\Phi}$ and not $\sqrt{|g|}\,d^{4}r_{\Phi}$, and the frame version is [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html).

## Conventions

**Units.** Time, length and mass are kept as three separate dimensions, $M$, $L$ and $T$, and neither $c$ nor $h$ is set to one: a shortcut that puts $h$ at $2\pi$ beside $c$ at one is not allowed in this corpus, and a dimension check made with it would be checking the shortcut rather than the density. The constant of action is written $\frac{h}{2\pi}$ and is never given a private name. The metric is the corpus's $(+,-,-,-)$ with the weights $\varepsilon=(1,-1,-1,-1)$, and every letter of the density is the density article's.

**The measure.** $d^{4}r_{\Phi}=dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$ is the product of the four coordinates of the material four-position

$$
\tilde R_\Phi=i r'_{t}\,e_t+\vec r_\Phi,
\qquad
\vec r_\Phi=r_x\vec e_x+r_y\vec e_y+r_z\vec e_z ,
$$

and each of the four is a length in metres. The vector part is pure and carries the arrow without the tilde, and it is the displacement accumulated along the world line, $\vec r_\Phi=\int\vec\beta\,dr'_{t}$ with $\vec\beta=\vec v/c$. **The subscript is the sector's.** $\Phi$ stands on the measure as it stands on $\tilde\nabla_\Phi$ and $\lambda_\Phi$, because the measure is a carrier read on the material sector: it multiplies the coordinates of $\tilde R_\Phi$ and nothing else, and the informational part $\tilde H_\Psi$ is not integrated here. **The temporal coordinate is the length $r'_{t}=c\,t'$ and not the time**, so the measure carries $L^{4}$ and the seconds enter once, in front, as $S=(1/c)\int d^{4}r_{\Phi}\,\mathcal L$. The imaginary temporal slot $i r'_{t}$ is a convention on the components *inside* $\mathcal L$ and is not a factor in the measure: the measure multiplies four real lengths.

**The superscript.** $\mathcal L_{\mathrm{SM}}^{(4)}$ is the dimension-four truncation. The $(4)$ is a label and not an exponent: the object is the density, and its dimension is an energy per volume.

**The brackets.** The bracket is read from what stands inside it: $[S]$ is the dimension of the action, $[d^{4}r_{\Phi}]$ the dimension of the measure, and $[X]$ the dimension of a generic quantity $X$. The same bracket over a field is a functional, $S[\tilde{Ξ}]$, and the field is the generic field of the corpus, $\tilde{Ξ}$ for an algebra-valued one; the two uses are distinguished by what stands inside the brackets, and the article keeps both because both are needed.

**The region.** $S$ is written over a region $\Omega$ with boundary $\partial\Omega$. When the region is all of spacetime the boundary terms are assumed to fall off; when it is finite they are kept, and §*Boundary Terms, the Theta Angle and the Zero of the Action* says what they do.

## The Expression

**The action is one integral of the density, and it is written here once in full.**

$$
S_{\mathrm{SM}}=\frac{1}{c}\int d^{4}r_{\Phi}\;\mathcal L_{\mathrm{SM}}^{(4)} .
$$

**The measure is four lengths, and the conversion stands once.** In the older writing $d^{4}x=dt\,d^{3}x=(dr'_{t}/c)\,d^{3}r=d^{4}r_{\Phi}/c$, so the two displays are the same number: one counts a time and three lengths, the other counts four lengths and divides by $c$. **The corpus integrates in $d^{4}r_{\Phi}$**, because $r'_{t}$ is the temporal coefficient of the element and the element keeps four lengths.

**The integrand is the eight-line display of the density article, reproduced without a change of coefficient.** The only differences are that the row numbers are not printed under the pieces and that the integral sign now stands in front.

$$
\begin{aligned}
\mathcal L_{\mathrm{SM}}^{(4)}={}&
-\tfrac14\sum_{a}\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}G_{a,\mu\nu}G_{a,\mu\nu}
-\tfrac14\sum_{a}\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}W_{a,\mu\nu}W_{a,\mu\nu}
-\tfrac14\sum_{\mu\nu}\varepsilon_{\mu}\varepsilon_{\nu}B_{\mu\nu} B_{\mu\nu}\\[3pt]
&{}+\tfrac12\,\partial_\mu h\,\partial_\mu h
-\tfrac12m_h^2h^2
-\frac{m_h^2}{2v}h^3
-\frac{m_h^2}{8v^2}h^4\\[3pt]
&{}+\tfrac12M_W^2W_{+,\mu} W^{-\mu}
+\tfrac12M_Z^2Z_\mu Z_\mu\\[3pt]
&{}+\frac{2M_W^2}{v}h\,W_{+,\mu} W^{-\mu}
+\frac{M_Z^2}{v}h\,Z_\mu Z_\mu
+\frac{M_W^2}{v^2}h^2W_{+,\mu} W^{-\mu}
+\frac{M_Z^2}{2v^2}h^2Z_\mu Z_\mu\\[3pt]
&{}+\sum_{f}\bar{\tilde{Ξ}}_f\,i\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}\partial_{\mu}\tilde{Ξ}_f
-\sum_{f}m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f
-\sum_{f}\frac{m_f}{v}h\,\bar{\tilde{Ξ}}_f\tilde{Ξ}_f\\[3pt]
&{}-g_s\,\bar q\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}\sum_{a}G_{a,\mu}T_aq
-e\,\bar{\tilde{Ξ}}\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}A_{\mu}Q\tilde{Ξ}\\[3pt]
&{}-\frac{g}{\sqrt2}\,\bar u_L\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}W_{+,\mu}V_{\mathrm{CKM}}d_L
-\frac{g}{\sqrt2}\,\bar\nu_L\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}W_{+,\mu}e_L
+\mathrm{h.c.}\\[3pt]
&{}-\frac{g}{\cos\theta_W}\,\bar{\tilde{Ξ}}\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}Z_{\mu}\Bigl(T_3\frac{1-\gamma_5}{2}-Q\sin^2\theta_W\Bigr)\tilde{Ξ} .
\end{aligned}
$$

**Each line is separately integrable, and that is the whole of the linearity.** The integral of a finite sum is the sum of the integrals, so the action can be read as eight integrals or as one; the sum over the twelve fermion kinetic rows, the nine masses and the nine Yukawa rows commutes with the integral because each sum is finite. **No coefficient is changed by the integration, and no row is added by it.**

| Line | Rows | Carries |
|---|---|---|
| 1 | $1$–$4$ | curvatures, and inside them the six gauge vertices |
| 2 | $5,6,11,12$ | $h$ kinetic, mass, $h^3$, $h^4$ |
| 3 | $48,49$ | $W$ and $Z$ masses |
| 4 | $7$–$10$ | $hVV$ and $hhVV$ |
| 5 | $13$–$24$, $30$–$47$ | fermion kinetics, masses, $h\bar ff$ |
| 6 | $25,26$ | QCD, QED |
| 7 | $27,28$ | charged current, quarks and leptons |
| 8 | $29$ | neutral current |

**The line table is the density's, and the integral preserves it.** A reader who counts on the action counts on the same eight lines; a reader who counts on the table counts on the same forty-nine rows. **The fifty-three vertices are not fifty-three integrals**: they sit inside the four curvatures of line 1, and the integral of a curvature squared is one integral whatever the number of vertices inside it.

## The Dimension of the Integral

**What the square brackets mean.** $[X]$ is the dimension of $X$ and not its value. The dimension is named after the quantity, as $[x]=\text{length}$, and the naming is exact rather than metaphorical: action is a dimension in its own right, the one in which $h$ is quoted.

**The three factors.** The measure first, one factor per coordinate of $\tilde R_\Phi$ and each of them a length, so

$$
[d^{4}r_{\Phi}]=[dr'_{t}]\,[dr_{x}]\,[dr_{y}]\,[dr_{z}]=L^{4},
$$

and the speed of light is what turns the temporal length into a time, $[1/c]=TL^{-1}$. Then the density: an energy per unit volume, and an energy is a mass times a velocity squared, so

$$
[\mathcal L]=\frac{ML^{2}T^{-2}}{L^{3}}=ML^{-1}T^{-2}.
$$

Therefore

$$
[S]=[1/c]\,[\mathcal L]\,[d^{4}r_{\Phi}]=TL^{-1}\cdot ML^{-1}T^{-2}\cdot L^{4}=ML^{2}T^{-1},
$$

which is a joule-second: an energy times a time, a momentum times a length. **The exponents add, and that is the whole of the dimension.** The conversion and the measure together are $L^{4}\cdot TL^{-1}=L^{3}T$, a volume times a time — the four-volume of the older writing, $d^{4}r_{\Phi}/c$ — and it meets the density as the four-volume did: the $L^{-1}$ of the density and the $L^{3}$ leave $L^{2}$, the $T^{-2}$ of the density and the $T$ leave $T^{-1}$, and the mass is untouched because neither factor carries one. **The number four appears twice** — once as the four coordinates of $\tilde R_\Phi$ and once in the length count inside the density, where three inverse lengths are divided out — and neither appearance is a parameter: no term of the density is multiplied by four.

**The same identity in SI units.** With the joule, the metre and the second,

$$
[\mathcal L]=\mathrm{J\,m^{-3}},\qquad
[d^{4}r_{\Phi}]=\mathrm{m^{4}},\qquad
[1/c]=\mathrm{s\,m^{-1}},\qquad
[S]=\mathrm{J\,s},
$$

and the four-volume of the older writing is recovered as $\mathrm{m^{4}}\cdot\mathrm{s\,m^{-1}}=\mathrm{m^{3}\,s}$, one measure in two units, as $r'_{t}$ and $t'$ are one coordinate in two units. **The joule-second is the unit** in which both $h$ and $\frac{h}{2\pi}$ are quoted, differing by the $2\pi$ and by nothing else. **The statement $[S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h]$ is an identity of dimensions and not a convention of units.**

**The integral before the division by $c$.** The $1/c$ stands in front of the action and is not part of the measure, so it is worth reading the integral without it, because that is the object four lengths and a density produce on their own:

$$
\int_{\Omega}d^{4}r_{\Phi}\,\mathcal L=c\,S,
\qquad
\left[\int d^{4}r_{\Phi}\,\mathcal L\right]=[c]\,[S]=LT^{-1}\cdot ML^{2}T^{-1}=ML^{3}T^{-2}.
$$

**That is the dimension of an action times a velocity**, $[h]\,[c]$, and the same exponent is reached three other ways: as an **energy times a length**, $ML^{2}T^{-2}\cdot L$; as a **mass times a velocity squared times a length**, $M\cdot L^{2}T^{-2}\cdot L$; and in SI units as a **joule-metre**, $\mathrm{J\,s}\cdot\mathrm{m\,s^{-1}}=\mathrm{J\,m}$. The three readings are one exponent written three ways, and none of them needs a new unit: the joule-metre is a joule-second with a length in place of a time. **The velocity in it is the speed of light and nothing else**, and that is exactly what the division by $c$ removes: $c$ is what turns the temporal coordinate $r'_{t}$ into a time, so integrating over four lengths gives an action times the very velocity that would have converted the fourth one. Divided by $hc$ the integral is $S/h$, a pure number, which is the statement $[S]=[h]$ with the velocity cancelled above and below.

**The two constants of action differ by $2\pi$ and by nothing else.** Both $h$ and $\frac{h}{2\pi}$ carry $ML^{2}T^{-1}$, so

$$
[S]=\left[h\right]=\left[\frac{h}{2\pi}\right],
\qquad
\left[\frac{2\pi S}{h}\right]=1,
\qquad
\left[\frac{S}{h/2\pi}\right]=1 .
$$

The ratio is written twice because the two writings are the same number: $2\pi S/h$ is the action measured in units of $h$, and $S/(h/2\pi)$ is the action measured in units of $\frac{h}{2\pi}$. **Which of the two is used is a choice of display and not a choice of physics**, and the corpus carries both, with $\frac{h}{2\pi}$ where a radian is meant and $h$ where a count of cycles is meant.

**The exponent, and the only place the constant is needed.** The path integral weights a configuration by

$$
Z=\int\mathcal D\tilde{Ξ}\;e^{2\pi iS[\tilde{Ξ}]/h}=\int\mathcal D\tilde{Ξ}\;e^{iS[\tilde{Ξ}]/(h/2\pi)},
$$

and the exponent must be a pure number. That is the operational content of $[S]=[h]$: the ratio $2\pi S/h$ is an angle measured in radians, and a large action is a rapidly oscillating phase. The classical limit is the stationary-phase limit, in which the dominant configurations satisfy

$$
\delta S=0 ,
$$

so the classical equations of motion are the stationarity conditions of the integral and not of the density. **Nothing in this paragraph adds a term to the density.** It says which object the quantum weight and the classical limit are built from.

**The same dimension in another place.** The canonical commutator $[q,p]=i\frac{h}{2\pi}$ multiplies a length by a momentum, and a momentum times a length is an action. [Similitudes Between the Poisson Bracket and the Quantum Commutator](similitudes-between-the-poisson-bracket-and-the-quantum-commutator.html) reads the product $q_ip_j$ the same way. The identity $[S]=[h]$ is therefore not special to field theory: it is the dimension of the phase-space cell, written as an integral over spacetime.

**Where the constant does not enter.** No coefficient in the eight lines carries $h$ and none carries $\frac{h}{2\pi}$. The masses, the couplings, the vacuum expectation value and the mixing angles are free of both, and the density is a classical object. This is the corpus's statement that $h$ and $c$ are constants and not parameters: a parameter is a number that multiplies a row, and neither multiplies one. The constant of action enters when the density is integrated and the result is compared with a phase, and it enters again when loops are counted; neither entry changes a row.

## What the Integral Adds

**Four things, and none of them is a row.**

**A functional rather than a function.** $\mathcal L(x)$ depends on the fields and their first derivatives at one point; $S$ depends on the field configuration over the whole region. Two configurations that agree at a point and differ elsewhere have the same density there and different actions. The density is local and the action is global, and every statement about a functional — stationarity, convexity, the Legendre transform — belongs to the integral.

**A variational principle.** The equations of motion are the stationarity conditions of $S$ under variations that vanish on the boundary:

$$
\frac{\delta S}{\delta\tilde{Ξ}(x)}
=\frac{\partial\mathcal L}{\partial\tilde{Ξ}}
-\partial_\mu\frac{\partial\mathcal L}{\partial(\partial_\mu\tilde{Ξ})}
=0 .
$$

The right-hand side is local and the left-hand side is an integral. The density alone can be differentiated to the same expression, but only the action states what is held fixed at the boundary and why the boundary term is allowed to be dropped.

**A coupling to the phase.** The action is what the path integral exponentiates. No local density is exponentiated, and no local density has a stationary-phase limit in the sense above. This is the one place where the dimension of the action becomes a physical statement rather than a bookkeeping one: the ratio $2\pi S/h$ must be an angle.

**A global object with boundary data.** The value of $S$ depends on the region and on the boundary conditions; the density does not. Two Lagrangians that differ by a total derivative give the same equations of motion and different actions on a region with a boundary. [The Exact Gravitational Action](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html) makes the same point for the Gibbons–Hawking–York term, where the boundary term is not optional.

**What the integral does not add.** No parameter, because the integral is linear and carries no coefficient. No vertex, because the vertices are inside the curvatures. No field, because the measure integrates the fields the density is built from. And no row, because the only local term that integrates to something with no density counterpart is a total derivative, which is the subject of the next section. **The path-integral measure is a separate object**: it is a measure on field space, not the spacetime measure, and the Jacobian of a field redefinition in that measure is not a term of this article.

## Boundary Terms, the Theta Angle and the Zero of the Action

**A total derivative integrates to a surface term.** For any vector $V^\mu$,

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\,\partial_\mu V^\mu=\oint_{\partial\Omega}d\Sigma_\mu\,V^\mu ,
$$

so a term that is a total derivative contributes nothing to the equations of motion in the interior and contributes a boundary term to the action. The density's fourth census condition excludes such terms before the row count begins, and this is the reason: they add no piece to the physics of the interior. **The action is where the exclusion becomes visible as a boundary condition rather than as a deletion.**

**The one parameter that has no row is a property of the integral.** The vacuum angle multiplies the topological density,

$$
\mathcal L_\theta=\theta_{\mathrm{QCD}}\,\frac{g_s^{2}}{32\pi^{2}}
\sum_{a,\mu,\nu}\varepsilon_{\mu}\varepsilon_{\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu},
$$

and the density is a total derivative, $\sum_{\mu,\nu}\varepsilon_{\mu}\varepsilon_{\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}=\partial_\mu K^\mu_a$. So it is absent as a row, exactly as the census says, and present as a parameter. **But its integral need not vanish.** On a finite-action configuration the integral of the topological density is a count of quanta of action, the instanton number times $\frac{h}{2\pi}$, so in the standard normalisation

$$
\frac{1}{c}\int_{\Omega}d^{4}r_{\Phi}\;\frac{g_s^{2}}{32\pi^{2}}
\sum_{a,\mu,\nu}\varepsilon_{\mu}\varepsilon_{\nu}G_{a,\mu\nu}\tilde G_{a,\mu\nu}=\frac{h}{2\pi}\,n,
\qquad
S_\theta=\frac{h}{2\pi}\,\theta_{\mathrm{QCD}}\,n .
$$

The constant of action is carried explicitly, and the phase is $e^{2\pi iS_\theta/h}=e^{i\theta_{\mathrm{QCD}}n}$. The parameter is therefore an angle: $\theta_{\mathrm{QCD}}\to\theta_{\mathrm{QCD}}+2\pi$ multiplies the phase by $e^{2\pi i n}=1$ and changes nothing. **This is the sharpest illustration of the difference between the density and the action.** The density carries the parameter, the integral turns it into a topological integer, and only the action knows that the parameter is periodic. [Strong Field](strong-field-the-non-perturbative-corner.html) is where the instanton weight and the angle are used, and [What the List Omits](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html) is where the omission from the row count is stated.

**The zero of the action is not fixed by the density.** Adding a constant $\Lambda$ to $\mathcal L$ changes the action by $\Lambda\int_{\Omega}d^{4}r_{\Phi}/c$ and changes no equation of motion. The density's enumeration does not contain such a term, because the term is built from no field. In flat space the constant is a convention for the zero of energy; coupled to gravity it is the cosmological constant and it gravitates. [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) gives the ledger of what the frame does and does not fix. **So "the complete action" means complete at dimension four in the fields, and not complete in the zero.**

**Gauge fixing and ghosts.** The density is written in unitary gauge and contains neither a fixing term nor a ghost. An action used in a path integral is usually written in a covariant gauge, with a fixing term $-\frac{1}{2\zeta}(\partial_\mu A_{a,\mu})^{2}$ and a ghost term $-\partial_\mu\bar c_a D_\mu c_a$. These are not rows of the physical density: they are the price of a gauge in which the propagator exists, and they cancel in the path integral. **The choice of unitary gauge is available here and not above $M_{\mathrm{VR}}$**, because a broken phase has a physical field basis and an unbroken one has none, which is why the PMEFT action carries a fixing and its ghosts and this one does not.

## The Action of the Truncation and the Tower

**$S_{\mathrm{SM}}$ is the leading term of an effective action and not the whole of it.** The SMEFT action is

$$
S_{\mathrm{SMEFT}}=\frac{1}{c}\int d^{4}r_{\Phi}\left[\mathcal L_{\mathrm{SM}}^{(4)}
+\sum_{d\ge5}\sum_i\frac{C_i}{\Lambda^{d-4}}\,\mathcal O_i^{(d)}\right].
$$

**The tower leaves the dimension of the action alone.** An operator $\mathcal O_i^{(d)}$ has mass dimension $d$; its coefficient $C_i/\Lambda^{d-4}$ has dimension $4-d$; the product has dimension four, like every row of $\mathcal L_{\mathrm{SM}}^{(4)}$. So every term inside the bracket is a density of dimension four and the integral of each has the dimension of $h$. **The tower changes the value of $S$, not its dimension.** That is why the dimension of the action cannot be used to fix the cutoff: the cutoff is a scale inside a coefficient, and the coefficient is chosen to make the term dimension four.

**The truncation has an error, and the error is an integral.** The difference between $S_{\mathrm{SMEFT}}$ and $S_{\mathrm{SM}}$ is the integral of the tower; the first neglected term is dimension five, and its size relative to the leading term is the expansion parameter of [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html). **The action of the truncation is therefore the leading term of a series of actions, and the series is in the operators and not in the dimension.**

**The loop expansion is an expansion in the constant of action, and its terms carry that dimension.** The effective action begins

$$
\Gamma=S+\frac{h}{2\pi}\,\Gamma_1+\left(\frac{h}{2\pi}\right)^{2}\Gamma_2+\cdots,
$$

with $\Gamma_1$ dimensionless, so every term has the dimension of $h$. In a writing that sets $h$ at $2\pi$ the powers are absorbed into the loop counting and the statement is hidden; with the constant carried it is the statement that the loop expansion counts powers of the same unit that makes $S$ an action. **So the dimension of the action is not decoration: it is the expansion parameter of the quantum theory, and the classical action is its zeroth term.**

**The other actions of the corpus are the same construction.** Above $M_{\mathrm{VR}}$, [The $\mathrm{SU}(4)$ Action](the-su4-action-of-the-relativistic-quantum-case-eleven-pfeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html) integrates the PMEFT density, with the same $d^{4}r_{\Phi}$ and the same dimension; the frame actions replace $d^{4}r_{\Phi}$ by $\sqrt{|g|}\,d^{4}r_{\Phi}$, which is dimensionless in the same way because $\sqrt{|g|}$ carries the Jacobian. **What differs between them is the integrand and the measure, not the definition of $S$.**

## What the Integral Does Not Change

**Every count of the density is a count of the integrand, and the table says so line by line.**

| Quantity | In the density | In the action | Why the number is the same |
|---|---|---|---|
| terms | $47$ | $47$ | the integral of a sum of $47$ terms is a sum of $47$ integrals |
| Proca rows | $2$ | $2$ | rows $48$ and $49$ are integrated with line 3 |
| rows, total | $49$ | $49$ | the two counts above add to the same total |
| vertices | $53$ | $53$ | the vertices sit inside four curvatures; one curvature squared is one integral |
| blocks | $20$ | $20$ | a block is a set of rows closed under the gauge symmetry, and the integral preserves the grouping |
| parameters | $19$ | $19$ | the integral carries no coefficient, so no number is introduced or removed |
| integrals | — | $1$ (or $8$ by line) | linearity: one integral of the sum, or the sum of eight integrals |
| measure | — | $1$ factor $d^{4}r_{\Phi}/c$ | one integration over one region, four lengths divided by $c$ |
| dimension of each term | $ML^{-1}T^{-2}$ | $ML^{2}T^{-1}$ | the measure contributes $L^{4}$ and the conversion $TL^{-1}$, so $L^{3}T$, which is the dimension of $h$ |

**The one entry that changes is a dimension, and it changes by the measure.** Everything that counts pieces is untouched; the only thing the integral does is multiply by $d^{4}r_{\Phi}/c$ and sum, and the only consequence is that a density becomes an action, which is the density times $L^{3}T$.

**The row count is closed under integration.** A closed list of forty-nine rows whose pieces are all dimension four integrates to a closed list of forty-nine integrals; there is no term of the action that is not the integral of a row or of a total derivative. **A reader who wants to enumerate the action enumerates the density and writes an integral sign in front.**

## Five Checks

**1. The counting check.** Forty-seven terms in the display, two Proca rows outside it, twenty blocks, fifty-three vertices, nineteen parameters. Integrate term by term, and the same five numbers come out. Any integration that changed one of them would have to add or remove a term, and linearity forbids both.

**2. The dimensional check.** $[\mathcal L]=ML^{-1}T^{-2}$, $[d^{4}r_{\Phi}]=L^{4}$ and $[1/c]=TL^{-1}$, so $[S]=ML^{2}T^{-1}=\left[\frac{h}{2\pi}\right]=[h]$ and the exponent $2\pi S/h$ is a pure number. Read without the $1/c$ the integral is $ML^{3}T^{-2}$, an action times a velocity, which is an energy times a length and a mass times a velocity squared times a length. **If the density had dimension three or five the check would fail and the theory would not be renormalisable at dimension four**, which is the same statement the census makes by counting.

**3. The invariance check.** A gauge transformation is a field redefinition at each point, and the density is a scalar under it. The integral of a scalar over a region with a fixed metric is a scalar, because the measure is invariant. **Global symmetries integrate the same way**: a total derivative of a current integrates to a surface term, and that is Noether's theorem read as a statement about the action.

**4. The boundary check.** Two densities that differ by $\partial_\mu V^\mu$ have the same equations of motion and different actions on a bounded region. So the action is the object that carries the boundary data, and the density is not. The theta angle is the case where the difference is a parameter rather than a nuisance.

**5. The reproduction check.** The action reproduces the density's own results: the eight-line display integrates to the Standard Model action whose Feynman rules are the fifty-three vertices, whose parameters are the nineteen, and whose zeroth-order term in the constant of action is the classical theory. **The loop terms are the corrections, and they are ordered by the same unit that $S$ is measured in.**

## Summary

**The answer, once more.**

$$
S\equiv\frac{1}{c}\int d^{4}r_{\Phi}\,\mathcal L,
\qquad
[S]=\text{action}=\left[\frac{h}{2\pi}\right]=[h],
\qquad
[\mathcal L]=ML^{-1}T^{-2},\quad[d^{4}r_{\Phi}]=L^{4},\quad[1/c]=TL^{-1},\quad ML^{-1}T^{-2}\cdot L^{3}T=ML^{2}T^{-1}.
$$

**The density is the integrand and the action is the integral, and the difference is exactly the density times a four-volume, divided by $c$, over one region.** The counts belong to the density: forty-seven terms, fifty-three vertices, twenty blocks and nineteen parameters, with two Proca rows outside the display at dimension four in unitary gauge. **The dimension belongs to the action**: it is the unit in which $h$ is quoted, the exponent of the path integral is $2\pi S/h$, and the classical limit is $\delta S=0$. **What the integral adds is a functional, a variational principle, a phase and a boundary; what it does not add is a row.** The tower above dimension four adds integrals of operators of dimension $d$ with coefficients of dimension $4-d$, so it changes the value of the action and leaves its dimension alone; the vacuum angle adds no row and changes the action by $\frac{h}{2\pi}\theta_{\mathrm{QCD}}n$; and the zero of the action is fixed by no density term at all.

**Read without the $1/c$.** The integral itself, $\int d^{4}r_{\Phi}\,\mathcal L=c\,S$, then carries $ML^{3}T^{-2}$: an action times a velocity, an energy times a length, a mass times a velocity squared times a length. **The $1/c$ is what buys the missing time**, and it is the only thing between a joule-metre and a joule-second.

**One sentence.** The Standard Model's content is the density, and the Standard Model's physics is the action — the same forty-nine rows, raised to a phase by one integration.

## Notation

| Symbol | Meaning |
|---|---|
| $S$ | the action, $\frac{1}{c}$ times the integral of the density over a region $\Omega$ |
| $S_{\mathrm{SM}}$ | the action of the dimension-four truncation, in unitary gauge |
| $S_{\mathrm{SMEFT}}$ | the effective action, the integral of the density plus the tower |
| $\tilde{Ξ}$ | the generic field, the algebra-valued configuration the action is evaluated on; $S[\tilde{Ξ}]$ is the functional |
| $\mathcal L_{\mathrm{SM}}^{(4)}$ | the broken-phase density, dimension $ML^{-1}T^{-2}$ |
| $d^{4}r_{\Phi}$ | the measure read on the material sector, $dr'_{t}\,dr_{x}\,dr_{y}\,dr_{z}$, the four coordinates of $\tilde R_\Phi$, dimension $L^{4}$; the action carries $1/c$ beside it, and $d^{4}r_{\Phi}/c$ is the four-volume of dimension $L^{3}T$ |
| $\int d^{4}r_{\Phi}\,\mathcal L$ | the integral before the $1/c$, equal to $c\,S$; dimension $ML^{3}T^{-2}$, an action times a velocity, an energy times a length, a mass times a velocity squared times a length |
| $\tilde R_\Phi$ | the material four-position, $i r'_{t}\,e_t+\vec r_\Phi$, four lengths; $r'_{t}=c\,t'$ is the temporal coordinate |
| $c$ | the local speed of light, $TL^{-1}$; the conversion between $r'_{t}$ and $t'$, and the factor in front of the integral |
| $\Omega$, $\partial\Omega$ | the integration region and its boundary |
| $\theta_{\mathrm{QCD}}$ | the vacuum angle, a parameter with no row |
| $n$ | the instanton number, the integer that counts quanta of action in the integral of the topological density, $\frac{1}{c}\int d^{4}r_{\Phi}\,\frac{g_s^{2}}{32\pi^{2}}\sum\varepsilon\varepsilon G\tilde G=\frac{h}{2\pi}n$ |
| $\Gamma$ | the effective action, $S+\frac{h}{2\pi}\Gamma_1+\cdots$ |
| $h$, $\frac{h}{2\pi}$ | the constants of action, $ML^{2}T^{-1}$ each; $[S]=\left[\frac{h}{2\pi}\right]=[h]$; neither is set to one and neither is given a private name |

## Further Reading

- [The Complete Lagrangian Density of the Standard Model: Forty-Seven Terms, Fifty-Three Vertices, Twenty Blocks and Nineteen Parameters](the-census-in-one-display-forty-seven-terms-fifty-three-vertices-twenty-blocks-and-nineteen-parameters.html) — the integrand, written once and counted.
- [The Audit: Every Constant Against Every Piece](the-audit-every-constant-against-every-piece.html) — the same content read by rows.
- [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-standard-model.html) — the measure with $\sqrt{|g|}$, and what the frame does to the ledger.
- [The Exact Gravitational Action: The Functional, the Boundary Term and the Variation](the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation.html) — the case where the boundary term is not optional.
- [Strong Field](strong-field-the-non-perturbative-corner.html) — the instanton weight $e^{i\theta_{\mathrm{QCD}}n}$ and the non-perturbative corner.
- [What the List Omits: Ghosts, the Theta Term, Neutrino Mass and Gravity](what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity.html) — why the angle is a parameter and not a row.
- [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html) — the tower, and why the truncation comes first.
- [The $\mathrm{SU}(4)$ Action of the Relativistic Quantum Case](the-su4-action-of-the-relativistic-quantum-case-eleven-pfeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html) — the same construction above $M_{\mathrm{VR}}$.
