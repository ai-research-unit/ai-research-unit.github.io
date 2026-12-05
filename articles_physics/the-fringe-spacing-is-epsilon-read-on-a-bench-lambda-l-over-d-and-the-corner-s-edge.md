# __The Fringe Spacing Is $\varepsilon_{\mathrm{cls}}$ Read on a Bench: $\lambda L/d$ and the Corner's Edge__

----> <a href="../articles_physics_simplified/the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *The Applications* sub-slot of the short-wavelength limit, corner 4. The corner's
parameter is $\varepsilon_{\mathrm{cls}}=\lambda_\Phi/(2\pi L)$, a theory wavelength over an apparatus length. Young's fringe
spacing is $\lambda L/d$, an apparatus ratio. Are they the same number read twice?

**The claim.** $\varepsilon_{\mathrm{cls}}=\lambda_\Phi/(2\pi L)$ is the theory's wavelength over the apparatus's length and Young's
fringe spacing $\lambda L/d$ is the same ratio read in the detector. The corner is exact exactly when the fringes are
unresolved, so its error is measurable directly and its edge is in the apparatus rather than in the density.

**The answer.**

$$
\boxed{\;
\varepsilon_{\mathrm{cls}}=\frac{\lambda_\Phi}{2\pi L}=8\times10^{-8},
\qquad
\Delta y=\frac{\lambda L}{d}=0.5\ \mathrm{mm},
\qquad
\Delta y=\frac{2\pi L^{2}}{d}\,\varepsilon_{\mathrm{cls}}
\;}
$$

**What this article is not.** It is not a derivation of the double-slit pattern, which the corpus gives in the
double-slit article. It is not a claim that the fringe spacing *is* $\varepsilon_{\mathrm{cls}}$; it is $\varepsilon_{\mathrm{cls}}$ times a
geometric factor. It is not a claim that the corner's edge is fundamental; the edge is the detector's resolution.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The parameters
used are the photon wavelength $\lambda=500$ nm and the apparatus values $L=1$ m, $d=1$ mm. The values assumed are
a detector resolution of about $10$ $\mu$m and an eikonal parameter $\varepsilon_{\mathrm{cls}}=8\times10^{-8}$.

## The Corner on a Bench

The short-wavelength corner is the statement that the phase varies slowly over the apparatus. On a bench that
statement becomes a number.

**The parameter.** Write the field as $a e^{\frac{2\pi iS}{h}}$ and let $\lambda_\Phi=h/|\nabla S|$ be the local
wavelength of the phase. The corner's parameter is $\varepsilon_{\mathrm{cls}}=\lambda_\Phi/(2\pi L)$, where $L$ is the length over
which the apparatus changes the phase.

**The number.** For green light at $500$ nm and a one-metre apparatus, the parameter is $5\times10^{-7}$ divided by
$2\pi$, which is $8\times10^{-8}$. The corner is excellent: the phase changes by that fraction of a cycle over the
apparatus.

**What the corner asserts.** It asserts that the amplitude is slowly varying and the phase is rapidly varying, so the
transport can be solved at leading order. The assertion is about the ratio, not about the absolute wavelength.

**Why a bench makes it measurable.** The ratio is dimensionless, and a detector measures a length. The bridge between
them is the fringe spacing, which is the ratio multiplied by a geometric length.

**The bench in numbers.** The same ratio can be read at three very different scales. For green light, a slit
separation of $1$ mm and a screen at $1$ m, the parameter is $8\times10^{-8}$ and the fringes are half a millimetre
apart. For an electron beam of $100$ eV, $\lambda=0.12$ nm, and with the same geometry the fringes are $1.2\times10^{-7}$ m apart: the bench has moved from millimetres to nanometres while the parameter has fallen by four orders.
For a neutron beam at thermal energy the wavelength is $0.18$ nm and the geometry has to be microns. The corner is the
same corner; the bench shrinks as the carrier gets heavier.

## The Fringe Spacing

Young's two slits convert the phase ratio into a length on the screen.

**The geometry.** Slits separated by $d$, screen at distance $L$. The path difference to a point at height $y$ is
$d\,y/L$, and the phase difference is $2\pi d\,y/(\lambda L)$.

**The spacing.** Adjacent maxima are separated by

$$
\Delta y=\frac{\lambda L}{d}.
$$

For $\lambda=500$ nm, $L=1$ m and $d=1$ mm, $\Delta y=5\times10^{-4}$ m, or $0.5$ mm.

**The angle.** The angular spacing is $\theta=\lambda/d=5\times10^{-4}$ rad. The eikonal (ray) limit is
$\theta\to0$, which is $\lambda/d\to0$: the fringes become infinitely fine.

