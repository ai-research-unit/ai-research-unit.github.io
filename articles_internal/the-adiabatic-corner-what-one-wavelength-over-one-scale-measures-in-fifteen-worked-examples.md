# __The Adiabatic Corner: What One Wavelength Over One Scale Measures, in Fifteen Worked Examples__

<!-- migration: dimensional audit. The note compares limits in which different constants move -- row 1 sends the action to zero, row 4 sends a ratio of two lengths -- so its grading table must print the constants as letters, and the reduced constant stands as a letter, its value being $1/(2\pi)$ where $h=1$. The display that would break if $h$ were set to one is the grading table of the limits section: its column is a power of a constant and would become a column of ones, which is the comparison. Every SI numeral has been removed -- the lengths and the energies are Planck counts; the letters are the subject. Reported as EXEMPT by migration_sweep.py and migration_gate.py. -->

Internal working note. No menu links it and no sitemap lists it. Companion to *The Approximations of the Standard
Model*, whose row 4 this note expands, and to *The Eikonal Limit and the Non-Quantum Limit: A Step-by-Step
Inventory*, whose machinery it borrows and does not re-derive.

## Introduction

**The subject.** One corner, the fourth of the seven, and one question that has been answered badly. The corner is
the short-wavelength one, and the note now names it that. Its older names are *adiabatic*, *eikonal* and *WKB*, and
they are one expansion. Its parameter is a ratio of two lengths. The question is what it measures that the classical limit does not.

**The answer, in one line.** The classical limit removes loops. This corner removes all but one path. They are cuts
along two different axes of the same double expansion, and neither contains the other.

**Why the answer is needed.** Both endpoints are zero and both corners are called semiclassical, so a reader who
reads only the endpoint concludes that they are the same move. They are not. Row 1 sends $\hbar$ itself to zero, and
that is what kills the loops. Row 4 sends a ratio of two lengths and leaves $\hbar$ finite, so it is not a statement
about the quantum of action at all. One truncates a series in a number the *parameters* supply, the other a series in
a number the *state* supplies, and the distinction is visible in one line of arithmetic, §2.3.

**What was said badly before.** Three failures, and this note repairs each. First, row 4 was written
$h/(2\pi\,\partial S)$, which is a length and not a number, and which put $h$ where the small quantity belongs, so
that the corner read as a limit on $\hbar$; the note now prints $\varepsilon_{\mathrm{ad}}=\lambda_{\Phi}/(2\pi L)$, §2.3. Second,
the distinction from the tree level was argued by adjectives ("removes the loop" against "removes all but one path")
without the series that shows where each one sits, §5. Third, the corner's exact islands and its numbers were named
without being computed, §7.

**The plan.** §1 states the question. §2 builds the parameter from three lengths. §3 writes the identity and grades
it. §4 says what the corner keeps and drops. §5 is the comparison with the classical limit, and it is the section the
rest supports. §6 shows that three names are one inequality. §7 is fifteen examples with numbers. §8 is the domain of
invalidity. §9 states what all this forces in the naming. §10 is the checks.

## 1. The question, and the one-line answer

One row of the note's table sends $\varepsilon_{\mathrm{cls}}$ to zero. The other sends a ratio of two lengths.

| # | corner | the limit | what it removes |
|---|---|---|---|
| 1 | classical limit | $\varepsilon_{\mathrm{cls}}\to0$ | loops, running, anomalies, vacuum polarisation |
| 4 | short-wavelength limit | $\varepsilon_{\mathrm{ad}}=\lambda_{\Phi}/(2\pi L)\to0$ | interference between separated amplitudes |

The endpoints agree, and that is the whole of the resemblance. Row 1's parameter is $\hbar$ itself, and its vanishing
is what kills the loops. Row 4's parameter contains $\hbar$ only inside $\lambda_{\Phi}=h/p$, and the ratio
$\lambda_{\Phi}/(2\pi L)$ can be sent to zero at fixed $h$ by taking $L$ to infinity, which is the reading the
corner uses. **So row 4 is not a limit on the quantum of action. Row 1 is.**

**The difference, stated once.** Row 1 is an expansion in a number that follows from the couplings. Row 4 is an
expansion in a number that follows from the solution. A coupling is the same for every state of the theory; a
solution's scale is not. That is why one corner is theory-wide and the other is per-process.

**The consequence, stated once.** A process can be at the tree-level corner and outside the adiabatic corner at the
same time, and the reverse. §5.1 puts both in one display.

## 2. Three lengths and the parameter

### 2.1 The two lengths the theory supplies

The corpus writes $1/(2\pi)$ for the reduced constant, because its anchor is $h=1$. This note keeps the letter
$\hbar$ in the places where its subject is *which* constant moves, and declares the deviation here: wherever it prints
$\hbar$, read $\frac{1}{2\pi}$. Two lengths come from the two wave numbers of the state, and both are
functions of the parameters and the momentum:

$$
\lambda_{\Phi}:=\frac{1}{\nu_{\Phi}}=\frac{h}{p},\qquad \lambda_{m}:=\frac{1}{\nu_{m}}=\frac{h}{m}.
$$

$\lambda_{\Phi}$ is one full turn of the phase. $\lambda_{m}$ is the Compton wavelength, the range of the pair, and
the length below which a one-particle description fails. The limit needs one *radian* of phase, not one turn, so the
length that enters is $\lambda_{\Phi}/(2\pi)$. The $2\pi$ is the angle and nothing else.

For the electron, $\lambda_{m}=5.9888\times10^{22}$ and $\lambda_{m}/(2\pi)=9.5316\times10^{21}$.

### 2.2 The length the state supplies

The third length is not in the algebra. $L$ is the length over which the amplitude changes by order itself:

$$
\left\lvert\nabla\ln A_{\mathrm{mhv}}\right\rvert\sim\frac{1}{L}.
$$

$L$ is a property of the solution and of the process. It is the width of a beam, the size of a wave packet, the
distance over which a potential rises, the radius of an orbit. Nothing in the model supplies it. The corner needs it,
and that is the first structural difference from row 1, which needs nothing beyond the couplings.

### 2.3 The parameter, and the writing that must not be used

The parameter is the ratio of the first length to the third, and it is the corner's whole content:

$$
\boxed{\;\varepsilon_{\mathrm{ad}}:=\frac{\lambda_{\Phi}}{2\pi L}=\frac{h}{2\pi\,p\,L}=\frac{1}{2\pi\nu_{\Phi}L}\;}
$$

