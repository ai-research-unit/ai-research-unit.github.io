# __The Ray Limit of a Free Field Is Exact for a Plane Wave and Wrong by $\varepsilon_{\mathrm{ad}}$ for a Packet__

----> <a href="../articles_physics_simplified/the-ray-limit-of-a-free-field-is-exact-for-a-plane-wave-and-wrong-by-epsilon-for-a-packet_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The short-wavelength corner replaces a wave by a ray. In an interacting theory that replacement
is an approximation with a known error. In a free theory the curvature is zero. Does the approximation become exact,
and if so, for which objects?

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The claim.** With zero curvature the transport equation is trivial and the polarisation is constant along a
straight ray, so a plane wave is reproduced exactly, at every order. The entire remainder is the diffraction of a
packet, of order $\varepsilon_{\mathrm{ad}}$. At $L=2.468\,312\times10^{32}$ the electron gives
$\varepsilon_{\mathrm{ad}}=9.5326\times10^{21}/(2\pi\times2.468\,312\times10^{32})=6.1\times10^{-12}$, and that single number is the whole budget of
the corner.

**The answer.**

$$
\boxed{\;\text{plane wave}:\ \text{remainder}=0\ \text{at every order};
\qquad
\text{packet}:\ \text{remainder}=\mathcal O(\varepsilon_{\mathrm{ad}})=6.1\times10^{-12}.\;}
$$

**The four parts.** (1) The corner is $\varepsilon_{\mathrm{ad}}\to0$; the coordinate is the carrier's wavelength over the
apparatus's length. (2) The term it deletes is the diffraction term of the envelope equation, the $\nabla^{2}A$ of
the transport equation. (3) The number it prints is $6.1\times10^{-12}$ for the electron at $L=2.468\,312\times10^{32}$, and $0$ for a
plane wave. (4) What it refuses is a uniform error: the corner is exact on one class of solutions and approximate on
another, and the class is decided by the source.

**Standing.** The carrier is a Dirac field with mass $m_e$ and Compton wavelength $9.5326\times10^{21}$; the
apparatus's length is $L=2.468\,312\times10^{32}$. The field is written as an envelope times a fast phase, and the corner is the limit in
which the phase is fast against the envelope.

## The Solutions

The eikonal substitution produces two equations, and in a free theory the second is trivial.

**The substitution.** Write

$$
\xi(x)=A(x)\,e^{iS(x)/\varepsilon_{\mathrm{ad}}},
$$

with $A$ a slowly varying amplitude and $S$ a fast phase. The wave operator acting on $\xi$ gives, order by order
in $\varepsilon_{\mathrm{ad}}$,

$$
\mathcal O(\varepsilon_{\mathrm{ad}}^{-2}):\quad k^{2}-m^{2}=0,
\qquad
\mathcal O(\varepsilon_{\mathrm{ad}}^{-1}):\quad k\cdot\partial A+\tfrac12(\partial\cdot k)A=0,
$$

where $k_{\imath}=\partial_{\imath} S$. The first equation is the dispersion; the second is the transport equation.

**The free transport.** In a free theory $k_{\imath}$ is constant along the ray, because the dispersion $k^{2}=m^{2}$ has
no $x$-dependence. So $\partial\cdot k=0$ and the transport equation is

$$
k\cdot\partial A=0,
$$

which says that $A$ is constant along the direction $k$. The polarisation is a constant vector in the same sense:
the little-group label does not change along a straight line.

**The plane wave.** For $A$ constant and $S=k\cdot x$ the ansatz is a plane wave, and the two equations are solved
exactly. There is no remainder at any order, because the exact solution is the ansatz. The corner is not an
approximation on this class; it is an identity.

**The packet.** For $A$ a Gaussian of width $w$, the transport equation is satisfied at leading order, and the first
correction comes from the $\nabla^{2}A$ that the eikonal expansion dropped. Its relative size is

$$
\frac{\nabla^{2}A}{k^{2}A}\sim\frac{1}{k^{2}w^{2}}=\left(\frac{\lambda}{2\pi\,w}\right)^{2},
$$

which is $(2\pi\varepsilon_{\mathrm{ad}})^{2}$ when $w\sim L$. The amplitude error is therefore of order $(2\pi\varepsilon_{\mathrm{ad}})^{2}$ and the phase
error of order $\varepsilon_{\mathrm{ad}}$; the corner's budget is the phase error.

## The Chain

The chain from the density to the ray is the chain from an operator to its characteristics, and in a free theory the
characteristics are straight.

**The symbol.** The density gives the quadratic operator $K$; its symbol is $K(k)=k^{2}-m^{2}$. The dispersion
$K(k)=0$ is the eikonal equation, and the rays are the bicharacteristics of the symbol:

