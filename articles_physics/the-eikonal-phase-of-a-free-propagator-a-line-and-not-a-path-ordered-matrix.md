# __The Eikonal Phase of a Free Propagator: A Line and Not a Path-Ordered Matrix__

----> <a href="../articles_physics_simplified/the-eikonal-phase-of-a-free-propagator-a-line-and-not-a-path-ordered-matrix_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The eikonal approximation replaces a propagator by a phase along a straight path. In a
non-Abelian theory the phase is a path-ordered matrix, and the ordering is the whole content of the approximation.
What is the object in a free theory, where there is no connection to order?

**The claim.** The eikonal phase is $e^{ip\cdot x}$, a number, because there is no connection to order along the
path. The corner's object is one-dimensional where the strong sector's is $\mathrm{SU}(3)$-valued, and the only
structure the phase carries is the constant polarisation it transports.

**The answer.**

$$
\boxed{\;W_{\mathrm{free}}(x)=e^{ip\cdot x}\in\mathrm{U}(1)
\qquad\text{against}\qquad
W_{\mathrm{QCD}}=\mathcal P\exp\left(ig_s\oint A_{\imath}\mathrm dx_{\imath}\right)\in\mathrm{SU}(3).\;}
$$

**The four parts.** (1) The corner is $\varepsilon_{\mathrm{ad}}\to0$; the coordinate is the wavelength over the apparatus's
length. (2) The term it exploits is the phase of the propagator, $e^{-ip\cdot(x-y)}$; the term it deletes is the
path-ordered exponential's non-Abelian part. (3) The number it prints is the accumulated phase
$2\pi L/\lambda=1/\varepsilon_{\mathrm{ad}}=1.6\times10^{11}$ for the electron at $L=6.19\times10^{32}$, and the matrix is the identity.
(4) What it refuses is a colour rotation along the path: there is no path-ordered structure to compute.

**Standing.** The propagator is the free one of [the Chain
article](../articles_physics/the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators.html); the
strong sector's Wilson line is stated in [the Wilson-line
article](../articles_physics/the-wilson-line-as-the-eikonal-a-phase-that-is-an-element-of-su-three.html). This
article is the comparison, and its content is a dimension count.

## The Chain

The eikonal phase is the leading term of the propagator at short wavelength, and the chain to it has three links.

**The propagator.** The free propagator in position space is

$$
G(x-y)=\int \mathrm d^{4}p\,\frac{e^{-ip\cdot(x-y)}}{p^{2}-m^{2}+i\epsilon}.
$$

Its phase is $e^{-ip\cdot(x-y)}$, and its modulus is fixed by the pole. There is no matrix structure: the propagator
is a scalar times the identity in colour and spin.

**The eikonal limit.** At short wavelength the integral is dominated by the pole, and the stationary-phase
approximation gives a phase along the straight line from $y$ to $x$. The line is the ray of [the ray-limit
article](../articles_physics/the-ray-limit-of-a-free-field-is-exact-for-a-plane-wave-and-wrong-by-epsilon-for-a-packet.html),
and the phase is its action.

**The third link.** In an interacting theory the third link is the resummation of soft exchanges along the line, and
each exchange multiplies a generator of the gauge group. The product is path-ordered because the generators do not
commute. Here there are no exchanges, so the product has one factor and the ordering is vacuous.

**What the chain produces.** A phase, a direction and a polarisation. The phase is $p\cdot x$; the direction is the
ray; the polarisation is the little-group label, constant along the ray. No colour index appears anywhere.

## The Solutions

The solutions of the free equation make the phase explicit, and the explicit form is a number.

**The plane wave.** A solution is $u_{p,s}e^{-ip\cdot x}$. The phase is the exponent; the spinor $u_{p,s}$ is the
polarisation. The phase is a $\mathrm{U}(1)$ element, and the spinor is a vector in a finite-dimensional
representation of the Lorentz group. Neither carries a colour matrix.

**The accumulated phase.** Over a path of length $L$ in the direction of $p$,

$$
\Phi=\frac{2\pi L}{\lambda_m}=\frac{1}{\varepsilon_{\mathrm{ad}}},
$$

the number of reduced carrier wavelengths in the apparatus. It equals $p\cdot L$ when $p=m$, which is the
case in which the carrier's wavelength is its own Compton length. For the electron at $L=6.19\times10^{32}$ it is
$1.6\times10^{11}$. The number is large, and it is the number the eikonal approximation is an expansion in.

**The modulus.** The phase has modulus one. A Wilson line also has modulus one in the matrix sense
($W^{\dagger}W=1$), but its entries are complex numbers that rotate under the gauge group. The free phase's single
entry is a complex number of modulus one that rotates under nothing.