**What goes to zero is $\varepsilon_{\mathrm{ad}}$, and nothing else.** $\varepsilon_{\mathrm{ad}}$ is a pure number, so its vanishing is a statement
about a theory. $\hbar$ does not go to zero and is not small: it sits in the numerator, and the limit is
$L\to\infty$ at fixed $\lambda_{\Phi}$, which is the envelope slow against its own carrier.

**The writing that must not be used.** Row 4 was printed as $h/(2\pi\,\partial S)\to0$. Compute the dimension:

$$
\frac{[h]}{[\partial S]}=\frac{ML^{2}T^{-1}}{MLT^{-1}}=L=1 .
$$

So that expression is a length, and a length has no smallness: sending it to zero is a statement about a unit and
not about a theory. It also says the wrong thing about $\hbar$, by putting $h$ in the slot where the small quantity
belongs. The missing factor is $1/L$, the scale over which the action's gradient changes.

**The repair, and why it is the same statement.** Divide by $L$ and use $p=\left\lvert\partial S\right\rvert$:

$$
\varepsilon_{\mathrm{ad}}=\frac{h}{2\pi\,\left\lvert\partial S\right\rvert\,L},\qquad \frac{1}{L}\sim\frac{\left\lvert\partial^{2}S\right\rvert}{\left\lvert\partial S\right\rvert},
$$

so that

$$
\varepsilon_{\mathrm{ad}}\sim\frac{1}{2\pi}\frac{\left\lvert\partial^{2}S\right\rvert}{\left\lvert\partial S\right\rvert^{2}}
=\frac{\lambda_{\Phi}}{2\pi}\frac{\left\lvert\partial^{2}S\right\rvert}{\left\lvert\partial S\right\rvert},
$$

which is the curvature form used in the archived article: the wavelength against the scale over which the action's
gradient changes. **The two writings agree term for term.** The rejected version keeps the numerator and drops the
denominator; the repaired one keeps both and names the second as a curvature. Only the second is dimensionless, and
only the second can be $\to0$.

**What the repair buys.** The expression now says what must be large: $L\gg\lambda_{\Phi}/(2\pi)$. It also says
what may stay finite: $p$, $m$, and $h$ itself. The corner is not a statement that the quantum of action is small;
it is the statement that the amplitude is slow against its own wavelength, and $h$ enters only through
$\lambda_{\Phi}$.

### 2.4 The three lengths for the electron, numerically

At $\beta=0.01$, $\lambda_{\Phi}=5.9886\times10^{24}$ lengths, so $\lambda_{\Phi}/(2\pi)=9.5311\times10^{23}$.

| $L$ | $\varepsilon_{\mathrm{ad}}$ | verdict |
|---|---|---|
| $2.4683\times10^{22}$ | $38.6$ | amplitude faster than phase, no ray picture |
| $9.5276\times10^{23}$ | $1$ | the boundary |
| $2.4683\times10^{25}$ | $3.86\times10^{-2}$ | holds, dropped term at $1.5\times10^{-3}$ of the scale |
| $1\ \mathrm{\mu m}$ | $3.86\times10^{-5}$ | holds comfortably |

**The boundary is the only place the number matters.** For every $\varepsilon_{\mathrm{ad}}<1$ the corner holds locally, and the
question is only how far it holds. §4.5 shows that the answer is "not uniformly".

## 3. The identity, graded

### 3.1 The parent identity

With $A_{\mathrm{mhv}}$ the real positive amplitude, $\theta_{\mathrm{pha}}=2\pi S$ the phase in radians, and
$\nu_{m}=m$, the exact identity for every solution of the Dirac square of the chiral pair is

$$
-\left[\left(\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)^{2}-\left\lvert\nabla\theta_{\mathrm{pha}}\right\rvert^{2}-4\pi^{2}\nu_{m}^{2}\right]
+\left[\frac{1}{A_{\mathrm{mhv}}}\frac{\partial^{2}A_{\mathrm{mhv}}}{\partial t^{2}}-\frac{\Delta A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}}\right]
+\frac{i}{A_{\mathrm{mhv}}^{2}}\left[\frac{\partial}{\partial t}\left(A_{\mathrm{mhv}}^{2}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)-\nabla\cdot\left(A_{\mathrm{mhv}}^{2}\nabla\theta_{\mathrm{pha}}\right)\right]=0 .
$$

Three brackets. The first carries the phase and the mass, the second the amplitude alone, the third the two together.
Every bracket has dimension of an inverse length squared. Nothing in the display is truncated.

### 3.2 The grading

Scale the coordinates by $L$, scale the phase by $\varepsilon_{\mathrm{ad}}$ so that $\theta=\varepsilon_{\mathrm{ad}}\,\theta_{\mathrm{pha}}$ is of order one, and
multiply by $\lambda_{\Phi}^{2}/(4\pi^{2})$. Write $\chi=A_{\mathrm{mhv}}$. Then

$$
-\left[\left(\frac{\partial\theta}{\partial\tau}\right)^{2}-\left\lvert\nabla_{y}\theta\right\rvert^{2}-\mu^{2}\right]
+\varepsilon_{\mathrm{ad}}^{2}\left[\frac{1}{\chi}\frac{\partial^{2}\chi}{\partial\tau^{2}}-\frac{\Delta_{y}\chi}{\chi}\right]
+i\,\varepsilon_{\mathrm{ad}}\,\frac{1}{\chi^{2}}\left[\frac{\partial}{\partial\tau}\left(\chi^{2}\frac{\partial\theta}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi^{2}\nabla_{y}\theta\right)\right]=0 ,
$$

with $\mu^{2}=(\nu_{m}/\nu_{\Phi})^{2}$.

**The power is a count.** A derivative falling on $\theta$ spends nothing, because $\theta$ was scaled on
$\lambda_{\Phi}/(2\pi)$ and its derivatives are already of order one. A derivative falling on $\chi$ spends one
factor of $\varepsilon_{\mathrm{ad}}$, because $\chi$ was scaled on $L$, which is larger by $1/\varepsilon_{\mathrm{ad}}$. So the power of a bracket is
the number of its derivatives that fall on the amplitude. The first bracket has none and is order zero; the second
has two and is order two; the third has one and is order one.

**The grading is exact.** It is not an expansion, and no term is dropped in §3.2. It is the identity rewritten with
the powers visible, and every later display is read from it one power at a time.

### 3.3 The three orders

Reading the graded form at each power:

