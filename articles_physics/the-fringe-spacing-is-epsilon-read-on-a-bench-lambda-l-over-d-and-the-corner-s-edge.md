# __The Fringe Spacing Is $\varepsilon$ Read on a Bench: $\lambda L/d$ and the Corner's Edge__

----> <a href="../articles_physics_simplified/the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *The Applications* sub-slot of the short-wavelength limit, corner 4. The corner's
parameter is $\varepsilon=\lambda_\Phi/(2\pi L)$, a theory wavelength over an apparatus length. Young's fringe
spacing is $\lambda L/d$, an apparatus ratio. Are they the same number read twice?

**The claim.** $\varepsilon=\lambda_\Phi/(2\pi L)$ is the theory's wavelength over the apparatus's length and Young's
fringe spacing $\lambda L/d$ is the same ratio read in the detector. The corner is exact exactly when the fringes are
unresolved, so its error is measurable directly and its edge is in the apparatus rather than in the density.

**The answer.**

$$
\boxed{\;
\varepsilon=\frac{\lambda_\Phi}{2\pi L}=8\times10^{-8},
\qquad
\Delta y=\frac{\lambda L}{d}=0.5\ \mathrm{mm},
\qquad
\Delta y=\frac{2\pi L^{2}}{d}\,\varepsilon
\;}
$$

**What this article is not.** It is not a derivation of the double-slit pattern, which the corpus gives in the
double-slit article. It is not a claim that the fringe spacing *is* $\varepsilon$; it is $\varepsilon$ times a
geometric factor. It is not a claim that the corner's edge is fundamental; the edge is the detector's resolution.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The parameters
used are the photon wavelength $\lambda=500$ nm and the apparatus values $L=1$ m, $d=1$ mm. The values assumed are
a detector resolution of about $10$ $\mu$m and an eikonal parameter $\varepsilon=8\times10^{-8}$.

## The Corner on a Bench

The short-wavelength corner is the statement that the phase varies slowly over the apparatus. On a bench that
statement becomes a number.

**The parameter.** Write the field as $a e^{iS/\hbar}$ and let $\lambda_\Phi=2\pi\hbar/|\nabla S|$ be the local
wavelength of the phase. The corner's parameter is $\varepsilon=\lambda_\Phi/(2\pi L)$, where $L$ is the length over
which the apparatus changes the phase.

**The number.** For green light at $500$ nm and a one-metre apparatus, the parameter is $5\times10^{-7}$ divided by
$2\pi$, which is $8\times10^{-8}$. The corner is excellent: the phase changes by that fraction of a cycle over the
apparatus.

**What the corner asserts.** It asserts that the amplitude is slowly varying and the phase is rapidly varying, so the
transport can be solved at leading order. The assertion is about the ratio, not about the absolute wavelength.

**Why a bench makes it measurable.** The ratio is dimensionless, and a detector measures a length. The bridge between
them is the fringe spacing, which is the ratio multiplied by a geometric length.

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

**The same ratio.** Substitute $\lambda=2\pi L\varepsilon$:

$$
\Delta y=\frac{2\pi L^{2}}{d}\,\varepsilon.
$$

The fringe spacing is $\varepsilon$ times a purely geometric factor $2\pi L^{2}/d$. That is the sense in which the
spacing is the corner's parameter read on a bench.

## The Corner Is Exact When the Fringes Are Unresolved

The eikonal is the ray-optics limit, and ray optics is exact when there are no fringes to resolve.

**The limit.** As $\varepsilon\to0$ the fringe spacing $\Delta y\to0$. A detector with finite resolution sees a
uniform intensity, not a pattern. The ray description, which has no fringes, is then exact.

**The converse.** As $\varepsilon$ grows, the fringes widen, the detector resolves them, and the ray description
fails. The failure is not a small correction to a ray; it is the appearance of a pattern the ray cannot produce.

**The measured error.** The corner's error is the fringe spacing itself. A calculation that uses the eikonal where
the fringes are resolved is wrong by an amount visible on the screen, and the amount is $\Delta y$.

**Why that is unusual.** Most corners' errors are inferred from a comparison of theory and data. This corner's error
is a length printed by the apparatus, and the experimenter can read it without a theoretical input.

**The table.** The three regimes, with numbers.

| regime | $\varepsilon$ | $\Delta y$ at $L=1$ m, $d=1$ mm | what is seen |
|---|---|---|---|
| ray exact | $8\times10^{-11}$ | $0.5$ $\mu$m | unresolved, ray exact |
| marginal | $1.6\times10^{-9}$ | $10$ $\mu$m | at the resolution limit |
| wave optics | $8\times10^{-8}$ | $0.5$ mm | resolved, ray fails |