**The stationary-phase line.** The path that dominates the propagator is the straight line, because the free action
$p\cdot(x-y)$ is linear. In a background the dominant path is curved and the phase is the integral along it; here
the integral is a product.

## Neighbouring Objects

The eikonal phase sits next to three other phases, and the comparison fixes its identity.

**The Wilson line.** In QCD

$$
W=\mathcal P\exp\left(ig_s\int A_{\imath}\mathrm dx_{\imath}\right)
$$

is an $\mathrm{SU}(3)$ matrix. Its trace gives a colour-singlet amplitude; its path ordering is the statement that
the gluon field at different points does not commute with itself. Here $A_{\imath}=0$ and $g_s=0$, so $W=1$: the identity
matrix, and the identity is the only matrix the layer can produce.

**The Aharonov–Bohm phase.** A $\mathrm{U}(1)$ line can be non-trivial even with $F=0$, if the potential is pure
gauge. Here the potential is zero, not pure gauge, so the line is trivial. The distinction matters: the free layer has
no gauge field at all, not a flat one.

**The Berry phase.** A geometric phase from a parameter loop. The layer has no parameters that vary along a path,
so there is no loop and no phase. The eikonal phase is dynamical, not geometric.

**The table.**

| object | group | dimension | ordered | here |
|---|---|---|---|---|
| eikonal phase | $\mathrm{U}(1)$ | $1$ | no | $e^{ip\cdot x}$ |
| Wilson line | $\mathrm{SU}(3)$ | $3$ | yes | $1$ |
| Aharonov–Bohm | $\mathrm{U}(1)$ | $1$ | no | no potential |
| Berry phase | $\mathrm{U}(1)$ | $1$ | no | no loop |

The first row is the layer's; the second is the strong sector's; the last two are absent for different reasons.

## The Effective Theory

The eikonal is an effective description of the propagator at short wavelength, and its expansion parameter is the
corner's.

**The expansion.** The eikonal approximation expands the propagator in $\lambda/L=\varepsilon_{\mathrm{ad}}$. The leading term is
the phase; the first correction is the diffraction of [the ray-limit
article](../articles_physics/the-ray-limit-of-a-free-field-is-exact-for-a-plane-wave-and-wrong-by-epsilon-for-a-packet.html).
In a free theory the leading term is exact for a plane wave, so the expansion has one term on that class.

**The non-Abelian version.** In QCD the expansion is in $\alpha_s\ln(1/x)$ as well as in $\varepsilon_{\mathrm{ad}}$, and the
double logarithm is the famous remainder. Here $\alpha_s=0$, so the logarithm's coefficient is zero and the remainder
is the diffraction alone. The two remainders are different objects, and the article's dimension count is what
separates them.

**The observable.** The eikonal phase is observable as an interference phase between two paths. The phase difference
$p\cdot\Delta x$ is the fringe position's argument; the colour matrix would be observable as a rotation of the
colour state, and there is none.

**The bookkeeping.** One phase, one direction, one polarisation, one number. The layer's eikonal has four objects and
the strong sector's has four plus a matrix. That surplus is the interaction, and its absence is the article.

## The Promotion

The phase is a number, and the reason it is a number is that the promotion has nothing to promote: the classical
action of a free trajectory is quadratic, so the semiclassical approximation to the propagator is the propagator.

**The phase oscillates faster as the corner approaches.** The propagator's phase is $S_{\mathrm{cl}}$, so
sending $\varepsilon_{\mathrm{cls}}\to0$ does not switch the phase off — it makes it oscillate infinitely fast, which is precisely why
the stationary point dominates. The corner's mechanism is therefore an oscillation argument, and the free case is the
one in which the argument is exact rather than asymptotic: there is one stationary point and no saddle competition.

**The modulus carries the constant.** The prefactor of the formula below carries the action constant: its modulus comes with
the action constant to the three-halves power in general units, and that constant is one here, because the prefactor is where the density of states enters. That is the only place in the propagator
where the constant would appear to a positive power rather than as its reciprocal in the exponent. A reader who asks where the
constant sits in a Green's function should be pointed at the prefactor and not at the exponential.

**The path integral's phase.** A propagator is