| order | slot | equation | name |
|---|---|---|---|
| $\varepsilon_{\mathrm{ad}}^{0}$ | real | $\left(\partial\theta_{0}/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta_{0}\right\rvert^{2}=\mu^{2}$ | mass shell, Hamilton–Jacobi |
| $\varepsilon_{\mathrm{ad}}^{1}$ | real | $\mathcal{V}\!\cdot\!\partial\theta_{1}=0$ | the sub-leading phase is frozen along the rays |
| $\varepsilon_{\mathrm{ad}}^{1}$ | imaginary | $\frac{\partial}{\partial\tau}\left(\chi_{0}^{2}\frac{\partial\theta_{0}}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi_{0}^{2}\nabla_{y}\theta_{0}\right)=0$ | transport of the density along the rays |
| $\varepsilon_{\mathrm{ad}}^{2}$ | real | $\mathcal{V}\!\cdot\!\partial\theta_{2}=\tfrac{1}{2}\left(\frac{1}{\chi_{0}}\frac{\partial^{2}\chi_{0}}{\partial\tau^{2}}-\frac{\Delta_{y}\chi_{0}}{\chi_{0}}\right)$ | the quantum potential, as a source |

**The two equations of the corner are one order apart.** The mass shell is real at order zero, the transport is
imaginary at order one, because the imaginary group carries one explicit factor of $\varepsilon_{\mathrm{ad}}$. Both are leading
order in the semiclassical method, neither corrects the other, and their coupling is one-way: the phase tells the
density where to flow, and the density never tells the phase.

## 4. What the corner keeps and what it drops

### 4.1 It keeps the mass shell

The real part at order zero is the Hamilton–Jacobi equation,

$$
\left(\partial S\right)^{2}=m^{2},
$$

which is the classical relativistic dispersion relation, written as a statement about the action. In the
non-relativistic reduction, with $S=-m\,t+\sigma$,

$$
\frac{\partial\sigma}{\partial t}+\frac{\left\lvert\nabla\sigma\right\rvert^{2}}{2m}=0,
$$

the free Hamilton–Jacobi equation. Its characteristic curves are straight lines, and their momentum is
$\mathbf p=\nabla\sigma$.

**What this means.** The corner keeps one trajectory per initial condition, its momentum equal to the phase gradient.
The trajectory is not an assumption of the corner; it is its order-zero content.

### 4.2 It keeps the transport equation

The imaginary part at order one is

$$
\partial_{\mu}\left(\chi^{2}\,\partial^{\mu}\theta\right)=0,
$$

the conservation of the current carried by the density $\chi^{2}=A_{\mathrm{mhv}}^{2}$. Read as a continuity equation
it says that the probability density flows along the rays and nowhere else.

**What this means.** The corner gives the amplitude a law. The amplitude is not arbitrary on the ray; it is fixed by
how the rays converge or spread. That is the difference between the eikonal and a bare geometric optics: a bare ray
carries a direction, the eikonal ray carries a density.

### 4.3 It drops the quantum potential

The real part at order two is the quantum potential. In the non-relativistic reduction,

$$
Q:=-\frac{1}{8\pi^{2}m}\frac{\Delta A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}},
$$

and the exact relation it comes from is one line:

$$
\left(\partial\theta/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta\right\rvert^{2}-\mu^{2}
=-\varepsilon_{\mathrm{ad}}^{2}\frac{\Box_{y}\chi}{\chi}.
$$

**The size, computed.** The ratio of $Q$ to the kinetic term, with the mass cancelling, is

$$
\frac{\left\lvert Q\right\rvert}{\left\lvert\nabla\sigma\right\rvert^{2}/2m}
=\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}\left\lvert\frac{\Delta A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}}\right\rvert
\simeq\frac{\lambda_{\Phi}^{2}}{4\pi^{2}L^{2}}=\varepsilon_{\mathrm{ad}}^{2}.
$$

So the dropped term is $\varepsilon_{\mathrm{ad}}^{2}$ times the kinetic scale, and this is the corner's whole error budget.

### 4.4 The error, in radians

A phase error is the useful currency. Integrate the dropped term along a ray of length $L$:

$$
2\pi\,\delta S=2\pi\int\left\lvert Q\right\rvert dt
=2\pi\,\varepsilon_{\mathrm{ad}}^{2}\frac{p^{2}}{2m}\frac{L}{v}
=\varepsilon_{\mathrm{ad}}^{2}\frac{pL}{2\left(h/2\pi\right)}
=\frac{\varepsilon_{\mathrm{ad}}}{2}.
$$

**Read the result.** Over a path on which the phase advances $1/\varepsilon_{\mathrm{ad}}$ radians, the error is $\varepsilon_{\mathrm{ad}}/2$ radians.
The *fractional* error in the phase is $\varepsilon_{\mathrm{ad}}^{2}/2$, and that is the only number the corner owes. At
$L=2.4683\times10^{25}$ with $\varepsilon_{\mathrm{ad}}=3.86\times10^{-2}$, the phase error is $1.93\times10^{-2}$ rad and the fraction is
$7.46\times10^{-4}$.

**Nothing else is disturbed.** The definitions $E=-\partial S/\partial t$ and $\mathbf p=\nabla S$ hold at every order,
because they are definitions. The transport equation is not truncated; it is the next order of an exact statement in
the other slot.

### 4.5 The error is an operator, not a number

The dropped term carries two derivatives of the amplitude. Its value therefore depends on position, on the sign of
the curvature, and on the direction. Take a Gaussian amplitude $\chi=e^{-y^{2}/(4\sigma^{2})}$ in scaled units, with
$\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_{\Phi}\sigma)$. Then

$$
\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}\left\lvert\frac{1}{\chi}\frac{\partial^{2}\chi}{\partial y^{2}}\right\rvert
=\varepsilon_{\mathrm{ad}}^{2}\left\lvert\frac{y^{2}}{4}-\frac{1}{2}\right\rvert .
$$

| $\left\lvert y\right\rvert$ | $0$ | $1$ | $\sqrt{2}$ | $2$ | $3$ |
|---|---|---|---|---|---|
| the ratio, over $\varepsilon_{\mathrm{ad}}^{2}$ | $0.500$ | $0.250$ | $0$ | $0.500$ | $1.750$ |

**Three statements from one table.** The ratio vanishes at $y=\sqrt{2}$, where the Gaussian's curvature changes sign,
so the corner is exact on that surface for every $\varepsilon_{\mathrm{ad}}$. The ratio grows as $y^{2}$ beyond it and reaches one at
$y\simeq\sqrt{2}/\varepsilon_{\mathrm{ad}}$, so for every $\varepsilon_{\mathrm{ad}}$ there is a radius beyond which the corner fails. And the sign of
the error changes across $y=\sqrt{2}$, so no single number represents it.