The table's point is that $\varepsilon$ alone does not decide: the geometric factor $L^{2}/d$ does. A small
$\varepsilon$ with a large apparatus can still resolve fringes.

## What a Measurement Would Look Like

The relation is operational: counting fringes measures the corner's parameter.

**The count.** Across a detector of width $W$ the number of fringes is $N=W/\Delta y=Wd/(2\pi L^{2}\varepsilon)$.
For $W=1$ cm, $d=1$ mm, $L=1$ m and $\varepsilon=8\times10^{-8}$, the count is $N=20$.

**The inversion.** Measuring $N$ gives $\varepsilon=Wd/(2\pi L^{2}N)$. The corner's parameter is read off a fringe
count, with no theoretical input beyond the geometry.

**The error.** The uncertainty in $N$ is one fringe at best, so the relative uncertainty in $\varepsilon$ is $1/N$.
Twenty fringes give five per cent, and a thousand fringes give a tenth of a per cent. The measurement's precision is
the fringe count.

**Why that is the corner's error bar.** The eikonal's error is the fringe spacing, and the fringe spacing is what the
count measures. The correction to the ray description and the correction to the measured $\varepsilon$ are the same
number, which is why this corner's error is directly measurable.

## The Edge Is in the Apparatus

The corner's ceiling is not a scale of the density. It is the detector's resolution.

**The resolution criterion.** The corner is exact when $\Delta y<\delta y$, the detector's resolution. With
$\Delta y=2\pi L^{2}\varepsilon/d$, the criterion is

$$
\varepsilon<\frac{d\,\delta y}{2\pi L^{2}}.
$$

The right-hand side contains only apparatus numbers.

**The numbers.** For $d=1$ mm, $\delta y=10$ $\mu$m and $L=1$ m, the bound is
$\varepsilon<1.6\times10^{-9}$. The bench's $\varepsilon=8\times10^{-8}$ is above it, which is why the fringes are
seen.

**The edge moves with the bench.** Lengthen the apparatus, shrink the slits, or improve the detector, and the bound
moves. No parameter of the density moves. That is what it means for the edge to be in the apparatus.

**The contrast with other corners.** The non-relativistic corner's edge is a particle threshold; the decoupling
corner's edge is a matching scale; this corner's edge is a resolution. The three are different kinds of object, and
only this one is under the experimenter's control.

## The Refusal

The corner refuses three identifications.

**It refuses "the fringe spacing is the eikonal parameter".** It is the parameter times $2\pi L^{2}/d$. The geometric
factor is not one, and it can be large.

**It refuses "the corner's edge is fundamental".** The edge is the detector's resolution. A better detector moves it.

**It refuses "small $\varepsilon$ means no fringes".** Small $\varepsilon$ means fine fringes, which a coarse detector
cannot resolve. The fringes are always there; the question is whether the apparatus sees them.

**What remains.** The corner's parameter is $8\times10^{-8}$, the fringe spacing is $0.5$ mm, and the relation between
them is a geometric factor. The corner's error is measurable, and its edge is on the bench.

## What This Article Adds

The corpus states the eikonal parameter in the short-wavelength articles and derives the double-slit pattern in the
double-slit article. What is not already there is the identity $\Delta y=(2\pi L^{2}/d)\varepsilon$, the statement
that the corner is exact exactly when the fringes are unresolved, and the resolution criterion that makes the corner's
edge an apparatus number. The one thing this article adds is that identity and that criterion.

## Notation

| symbol | meaning |
|---|---|
| $\varepsilon$ | the eikonal parameter, $\lambda_\Phi/(2\pi L)$ |
| $\lambda$ | the photon wavelength |
| $L$ | the slit-to-screen distance |
| $d$ | the slit separation |
| $\Delta y$ | the fringe spacing, $\lambda L/d$ |
| $\delta y$ | the detector resolution |

## Further Reading

- [The Double-Slit Experiment in Biquaternionic Form](../articles_physics/the-double-slit-experiment-in-biquaternionic-form.html). The pattern this article prices.
- [Interference Without a Force: What the Corner Deletes and What Survives It](../articles_physics/interference-without-a-force-what-the-corner-deletes-and-what-survives-it.html). The corner's deletion in an interference setting.
- [The Eikonal of Four Carriers: One Phase and Three Transport Rules](../articles_physics/the-eikonal-of-four-carriers-one-phase-and-three-transport-rules.html). The phase the spacing reads.
- [The Adiabatic Quantum Apparatus Above $M_{\mathrm{VR}}$: The Semiclassical Propagator and the Eikonal Phase Shift](../articles_physics/the-adiabatic-quantum-apparatus-above-m-vr-the-semiclassical-propagator-and-the-eikonal-phase-shift.html). The apparatus side of the same corner.