$$
K(x,x')=\int\mathcal D\xi\ \exp\!\left(iS[\xi]\right),
$$

and the stationary-phase evaluation gives $\exp(iS_{\mathrm{cl}})$ times a determinant. For a quadratic action
the stationary phase is exact, and the determinant — the Van Vleck factor — is a function of the endpoints only. So
the phase of the free propagator is the classical action, with no correction at any order:

$$
K_{\mathrm{free}}(x,x')=\left(\frac{m}{2\pi i T}\right)^{3/2}
\exp\!\left(i\left(\frac{m|\mathbf x-\mathbf x'|^{2}}{2T}\right)\right).
$$

For a plane wave the bracket is $p\cdot(x-x')$ and the phase is $p\cdot x$, which is the eikonal phase of the
previous section with $\varepsilon_{\mathrm{ad}}$ in the denominator.

**What promotion would add.** In an interacting theory the same formula acquires a series: the determinant's
logarithm is a one-loop term, the cubic terms of the action give two-loop terms, and the phase becomes
$S_{\mathrm{cl}}$ plus a series in the loop expansion parameter. Every term of that series is a diagram. The layer has one term,
because the action is quadratic and every higher vertex is absent — the same reason [the empty diagram](../articles_physics/the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section.html)
has no diagram in it.

**The number.** The accumulated phase over $L=6.19\times10^{32}$ for the electron is $1.6\times10^{11}$, which is the action
itself: $pL$ at $p=m$. A large phase is exactly what makes a stationary-phase argument work, and
here the argument does not merely work, it terminates.

**What the promotion refuses.** A quantum correction to a phase. The prefactor is the Van Vleck determinant,
a function of the endpoints alone, and the term that would follow it at the next relative order is built from the
action's cubic and higher derivatives — every one of which is zero. So the series stops at the first term,
and the phase is classical in the exact sense: it is the classical action, and the classical action is all there
is.

## Checks

1. The free phase. $W=e^{ip\cdot x}$, a $\mathrm{U}(1)$ element of modulus one.
2. The accumulated phase. $\Phi=2\pi L/\lambda_m=2\pi(6.19\times10^{32})/(2.39\times10^{22})=1.6\times10^{11}$,
   which is $1/\varepsilon_{\mathrm{ad}}$.
3. The Wilson line. With $A_{\imath}=0$ and $g_s=0$, $\mathcal P\exp(0)=1$, the identity of $\mathrm{SU}(3)$.
4. The dimensions. $\mathrm{U}(1)$ has one entry; $\mathrm{SU}(3)$ has nine entries and eight generators.
5. The path ordering. A product of one factor is ordered; the ordering is vacuous.
6. The polarisation. Two transverse states for the photon, three for a massive vector, and no colour index for
   either.

## Summary

The eikonal phase of a free propagator is a number, $e^{ip\cdot x}$, because there is no connection to order along
the path. The strong sector's phase is an $\mathrm{SU}(3)$ matrix because the gluon field does not commute with
itself.

The corner's object is therefore one-dimensional, and the only structure it carries is the constant polarisation it
transports. The accumulated phase is $1/\varepsilon_{\mathrm{ad}}$, which is $1.6\times10^{11}$ for the electron at $L=6.19\times10^{32}$.

That is the article's content: a line and not a path-ordered matrix, and the difference is exactly the interaction
the ray deleted.

## Summary of Notation

| symbol | meaning |
|---|---|
| $W$ | the eikonal phase or Wilson line |
| $\mathcal P$ | path ordering |
| $A_{\imath}$ | the gauge potential, zero here |
| $g_s$ | the strong coupling, zero here |
| $\Phi$ | the accumulated phase $2\pi L/\lambda_m=1/\varepsilon_{\mathrm{ad}}$ |
| $\varepsilon_{\mathrm{ad}}$ | the short-wavelength coordinate |
| $K(x,x')$ | the propagator as a path integral |
| $S_{\mathrm{cl}}$ | the action on the classical path, quadratic here |
| Van Vleck factor | the determinant multiplying $\exp(iS_{\mathrm{cl}})$ |

## Further Reading

- [The Wilson Line as the Eikonal: A Phase That Is an Element of $\mathrm{SU}(3)$](../articles_physics/the-wilson-line-as-the-eikonal-a-phase-that-is-an-element-of-su-three.html). The object this one is compared with.
- [The Ray Limit of a Free Field Is Exact for a Plane Wave and Wrong by $\varepsilon_{\mathrm{ad}}$ for a Packet](../articles_physics/the-ray-limit-of-a-free-field-is-exact-for-a-plane-wave-and-wrong-by-epsilon-for-a-packet.html). The line the phase runs along.
- [The Chain of the Free Layer: The Gaussian Functional and the Four Propagators](../articles_physics/the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators.html). The propagator whose phase this is.
- [Interference Without a Force: What the Corner Deletes and What Survives It](../articles_physics/interference-without-a-force-what-the-corner-deletes-and-what-survives-it.html). Where the phase is measured.
- [The Free Gauge Structure: Invariance Without a Vertex](../articles_physics/the-free-gauge-structure-invariance-without-a-vertex.html). Why the connection is absent.
- [The Empty Diagram: The Free $S$-Matrix and Why There Is No Cross Section](../articles_physics/the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section.html). The diagram the series would have drawn.