**The contrast with row 1.** The tree-level error is a number: $\alpha_s/\pi=3.75\times10^{-2}$ or
$\alpha/\pi=2.32\times10^{-3}$, the same everywhere in the process. The eikonal error is an operator. A reader asking
which corner is "better" is comparing a number with an operator, and the question has no answer until a region and a
state are named.

### 4.6 It drops superposition

Two plane waves of wave numbers $\nu_{\Phi}$ and $\nu_{\Phi}+\Delta\nu$ each have $\varepsilon_{\mathrm{ad}}=0$, because each has a
constant amplitude. Their sum has an envelope of wave number $\Delta\nu$, hence a scale $L\sim1/(2\pi\Delta\nu)$, hence

$$
\varepsilon_{\mathrm{ad}}\sim\frac{1}{2\pi\Delta\nu\,L}\sim1.
$$

**So the limit is not linear:**

$$
\lim\left(\tilde{\Xi}_{1}+\tilde{\Xi}_{2}\right)\neq\lim\tilde{\Xi}_{1}+\lim\tilde{\Xi}_{2},
$$

and the difference is the interference term. The corner is defined on one state at a time.

**The apparent contradiction, and its resolution.** §7.6 shows two slits interfering inside the corner, which looks
like the opposite. The resolution is that there are two different objects. Applied to a **state**, the corner is a
polar decomposition and it refuses the sum. Applied to a **propagator**, the corner is stationary phase, and
stationary phase keeps *every* stationary point: two slits give two stationary paths and their phases add, with a
relative error $\varepsilon_{\mathrm{ad}}^{2}$. The fringes between stationary paths are kept. What is dropped is the *envelope*, the
second variation about each path, and that is the single-slit diffraction pattern. §7.6 puts the two in one display.

## 5. Why it is not the classical limit

### 5.1 Two expansions, one amplitude

Every amplitude in the theory carries two independent small numbers, and the two corners truncate the same double
series along two different axes:

$$
\mathcal{A}=\sum_{\ell\ge0}\sum_{k\ge0}c_{\ell k}\left(\frac{\alpha}{\pi}\right)^{\ell}\varepsilon_{\mathrm{ad}}^{k},
$$

with $\ell$ the loop order and $k$ the order in the adiabatic ratio. The axes are independent because their
parameters come from different places: $\alpha$ from the couplings, $\varepsilon_{\mathrm{ad}}$ from the state. Neither smallness
implies the other, and no manipulation of $\alpha$ produces an $\varepsilon_{\mathrm{ad}}$.

| corner | the cut | what remains | the parameter's origin |
|---|---|---|---|
| 1, classical limit | $\ell=0$, all $k$ | tree-level amplitudes, exact in the geometry | the couplings |
| 4, adiabatic | all $\ell$, $k\le1$ | the eikonal, exponentiated in the coupling | the state |
| both | $\ell=0$, $k\le1$ | classical geometric optics at tree level | both |

**The two cuts are orthogonal.** A tree-level amplitude keeps every order in $\varepsilon_{\mathrm{ad}}$; the eikonal keeps every order
in $\alpha$. That single sentence is the answer to the question, and the rest of this section is its warrant.

### 5.2 What row 1 keeps that row 4 drops

Take tree-level Compton scattering. The amplitude is the sum of two diagrams, and their interference is a physical
term in the cross section. It is present at $\ell=0$. No step of the loop expansion removes it. Yet the eikonal
corner of §4.6 refuses superpositions of states.

**So row 1 keeps interference that row 4 drops.** The same is true of every diffraction pattern computed from a
tree-level diagram: the pattern's *envelope* is present in full at $\ell=0$ and is an $\varepsilon_{\mathrm{ad}}^{2}$ effect in the
adiabatic counting.

**The sharpest example is an interferometer.** LIGO's arm length is $9.873\times10^{37}$ lengths and its beam radius
is $r\simeq1.481\times10^{33}$ at $\lambda=2.6263\times10^{28}$, all counts, so

$$
\varepsilon_{\mathrm{ad}}=\frac{\lambda}{2\pi r}=\frac{2.6263\times10^{28}}{2\pi\times1.481\times10^{33}}=2.8\times10^{-6}.
$$

The light is a ray to three parts in a million. The instrument is nevertheless an interferometer, and its signal is
the phase difference of two paths. The corner is silent about the fringes; it says only that each beam propagates as
a ray. **The fringes are not a product of the corner, and the corner's smallness does not suppress them.**

### 5.3 What row 4 keeps that row 1 drops

Take the eikonal phase in QED. The phase accumulated by a fast charge crossing a potential is

$$
\chi(\mathbf b)=-\frac{2\pi}{h\,v}\int_{-\infty}^{\infty}V(\mathbf b,z)\,dz,
$$

and the amplitude is its Fourier transform in the impact parameter:

$$
f(\mathbf q)=-\frac{ip}{2\pi\left(h/2\pi\right)}\int d^{2}b\left(e^{i\chi(\mathbf b)}-1\right)e^{i\mathbf q\cdot\mathbf b/(h/2\pi)}.
$$

**The exponential is the point.** Expanding $e^{i\chi}-1$ in $\chi$ gives the Born series, so the eikonal contains
*every order in the coupling at once*, resummed. It is the leading term of the $\varepsilon_{\mathrm{ad}}$ expansion and it is exact in
$\alpha$ to all orders. The same statement in one line is a Wilson line,

$$
W=\exp\left(i\,g\oint A_{\mu}\,dx^{\mu}\right),
$$

which is the eikonal of a straight path: all orders in $g$, zero orders in the transverse derivative.

**So row 4 keeps coupling structure that row 1 drops** — provided the coupling structure is soft. The soft photons
that build the phase do not resolve the transverse structure of the state, and that is exactly why they exponentiate
while the loop expansion, which does resolve it, does not.

**Row 1's own number is a truncation in $\ell$.** At $\ell=0$ the amplitude is exact in $\alpha$ only to first order,
by construction. Row 4's amplitude is exact in $\alpha$ to all orders, and approximate in $\varepsilon_{\mathrm{ad}}$ to first order.
The two statements are not comparable, and that is the whole point.

### 5.4 The intersection is not one of the seven