**The same ratio.** Substitute $\lambda=2\pi L\varepsilon_{\mathrm{cls}}$:

$$
\Delta y=\frac{2\pi L^{2}}{d}\,\varepsilon_{\mathrm{cls}}.
$$

The fringe spacing is $\varepsilon_{\mathrm{cls}}$ times a purely geometric factor $2\pi L^{2}/d$. That is the sense in which the
spacing is the corner's parameter read on a bench.

**Dimensional analysis of the spacing.** The only length the geometry supplies is $\lambda L/d$, and the only
combination of $\lambda$, $L$ and $d$ with the dimension of length is that one, up to a numerical factor. The fringe
spacing is therefore forced, and the factor $2\pi$ that appears when it is written as $\varepsilon_{\mathrm{cls}}$ times $L^{2}/d$ is
the same $2\pi$ that sits in the definition of $\varepsilon_{\mathrm{cls}}$. That is why the identification is not an analogy: the two
expressions are the same length written in two units.

**A caution about the limit.** Sending $d\to\infty$ also sends $\Delta y\to0$, and it does so without turning any
corner: a single slit has no fringes at all. The corner is $\lambda\to0$ at fixed geometry, which is $\varepsilon_{\mathrm{cls}}\to0$;
the other limit removes the interference rather than resolving it. Two ways to make a pattern disappear, and only one
of them is a corner.

## The Corner Is Exact When the Fringes Are Unresolved

The eikonal is the ray-optics limit, and ray optics is exact when there are no fringes to resolve.

**The limit.** As $\varepsilon_{\mathrm{cls}}\to0$ the fringe spacing $\Delta y\to0$. A detector with finite resolution sees a
uniform intensity, not a pattern. The ray description, which has no fringes, is then exact.

**The converse.** As $\varepsilon_{\mathrm{cls}}$ grows, the fringes widen, the detector resolves them, and the ray description
fails. The failure is not a small correction to a ray; it is the appearance of a pattern the ray cannot produce.

**The measured error.** The corner's error is the fringe spacing itself. A calculation that uses the eikonal where
the fringes are resolved is wrong by an amount visible on the screen, and the amount is $\Delta y$.

**Why that is unusual.** Most corners' errors are inferred from a comparison of theory and data. This corner's error
is a length printed by the apparatus, and the experimenter can read it without a theoretical input.

**The table.** The three regimes, with numbers.

| regime | $\varepsilon_{\mathrm{cls}}$ | $\Delta y$ at $L=1$ m, $d=1$ mm | what is seen |
|---|---|---|---|
| ray exact | $8\times10^{-11}$ | $0.5$ $\mu$m | unresolved, ray exact |
| marginal | $1.6\times10^{-9}$ | $10$ $\mu$m | at the resolution limit |
| wave optics | $8\times10^{-8}$ | $0.5$ mm | resolved, ray fails |

The table's point is that $\varepsilon_{\mathrm{cls}}$ alone does not decide: the geometric factor $L^{2}/d$ does. A small
$\varepsilon_{\mathrm{cls}}$ with a large apparatus can still resolve fringes.

**The apparatus has its own $\varepsilon_{\mathrm{cls}}$.** A mirror figured flat to $\lambda/10$ changes the phase by a tenth of
a cycle across its surface, so its own effective parameter is $0.1$, not $10^{-8}$. An optical bench is therefore full
of wave-optics objects, and the corner is exact only for the part of the apparatus whose imperfections are small
compared with the wavelength. The rule is that the corner's parameter must be smaller than the apparatus's, or the
apparatus is the thing being measured.

## What a Measurement Would Look Like

The relation is operational: counting fringes measures the corner's parameter.

**The count.** Across a detector of width $W$ the number of fringes is $N=W/\Delta y=Wd/(2\pi L^{2}\varepsilon_{\mathrm{cls}})$.
For $W=1$ cm, $d=1$ mm, $L=1$ m and $\varepsilon_{\mathrm{cls}}=8\times10^{-8}$, the count is $N=20$.

**The inversion.** Measuring $N$ gives $\varepsilon_{\mathrm{cls}}=Wd/(2\pi L^{2}N)$. The corner's parameter is read off a fringe
count, with no theoretical input beyond the geometry.

**The error.** The uncertainty in $N$ is one fringe at best, so the relative uncertainty in $\varepsilon_{\mathrm{cls}}$ is $1/N$.
Twenty fringes give five per cent, and a thousand fringes give a tenth of a per cent. The measurement's precision is
the fringe count.

**Why that is the corner's error bar.** The eikonal's error is the fringe spacing, and the fringe spacing is what the
count measures. The correction to the ray description and the correction to the measured $\varepsilon_{\mathrm{cls}}$ are the same
number, which is why this corner's error is directly measurable.