$$
\frac{\mathrm dx_{\imath}}{\mathrm d\tau}=2k_{\imath},
\qquad
\frac{\mathrm dk_{\imath}}{\mathrm d\tau}=-\partial_{\imath}K(k)=0 .
$$

So the rays are straight lines in the direction $k$, and the momentum is constant along each.

**The comparison with a curved background.** In a curved background or a medium the symbol depends on $x$ and the
rays bend; the transport equation acquires a connection term and the polarisation rotates. Here the symbol is
constant, the connection is zero, and the polarisation does not rotate. That is why the article can say "a line and
not a path" without qualification.

**What the chain does not contain.** A scattering vertex, a refractive index, a background field. Each would make the
symbol $x$-dependent and the transport non-trivial. Their absence is the free layer's, and it is what makes the
corner exact for a plane wave.

**The chain's output.** The ray's direction, its phase $e^{ik\cdot x}$, and its constant polarisation. Those three
are the whole of the corner's object, and the next article is about the third.

## Neighbouring Objects

The packet is the neighbouring object that makes the corner an approximation, and its diffraction is the remainder.

**The Fresnel number.** For an aperture of size $a$ at distance $L$ the diffraction is governed by

$$
N_F=\frac{a^{2}}{\lambda L}.
$$

For $a=2.468\,312\times10^{31}$, $\lambda=5.9239\times10^{22}$ and $L=2.468\,312\times10^{32}$, $N_F=4.2\times10^{7}$: the geometric limit is excellent,
and the corner's error is $1/N_F=2.4\times10^{-8}$.

**The relation to $\varepsilon_{\mathrm{ad}}$.** $N_F=(a^{2}/L^{2})/(\lambda/L)=\varepsilon_{\mathrm{ad}}^{-1}(a^{2}/2\pi\,L^{2})$. The two
parameters agree when $a\sim L$, which is the case the article has in mind; for a small aperture the Fresnel number is
the better bookkeeping. The corner's $\varepsilon_{\mathrm{ad}}$ is the version that needs no aperture.

**The packet's spread.** A packet of width $w$ spreads by an angle $\theta\sim\lambda/(2\pi\,w)$, so after a distance
$L$ its width grows by $\theta L=2\pi\varepsilon_{\mathrm{ad}} L^{2}/w$. For $w=L$ the growth is $2\pi\varepsilon_{\mathrm{ad}} L$, which is the
corner's remainder in position space.

**What the neighbour shows.** The corner is exact for a plane wave because a plane wave has no envelope to diffract.
It is approximate for a packet because a packet has one. The distinction is not a defect of the corner; it is the
corner's definition.

## The Applications

The applications are the places where the two classes are distinguished in practice.

**The plane-wave tests.** A scattering calculation that uses plane waves in and out is using the corner exactly, and
its free parts have no eikonal error. The error in such a calculation comes from the interaction, and the layer has
none.

**The beam.** A beam of finite width is a packet. Its ray optics is good when $N_F\gg1$, and the corner's
$6.1\times10^{-12}$ is the phase error for the electron at $L=2.468\,312\times10^{32}$. For a proton the Compton wavelength is
$5.1835\times10^{18}$ and the error is $3.3\times10^{-15}$; for the top it is $1.8\times10^{-17}$.

**The interference experiment.** Two paths of a packet interfere, and the corner deletes the diffraction of each.
What survives is the geometric phase difference; [the interference
article](../articles_physics/interference-without-a-force-what-the-corner-deletes-and-what-survives-it.html) is about
what that deletion means for the fringes.

**The limit of the application.** The corner is not an error bar on the layer. It is an error bar on the layer's use
of a packet, and the number $6.1\times10^{-12}$ is the bar's height for one carrier at one apparatus.

## The Field Equation

The chain fixes the ray; the equation also fixes the amplitude, and the amplitude is where the corner's parameter is
actually read.

**The flux through a ray tube.** The transport equation has an integral form: for a bundle of rays of cross-section
$A_\perp$ the quantity $a^{2}|\mathbf k|A_\perp$ is constant along the bundle. In a medium with a refractive index the
bundle narrows and $a$ grows, which is focusing. Here the rays are parallel, $A_\perp$ is constant, and $a$ is
constant. The amplitude's constancy is therefore a statement about the tube's geometry and not about the equation's
being empty.

**The slowness the corner measures.** The amplitude varies over the apparatus's scale $L$ and the phase over
$\lambda_m$. Their ratio is the reciprocal of the corner,

$$
\frac{L}{\lambda_m}=\frac{1}{2\pi\varepsilon_{\mathrm{ad}}}=2.6\times10^{10},
$$

and the amplitude's *relative* change across one reduced wavelength is $\varepsilon_{\mathrm{ad}} L\,|\nabla a|/a\sim\varepsilon_{\mathrm{ad}} L/w$,
with $w$ the packet's width. At $L=2.468\,312\times10^{32}$ and $w=2.468\,312\times10^{31}$ that is $6.1\times10^{-11}$: this number, and not the phase
$1/\varepsilon_{\mathrm{ad}}=1.6\times10^{11}$, is what multiplies the leading correction. A large phase and a slow envelope are the
two halves of the same statement, and only the second is small.