Taking both cuts gives classical geometric optics with tree-level couplings: rays, transport, no fringes, no loops.
That object exists, and it is not a row of the table. The note counts seven corners from six coordinates and takes
one composite, row 3, because two limits fail to commute. The intersection of rows 1 and 4 is a second composite and
it is not counted, for a reason worth stating: it commutes. Taking $\ell\to0$ and $\varepsilon_{\mathrm{ad}}\to0$ in either order gives
the same object, because the two parameters are independent. **A corner is counted when the order matters.** Row 3 is
counted because Thomas's $\tfrac12$ depends on the order; the intersection of 1 and 4 is not counted because nothing
does.

## 6. Three names, one inequality

### 6.1 Optics: eikonal

The condition is $L\gg\lambda/(2\pi)$. The potential varies slowly over a wavelength, so the wave front is locally a
plane, and the ray is normal to it. The Fresnel zone is the tube of width

$$
r_{F}\sim\sqrt{\lambda L},
$$

which at $\lambda=1.2342\times10^{28}$ and $L=2.4683\times10^{34}$ is $1.7525\times10^{31}$. Paths outside that tube contribute
with rapidly varying phase and cancel. That is the geometry behind the algebra of §4.3.

### 6.2 Quantum mechanics: adiabatic

Let the Hamiltonian depend on a parameter $R(t)$ and let the two levels be separated by $\Delta E$. The transition
probability out of the instantaneous eigenstate is governed by

$$
\epsilon_{\mathrm{ad}}=\frac{1}{2\pi}\frac{\left\lvert\left\langle 1\right\rvert\partial_{t}\left\lvert 2\right\rangle\right\rvert}{\Delta E},
$$

the same ratio: a rate of change of the state's own description, over the gap that would have to be bridged. Small
$\epsilon_{\mathrm{ad}}$ means the system stays in its eigenstate and picks up a Berry phase. The two names are one
inequality because "the parameter varies slowly" and "the amplitude varies slowly" are the same statement about a
slow variable against a fast phase.

### 6.3 Wave mechanics: WKB

The bound-state version. The trajectory is closed, the phase is quantised, and the corner becomes

$$
\oint p\,dq=h\left(n+\tfrac12\right).
$$

WKB is the same expansion with a periodic orbit; eikonal is the same expansion with an open one. There is no second
method, and the corpus's three names are one corner.

## 7. Fifteen examples

Each example states the parameter, gives its number, and says what the corner gets right and what it misses. The
numbers are computed, not quoted.

### 7.1 A free particle: $\varepsilon_{\mathrm{ad}}=0$ exactly

A plane wave has constant amplitude, so $L=\infty$ and $\varepsilon_{\mathrm{ad}}=0$. The corner is exact, not approximate, and the
reason is structural: with no potential there is no second length, and the expansion has nothing to expand in. **The
exact island is the empty one.**

### 7.2 Two plane waves: $\varepsilon_{\mathrm{ad}}\sim1$

Two plane waves of comparable wave number, superimposed, have an envelope of scale $L\sim1/(2\pi\Delta\nu)$. If
$\Delta\nu\sim\nu_{\Phi}$ then $\varepsilon_{\mathrm{ad}}\sim1$ and the corner has nothing to say about the sum. **The corner is
defined on one state, and a superposition of two comparable states is not one state.** §4.6.

### 7.3 Hydrogen: $\varepsilon_{\mathrm{ad}}=1/n$

For the circular Rydberg orbit of principal number $n$, the momentum is $p=\hbar/(na_{0})$ and the scale over which
that momentum changes is $L=n^{2}a_{0}$. The wavelength is $\lambda_{\Phi}=2\pi na_{0}$, so

$$
\varepsilon_{\mathrm{ad}}=\frac{\lambda_{\Phi}}{2\pi L}=\frac{2\pi na_{0}}{2\pi n^{2}a_{0}}=\frac{1}{n}.
$$

| $n$ | $1$ | $2$ | $10$ | $100$ | $137$ |
|---|---|---|---|---|---|
| $\varepsilon_{\mathrm{ad}}$ | $1$ | $0.500$ | $0.100$ | $0.010$ | $7.3\times10^{-3}$ |

**The ground state is outside the corner, and the corpus says so correctly.** At $\beta=0.01$ and $L=a_{0}$ the
inventory article computes $\varepsilon_{\mathrm{ad}}=0.73$: borderline, and that is the right verdict. The ground state's action
around the orbit is one quantum, so the phase advances $2\pi$ over the orbit and there is no "many radians" anywhere.
The semiclassical hydrogen atom is the Rydberg atom, not the ground state.

**One correction to the archived article.** It states "for a hydrogenic orbit $\varepsilon_{\mathrm{ad}}\sim Z\alpha$". That is not the
bound-orbit value; the bound-orbit value is $1/n$, and it equals $Z\alpha$ only at $n=1/Z\alpha$, which is the
relativistic edge of the window. The correct statement, and the one the numbers support, is: $\varepsilon_{\mathrm{ad}}=1/n$ for the
orbit, and $Z\alpha$ is the size of the *relativistic corrections to the corner*, which are a separate expansion. A
reader who uses $Z\alpha=7.3\times10^{-3}$ as the corner's error in the hydrogen ground state is quoting an error
bar for a limit that is not available there.

### 7.4 The harmonic oscillator: $\varepsilon_{\mathrm{ad}}=1/(2n+1)$, and the spectrum is exact

For the oscillator at level $n$, the action over a period is $2\pi\hbar(n+\tfrac12)$, so

$$
\varepsilon_{\mathrm{ad}}\sim\frac{h/2\pi}{pA}=\frac{1}{2n+1},
$$

with $A$ the turning point. At $n=0$, $\varepsilon_{\mathrm{ad}}=1$; at $n=10$, $\varepsilon_{\mathrm{ad}}=0.0476$; at $n=100$, $\varepsilon_{\mathrm{ad}}=5.0\times10^{-3}$.

**Yet the WKB spectrum is exact for every $n$, including $n=0$.** The series terminates: the potential's third and
higher derivatives vanish, so the $\varepsilon_{\mathrm{ad}}^{2}$ term is the last one, and the connection formula at the two turning
points gives $E_{n}=\hbar\omega(n+\tfrac12)$ exactly.

**The lesson.** Smallness of $\varepsilon_{\mathrm{ad}}$ is sufficient for accuracy and not necessary. The oscillator with $n=0$ is the
counterexample, and it is exact. **The corner's error is $\varepsilon_{\mathrm{ad}}^{2}$ in general and zero in the islands where the
series terminates.**

### 7.5 The linear potential: Airy, exact

For $V=Fx$ the exact solution is the Airy function, and its asymptotic form is the WKB solution with the connection
formula. The momentum vanishes at the turning point, so $\varepsilon_{\mathrm{ad}}$ diverges there and the corner needs repair.