## The Edge Is in the Apparatus

The corner's ceiling is not a scale of the density. It is the detector's resolution.

**The resolution criterion.** The corner is exact when $\Delta y<\delta y$, the detector's resolution. With
$\Delta y=2\pi L^{2}\varepsilon_{\mathrm{cls}}/d$, the criterion is

$$
\varepsilon_{\mathrm{cls}}<\frac{d\,\delta y}{2\pi L^{2}}.
$$

The right-hand side contains only apparatus numbers.

**The numbers.** For $d=1$ mm, $\delta y=10$ $\mu$m and $L=1$ m, the bound is
$\varepsilon_{\mathrm{cls}}<1.6\times10^{-9}$. The bench's $\varepsilon_{\mathrm{cls}}=8\times10^{-8}$ is above it, which is why the fringes are
seen.

**The edge moves with the bench.** Lengthen the apparatus, shrink the slits, or improve the detector, and the bound
moves. No parameter of the density moves. That is what it means for the edge to be in the apparatus.

**The contrast with other corners.** The non-relativistic corner's edge is a particle threshold; the decoupling
corner's edge is a matching scale; this corner's edge is a resolution. The three are different kinds of object, and
only this one is under the experimenter's control.

**What the bench cannot reach.** A bench cannot send $\varepsilon_{\mathrm{cls}}$ to zero, because the wavelength is fixed by the
source and the geometry is bounded by the room. With $L\le10$ m and $d\ge\lambda$ the fringe spacing cannot exceed
$10$ m, and with a detector of millimetre pixels the usable range is perhaps six orders. The corner is asymptotic and
no bench reaches it. What the bench can do is show the approach: the fringes widen as $\varepsilon_{\mathrm{cls}}$ grows, and the
approach is visible, which is more than most corners offer.

**Why that is still a test.** A corner that cannot be reached can still be tested, because the approach is
quantitative. The prediction is $\Delta y\propto\varepsilon_{\mathrm{cls}}$, and the constant is geometric. A bench that measured the
spacing at two wavelengths and found the ratio different from the ratio of wavelengths would have falsified the
identification, and no such measurement exists.

## The Refusal

The corner refuses three identifications.

**It refuses "the fringe spacing is the eikonal parameter".** It is the parameter times $2\pi L^{2}/d$. The geometric
factor is not one, and it can be large.

**It refuses "the corner's edge is fundamental".** The edge is the detector's resolution. A better detector moves it.

**It refuses "small $\varepsilon_{\mathrm{cls}}$ means no fringes".** Small $\varepsilon_{\mathrm{cls}}$ means fine fringes, which a coarse detector
cannot resolve. The fringes are always there; the question is whether the apparatus sees them.

**What remains.** The corner's parameter is $8\times10^{-8}$, the fringe spacing is $0.5$ mm, and the relation between
them is a geometric factor. The corner's error is measurable, and its edge is on the bench.

## What This Article Adds

The corpus states the eikonal parameter in the short-wavelength articles and derives the double-slit pattern in the
double-slit article. What is not already there is the identity $\Delta y=(2\pi L^{2}/d)\varepsilon_{\mathrm{cls}}$, the statement
that the corner is exact exactly when the fringes are unresolved, and the resolution criterion that makes the corner's
edge an apparatus number. The one thing this article adds is that identity and that criterion.

## Notation

| symbol | meaning |
|---|---|
| $\varepsilon_{\mathrm{cls}}$ | the eikonal parameter, $\lambda_\Phi/(2\pi L)$ |
| $\lambda$ | the photon wavelength |
| $L$ | the slit-to-screen distance |
| $d$ | the slit separation |
| $\Delta y$ | the fringe spacing, $\lambda L/d$ |
| $\delta y$ | the detector resolution |

## Further Reading

- [The Double-Slit Experiment in Biquaternionic Form](../articles_internal/archives/Standard Model Approximations/the-double-slit-experiment-in-biquaternionic-form.html). The pattern this article prices.
- [Interference Without a Force: What the Corner Deletes and What Survives It](../articles_physics/interference-without-a-force-what-the-corner-deletes-and-what-survives-it.html). The corner's deletion in an interference setting.
- [The Eikonal of Four Carriers: One Phase and Three Transport Rules](../articles_physics/the-eikonal-of-four-carriers-one-phase-and-three-transport-rules.html). The phase the spacing reads.
- [The Adiabatic Quantum Apparatus Above $M_{\mathrm{VR}}$: The Semiclassical Propagator and the Eikonal Phase Shift](../articles_physics/the-adiabatic-quantum-apparatus-above-m-vr-the-semiclassical-propagator-and-the-eikonal-phase-shift.html). The apparatus side of the same corner.