**Why a plane wave is exact.** For a plane wave $a$ is constant everywhere, so the transport equation is satisfied
identically at every order and every correction vanishes. The remainder is not small, it is zero. A packet has
$\nabla a\neq0$, and its corrections are the diffraction terms, one power of $\varepsilon_{\mathrm{ad}} L/w$ each. This is the
precise sense in which the corner is exact for a plane wave and wrong for a packet.

**Where the error sits.** The leading correction to the field is the amplitude's gradient term,
$\varepsilon_{\mathrm{ad}} L\,\nabla a/a$, and the leading correction to the *intensity* is its square. So an experiment that
measures an intensity is quadratic in the corner's parameter while one that measures a phase is linear. The same
statement appears in [the interference article](../articles_physics/interference-without-a-force-what-the-corner-deletes-and-what-survives-it.html)
as the difference between a fringe position and a fringe contrast.

**What the equation refuses.** A caustic. A caustic is a place where $A_\perp\to0$ and $a\to\infty$, and it needs
neighbouring rays to converge; convergence needs curvature, and the layer's curvature is zero. The refusal is the
same one the chain records about the symbol, read on the amplitude instead of on the phase: nothing focuses because
nothing bends.

## Checks

1. The electron's coordinate. $\varepsilon_{\mathrm{ad}}=9.5326\times10^{21}/(2\pi\times2.468\,312\times10^{32})=6.1\times10^{-12}$.
2. The accumulated phase. $2\pi\,L/\lambda_e=1/\varepsilon_{\mathrm{ad}}=1.6\times10^{11}$ rad over $L=2.468\,312\times10^{32}$.
3. The phase error. $2\pi\varepsilon_{\mathrm{ad}}=3.8\times10^{-11}$ rad, the corner's budget in rad.
4. The Fresnel number. $N_F=a^{2}/(\lambda L)=6.0926\times10^{62}/(5.9239\times10^{22}\times2.468\,312\times10^{32})=4.2\times10^{7}$.
5. The amplitude error. $(\lambda/2\pi\,w)^{2}=(2\pi\varepsilon_{\mathrm{ad}})^{2}=1.5\times10^{-21}$ for $w=L$.
6. The plane-wave remainder. Zero at every order, because the exact solution is the ansatz.

## Summary

The short-wavelength corner replaces a wave by a ray. In a free theory the transport equation is trivial, the
polarisation is constant and the rays are straight, so a plane wave is reproduced exactly at every order.

A packet is not. Its envelope diffracts, and the diffraction is the corner's entire remainder: of order
$\varepsilon_{\mathrm{ad}}$, which is $6.1\times10^{-12}$ for the electron at $L=2.468\,312\times10^{32}$.

The corner is therefore exact on one class of solutions and approximate on another, and the class is decided by the
source. That is the sharpest statement of what a corner can be: not an error uniformly small, but an error whose size
depends on the object it is applied to.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\varepsilon_{\mathrm{ad}}$ | $\lambda_m/(2\pi\,L)$, the corner's coordinate |
| $A$ | the envelope |
| $S$ | the phase, with $k_{\imath}=\partial_{\imath} S$ |
| $k_{\imath}$ | the wave vector |
| $N_F$ | the Fresnel number $a^{2}/(\lambda L)$ |
| $w$ | the packet's width |
| $a(x)$ | the amplitude of the eikonal ansatz |
| $\Phi$ | the eikonal phase, measured in units of $L$ |
| $a^{2}\partial\Phi$ | the transported flux, divergence-free |

## Further Reading

- [Nine Carriers Without a Wavelength: Why the Corner Cannot Be Stated for the Photon and the Gluons](../articles_physics/nine-carriers-without-a-wavelength-why-the-corner-cannot-be-stated-for-the-photon-and-the-gluons.html). Whose coordinate this is.
- [Interference Without a Force: What the Corner Deletes and What Survives It](../articles_physics/interference-without-a-force-what-the-corner-deletes-and-what-survives-it.html). The two-path version.
- [The Eikonal Phase of a Free Propagator: A Line and Not a Path-Ordered Matrix](../articles_physics/the-eikonal-phase-of-a-free-propagator-a-line-and-not-a-path-ordered-matrix.html). The phase the ray carries.
- [The Free Particle and Wave Packets in Biquaternionic Form](../articles_physics/the-free-particle-and-wave-packets-in-biquaternionic-form.html). The packet before the corner.
- [The Neighbouring Objects of the Case With No Force](../articles_physics/the-neighbouring-objects-of-the-case-with-no-force.html). What sits next to the ray when the force is absent.