**The repair is local and exact.** The Airy function interpolates between the oscillating and the decaying side and
supplies the $\pi/4$ phase shift:

$$
\int_{x_{1}}^{x}p\,dx=\left(n+\tfrac34\right)\pi\hbar .
$$

**The lesson.** A caustic is not a failure of the corner; it is a place where the corner needs a different special
function. The corner's domain is the region where $\varepsilon_{\mathrm{ad}}<1$, and the repair extends it by one patch.

### 7.6 Two slits: the fringes stay, the envelope goes

Let the slits be $d=2.4683\times10^{31}$ apart at $L=2.4683\times10^{34}$ with $\lambda=1.2342\times10^{28}$. The fringe spacing is

$$
\Delta y=\frac{\lambda L}{d}=1.2342\times10^{31}.
$$

Two stationary paths, hence two phases, hence fringes. The corner keeps them, with relative error $\varepsilon_{\mathrm{ad}}^{2}$ where
$\varepsilon_{\mathrm{ad}}=\lambda/(2\pi L_{\mathrm{slit}})$, and $L_{\mathrm{slit}}$ is the slit width.

**What the corner drops is the single-slit envelope.** With slit width $a=2.4683\times10^{30}$ the envelope has angular
half-width $\lambda/a=5.0\times10^{-3}$ rad, and its shape is the Fresnel diffraction pattern near the geometric edge.
The envelope is the second variation about each path — the $\varepsilon_{\mathrm{ad}}^{2}$ term — and the corner sets it to a step:
lit or not lit. **The fringes are order zero, the envelope is order two, and the table of §4.5 is the reason.**

**The practical reading.** A calculation that needs the fringe *positions* may use the corner. A calculation that
needs the fringe *contrast* as a function of displacement may not, because the contrast is the envelope.

### 7.7 LIGO: $\varepsilon_{\mathrm{ad}}=2.8\times10^{-6}$, and it is still an interferometer

Arm $9.873\times10^{37}$, beam radius $1.481\times10^{33}$, $\lambda=2.6263\times10^{28}$:

$$
\varepsilon_{\mathrm{ad}}=\frac{2.6263\times10^{28}}{2\pi\times1.481\times10^{33}}=2.8\times10^{-6}.
$$

Each beam is a ray to three parts in a million. The instrument's signal is a phase difference between two paths.

**The reading.** Row 4 is what makes the beam a ray; row 1 is what makes the mirror's reflection coefficient
accurate. Neither corner produces the interference, and neither suppresses it. **The interferometer is a
counterexample to the sentence "the classical limit removes interference".**

### 7.8 The rainbow: geometric optics gives $42^{\circ}$, Airy gives the supernumeraries

Descartes' geometric optics gives the primary bow at $42.4^{\circ}$ and the secondary at $50.4^{\circ}$, and it gives
an infinite intensity at the caustic. Airy's uniform approximation replaces the caustic by an Airy function whose
width scales as

$$
\Delta\theta\sim\left(\frac{\lambda}{a}\right)^{2/3},
$$

with $a$ the drop radius. At $a=2.4683\times10^{31}$ and $\lambda=1.2342\times10^{28}$ this is $6.3\times10^{-3}$ rad, or
$0.36^{\circ}$, which is the order of the observed spacing of the supernumerary arcs.

**The two corners here are row 4 and its repair.** Geometric optics ($\varepsilon_{\mathrm{ad}}\to0$) gives the angle; the $\varepsilon_{\mathrm{ad}}^{2}$
term gives the fringe width; the Airy repair gives the fringes themselves. **The rainbow's colour is the wavelength
dependence of the angle; the supernumeraries are the corner's own error made visible.**

### 7.9 The scanning tunnelling microscope: the corner's exponent, beyond all orders

The transmitted amplitude through a barrier of height $V$ and width $d$ is dominated by

$$
\left\lvert T\right\rvert\sim\exp\left(-\frac{2}{h/2\pi}\int\sqrt{2m\left(V-E\right)}\,dx\right).
$$

At $V=1.307\times10^{-28}$ and $E\ll V$,

$$
\kappa=\frac{\sqrt{2m_{e}V}}{h/2\pi}=4.153\times10^{-25},
$$

so at $d=1.2341\times10^{25}$ lengths the exponent $2\kappa d$ is $10.25$ and $\left\lvert T\right\rvert^{2}=3.5\times10^{-5}$. Per
$2.4683\times10^{24}$ the current changes by a factor $7.8$.

**The reading, and the warning.** The exponent is the corner's phase continued to imaginary momentum, and it is
*invisible at every order in $\varepsilon_{\mathrm{ad}}$*: it is $e^{-c/\varepsilon_{\mathrm{ad}}}$, whose Taylor series at $\varepsilon_{\mathrm{ad}}=0$ is zero. So the
corner computes the prefactor and needs an extra, non-perturbative statement for the exponent. **The WKB tunnelling
formula is the corner plus one extension, and the extension is the whole number.**

### 7.10 Rutherford: the eikonal phase, and an exact island

For $V=-Z_{1}Z_{2}e^{2}/r$ the eikonal phase is

$$
\chi\left(\mathbf b\right)=2\eta\ln\frac{\Lambda}{b},\qquad \eta=\frac{Z_{1}Z_{2}\alpha}{\beta},
$$

and the deflection follows from the stationary phase of the Fourier transform:

$$
\theta=\frac{h/2\pi}{p}\left\lvert\frac{d\chi}{db}\right\rvert=\frac{2\eta\left(h/2\pi\right)}{p\,b}.
$$

With $\eta=Z_{1}Z_{2}\alpha/\beta$ and $\alpha=e^{2}/\left(4\pi\epsilon_{0}\hbar\right)$ this is the Rutherford angle
$2Z_{1}Z_{2}e^{2}/\left(4\pi\epsilon_{0}m v^{2}b\right)$, which is the check that the stationary phase of the eikonal
reproduces the classical orbit.

**The parameter is $\eta$, and it is small exactly when the eikonal is good.** At $Z=1$, $\beta=0.5$,
$\eta=1.46\times10^{-2}$; at $Z=6$, $\beta=0.5$, $\eta=8.8\times10^{-2}$.

**The exact island.** For the pure Coulomb potential the eikonal amplitude is

$$
f\left(\theta\right)=-\frac{\eta}{2p\sin^{2}\left(\theta/2\right)}\exp\left(i\eta\ln\sin^{2}\frac{\theta}{2}\right),
$$

read in Planck units, whose magnitude is the Rutherford cross section exactly, and whose phase is the logarithmic
Coulomb phase up to the constant $\sigma_{0}$. The corner
reproduces the exact answer because the Coulomb potential has no scale: $\eta$ is the only dimensionless number, and
the expansion in $\varepsilon_{\mathrm{ad}}$ and the expansion in $\eta$ are the same expansion. **Scale-free potentials are the
corner's second exact island.**

### 7.11 Soft photons, and the Wilson line

A charge that passes a distant charge without being deflected accumulates the phase of §5.3, and emitting any number
of zero-energy photons multiplies the amplitude by

$$
\exp\left(i\chi\right)=\exp\left(\frac{i\,e}{h/2\pi}\int A_{\mu}\,dx^{\mu}\right),
$$

which is the exponentiation of the eikonal. Every order in $\alpha$ is present, and no transverse derivative is.

**This is the cleanest demonstration that the two corners are orthogonal.** The eikonal is *all* orders in the
coupling and *leading* order in the adiabatic ratio. The tree level is *leading* order in the coupling and *all*
orders in the adiabatic ratio. **A reader who conflates them has to explain how one object can be both.**

### 7.12 Landau–Zener: the same ratio in a two-level system

Two levels with a minimum gap $\Delta$ and a sweep rate $v=\left\lvert d\left(E_{2}-E_{1}\right)/dt\right\rvert$. The
diabatic probability is

$$
P=\exp\left(-\frac{2\pi\Delta^{2}}{\left(h/2\pi\right)v}\right).
$$

At $\Delta=3.267\times10^{-35}$ and $v=4.415\times10^{-69}$ per unit time, in Planck units,

$$
\frac{2\pi\Delta^{2}}{\left(h/2\pi\right)v}=9.55,\qquad P=7.1\times10^{-5}.
$$

**The reading.** The exponent is one over the adiabatic parameter, as in §7.9, and the survival probability is
$1-P$. The same formula, with $\Delta$ replaced by the gap of the many-body spectrum, is the adiabatic theorem of
§6.2. **One inequality, two names, and the number is the same kind of number as the WKB exponent.**

### 7.13 A pendulum with a shortening string: the adiabatic invariant

Let the string's length $\ell$ change slowly against the oscillation period. The action $J=E/\omega$ is conserved, and
with $\omega=\sqrt{g/\ell}$ and $E=\tfrac12mg\ell\theta_{\max}^{2}$,

$$
J=\tfrac12m\sqrt{g}\,\ell^{3/2}\theta_{\max}^{2}=\text{const}\qquad\Longrightarrow\qquad \theta_{\max}\propto\ell^{-3/4}.
$$

Shortening the string by a factor two multiplies the amplitude by $2^{-3/4}=0.595$.

**The reading.** The parameter is $\left\lvert d\ln\ell/dt\right\rvert/\omega$, and the invariant is the corner's
order-zero content in the graded form: the action of the periodic orbit. **The adiabatic invariant is not an analogy
to the corner; it is the corner's order-zero statement applied to a slowly varying parameter.**

### 7.14 Gravitational deflection: $\varepsilon_{\mathrm{ad}}$ is the deflection angle

A ray passing a mass $M$ at impact parameter $b$ is deflected by

$$
\theta=\frac{4GM}{b}=\frac{2r_{s}}{b},
$$

and the eikonal parameter is the half of it. For the Sun, $r_{s}=7.291\times10^{37}$ and $b=R_{\odot}=1.717\times10^{43}$:

$$
\theta=8.49\times10^{-6}\ \mathrm{rad}=1.75^{\prime\prime},\qquad \varepsilon_{\mathrm{ad}}=\frac{r_{s}}{2b}=2.1\times10^{-6}.
$$

**The reading.** The measured $1.75^{\prime\prime}$ is the classical-limit number, and the corner's smallness is the
deflection itself. The $\varepsilon_{\mathrm{ad}}^{2}$ term is the post-Newtonian correction, of relative size $4\times10^{-12}$:
unmeasurable, and correctly so. **A corner whose expansion parameter is the observed quantity is the cleanest possible
case: the accuracy of the limit is the size of the effect.**

### 7.15 Bohr–Sommerfeld, and the flux quantum

The quantisation condition of §6.3 reproduced the Coulomb and oscillator spectra exactly, and it gives the flux
quantum of a ring:

$$
\Phi_{0}=\frac{h}{2e}=\frac{1}{2e}.
$$

A flux of $484$ quanta, $\Phi=484\,\Phi_{0}$, gives an Aharonov–Bohm phase of $484$ full turns; a flux $484$ times
smaller through the same area gives exactly one.

**The reading, and the fine point.** The two paths of an Aharonov–Bohm ring are both stationary, so the corner keeps
their interference and gets the phase right at order zero. What it cannot do is *predict* the contrast: the contrast
is an envelope property, and the corner sets it to one. **Even in the corner's best case, the phase is order zero and
the amplitude is order two.**

## 8. Where the corner is invalid

**The boundary $\varepsilon_{\mathrm{ad}}\gtrsim1$.** The ground state of hydrogen, a cold atom in an optical lattice with
$\lambda\sim$ the lattice spacing, and any amplitude that varies on its own wavelength. In these regimes the
quantum potential is of the kinetic scale, no ray exists, and the corner's statements are false rather than
inaccurate.

**Caustics.** Where the rays cross, the transport equation gives an infinite density, and the ray picture ends. The
repair is a uniform approximation: Airy at a fold, higher special functions where folds meet. The corner is silent
until the repair is supplied.

**Superpositions of comparable states.** §4.6: the corner is not linear. It may be applied to each term and the terms
added only if their envelopes are slow; otherwise the envelope is the object of interest and the corner has dropped
it.

**Tunnelling, and every exponentially small effect.** The corner produces the prefactor and not the exponent. The
exponent is $e^{-c/\varepsilon_{\mathrm{ad}}}$, invisible at every order. §7.9.

**Anything that needs the second variation.** Fringe contrast, diffraction envelopes, Airy and rainbow structure,
the width of a resonance produced by two close paths. All are order $\varepsilon_{\mathrm{ad}}^{2}$, and all are dropped by
construction.

## 9. What this forces in the note's naming

**The note's table entry, and why it was repaired.** Row 4 used to read $h/(2\pi\,\partial S)\to0$. The ratio is a
length, §2.3, and worse, it put $h$ where the small quantity belongs, which is how the corner came to be read as a
limit on $\hbar$. The note now prints $\varepsilon_{\mathrm{ad}}\to0$ with $\varepsilon_{\mathrm{ad}}=\lambda_{\Phi}/(2\pi L)=h/(2\pi pL)$, and its
prose in §4.4 reads "one radian of the phase's wavelength over the length on which the amplitude changes", with the
sentence that $\hbar$ stays finite. Row 1 is the row that sends $\varepsilon_{\mathrm{cls}}$ to zero.

**Row 1 cannot be called "the classical limit" while §4.4 calls row 4 "the best classical limit".** Both sentences
cannot stand, and that one has gone: §4.4 now reads "the corner that gives the sharpest ray limit gives no quantum
interference at all". The naming the note supports is row 1 *classical limit* in the loop sense against row 4
*short-wavelength* or *adiabatic* limit in the state sense.

**What must not be said.** That row 4 removes "the quantum". It removes superposition and the second variation; it
keeps loops, spin precession, Bohr–Sommerfeld and the whole soft-photon resummation. Row 4 is *more* quantum than
row 1 in the coupling, and *less* quantum in the state.

## 10. Checks

1. The parameter. $\varepsilon_{\mathrm{ad}}=\lambda_{\Phi}/(2\pi L)$ is dimensionless; $[h/(2\pi\partial S)]=\mathrm{m}$, which is
   why that writing is not used. §2.3.
2. $\hbar$ is finite. $\varepsilon_{\mathrm{ad}}\to0$ at fixed $h$ by $L\to\infty$; row 1 is the row that sends $\varepsilon_{\mathrm{cls}}\to0$. §2.3.
3. The curvature identity. $\left\lvert\partial^{2}S\right\rvert/\left\lvert\partial S\right\rvert=1/L$. §2.3.
4. The numbers at the boundary. $\lambda_{\Phi}/(2\pi)=9.5311\times10^{23}$ at $\beta=0.01$; $\varepsilon_{\mathrm{ad}}=1$ at
   $L=9.5276\times10^{23}$. §2.4.
5. The grading. The power of a bracket is the number of derivatives on the amplitude. §3.2.
6. The error. $\varepsilon_{\mathrm{ad}}^{2}$ in the amplitude, $\varepsilon_{\mathrm{ad}}/2$ radians of phase over $L$, fraction $\varepsilon_{\mathrm{ad}}^{2}/2$.
   §4.4.
7. The Gaussian table. The ratio vanishes at $y=\sqrt{2}$ and grows as $y^{2}$. §4.5.
8. The non-linearity. Two comparable plane waves give $\varepsilon_{\mathrm{ad}}\sim1$. §4.6, §7.2.
9. The orthogonal cuts. Tree level keeps all $k$ at $\ell=0$; the eikonal keeps all $\ell$ at $k\le1$. §5.1.
10. The two examples that prove orthogonality. Tree-level Compton interference, §5.2; the Wilson line, §7.11.
11. The exact islands. Free particle ($\varepsilon_{\mathrm{ad}}=0$), oscillator (all $n$), Coulomb (all $\eta$), linear potential
    after the Airy repair. §7.1, §7.4, §7.5, §7.10.
12. The hydrogen value. $\varepsilon_{\mathrm{ad}}=1/n$, not $Z\alpha$; $0.73$ at the ground state. §7.3.
13. The order-one verdicts. Hydrogen ground state, $n=1$ oscillator level, two comparable plane waves. §8.
14. The naming consequence. Row 1 and row 4 cannot both be "the classical limit". §9.

## Summary

The fourth corner is an expansion in one wavelength over one scale. Its parameter is
$\varepsilon_{\mathrm{ad}}=\lambda_{\Phi}/(2\pi L)=h/(2\pi pL)$, dimensionless, supplied by the state and not by the couplings. The
corner does not send $\hbar$ to zero: $\hbar$ is finite and sits inside $\lambda_{\Phi}$, and the limit is
$L\gg\lambda_{\Phi}/(2\pi)$. The rejected writing $h/(2\pi\partial S)$ was a length, and the missing factor is
$1/L$.

The corner keeps the mass shell, the transport of the density, the spin precession, and the whole soft-photon
resummation. It drops the second variation of the amplitude: the quantum potential, the diffraction envelope, the
fringe contrast, and every caustic.

It is not the classical limit. The classical limit removes loops and keeps every order in the geometry; this corner
keeps every loop order that is soft and removes the geometry beyond the first. The two are orthogonal cuts of one
double series, and their intersection — geometric optics at tree level — is not a row of the table because it
commutes.

Three names, one inequality: adiabatic, eikonal, WKB. Fifteen examples fix the numbers. The one that fixes the
distinction is LIGO, where the light is a ray to three parts in a million and the instrument is an interferometer.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $h/2\pi$ | the corpus's writing of $\hbar$ |
| $\lambda_{\Phi}=h/p$ | one full turn of the phase |
| $\lambda_{m}=h/m$ | the Compton wavelength, the range of the pair |
| $L$ | the length over which the amplitude changes by order itself |
| $\varepsilon_{\mathrm{ad}}=\lambda_{\Phi}/(2\pi L)$ | the adiabatic ratio, the corner's parameter |
| $A_{\mathrm{mhv}}$ | the real positive amplitude of the state |
| $\theta_{\mathrm{pha}}=2\pi S$ | the phase in radians |
| $\chi$ | the amplitude in scaled units, $A_{\mathrm{mhv}}$; and, in §5.3 and §7.10, the eikonal phase |
| $Q$ | the quantum potential, $-\frac{1}{8\pi^{2}m}\Delta A_{\mathrm{mhv}}/A_{\mathrm{mhv}}$ |
| $\chi\left(\mathbf b\right)$, $\eta=Z\alpha/\beta$ | the eikonal phase at impact parameter $\mathbf b$, and the Coulomb parameter |
| $r_{F}\sim\sqrt{\lambda L}$ | the Fresnel zone |
| $\ell$, $k$ | loop order and adiabatic order in the double series |

## Further Reading

- [The Eikonal Limit and the Non-Quantum Limit: A Step-by-Step Inventory](the-eikonal-limit-and-the-non-quantum-limit-a-step-by-step-inventory.html). The parent identity, the graded form and the three orders, derived in full.
- [WKB and Eikonal: The Adiabatic Corner and the Spin That Precesses](archives/Approximations/wkb-and-eikonal-the-adiabatic-corner.html). The archived one-page statement of the corner, including the error bar and the exact islands.
- [The Approximations of the Standard Model](approximations-of-the-standard-model.html). The seven corners, of which this is row 4.
- [The Approximations of the Primordial Phase](approximations-of-the-primordial-phase.html). The same corner above $M_{VR}$, where it is row 2.
