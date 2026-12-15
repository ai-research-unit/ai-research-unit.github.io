# __The Wilson Line as the Eikonal: A Phase That Is an Element of $\mathrm{SU}(3)$__

----> <a href="../articles_physics_simplified/the-wilson-line-as-the-eikonal-a-phase-that-is-an-element-of-su-three_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The corner.** Corner 4, coordinate $\varepsilon_{\mathrm{ad}}=\lambda/(2\pi L)\to0$. The corner's chain runs from the density to the
cross section, and its middle link is this article's subject.

**The term it exploits.** The bilinear's coupling to the target's field, summed over scatterings. The sum is a path
ordered exponential, and the article's claim is that it is an element of $\mathrm{SU}(3)$ and not a phase.

**The number it prints.** The single-scattering phase is of order $\alpha_s=0.2672$; the two-scattering commutator term
is of order $\alpha_s^2=0.0714$; and the eikonal matrix's trace is bounded by $N_c=3$, so the cross section is a trace
of a product of matrices and not a product of phases.

**What it refuses.** It refuses the abelian picture in which the eikonal is a number. It refuses the truncation at one
scattering, because the commutator's term is a quarter of the first at these couplings. And it refuses the Wilson line
as a gauge-invariant object on its own: it is gauge covariant along a path, and the path is the eikonal approximation's
content.

**The answer.**

$$
\boxed{\;U(x_\perp)=\mathcal P\exp\!\left(ig_s\int_{-\infty}^{\infty}dx_{+}\,A_{-}(x_{+},x_\perp)\right)\in\mathrm{SU}(3),
\qquad \mathrm{tr}\,U=\sum_{\imath=1}^{3}e^{i\theta_{\mathrm{pha},i}},\qquad \lvert\mathrm{tr}\,U\rvert\le3\;}
$$

**Standing.** $N_c=3$ imported; $A_{-}=A_{-,a}T_{a}$ in the fundamental; the path is the light-like line at fixed
$x_\perp$. The three phases $\theta_{\mathrm{pha},i}$ are the eigenvalues' phases.

## The Chain

**The first link.** The density's bilinear couples the parton to the target's field. In the corner the parton's
transverse position is frozen over the target's length, so the coupling is evaluated on a straight light-like line.

**The second link.** Summing the scatterings along the line gives the path-ordered exponential. The ordering is
required because the fields at different $x_{+}$ do not commute: $[A_{-}(x_1),A_{-}(x_2)]\neq0$.

**The third link.** The amplitude is the Wilson line's matrix element between the parton's initial and final colour
states; the cross section is its modulus squared, traced over the colours. So the chain ends in a trace of a product.

**Why the phase is a matrix.** A single scattering gives $1+ig_s\int A_{-}$: the identity plus a matrix. Two scatterings
give a product of two such factors, and the product's antisymmetric part is the commutator, which is the $f_{ab}$ term.
So the second order is where the non-abelian content enters the chain.

**What the eikonal approximation gave up.** It gave up the parton's transverse motion during the passage, which is
legitimate when the deflection angle is small. It gave up nothing about the colour: the colour matrix is kept exactly.

**What the chain's end looks like.** A trace of $N_c\times N_c$ matrices, bounded by $N_c$, built from three phases.
The cross section's colour dependence is the eigenvalues' distribution and not a single number.

## The Solutions

**The one-scattering solution.** $U\approx1+ig_s\int A_{-}$: the cross section is the Born term, of order $\alpha_s$.

**The two-scattering solution.** $U\approx1+ig_s\int A_{-} -\tfrac12g_s^2\int A_{-}(x_1)A_{-}(x_2)$, and the antisymmetric
part gives the commutator term of order $\alpha_s^2$. At $\alpha_s=0.2672$ that is $0.0714$: a quarter of the first
term, and not negligible.

**The exponentiated singlet solution.** For a colour singlet the product's trace reduces to a sum of phases and
exponentiates; the article on colour transparency is where that is used. The octet does not, and the difference is the
$f_{ab}$ term.

**The eigenvalues' picture.** $\mathrm{tr}\,U=\sum_ie^{i\theta_{\mathrm{pha},i}}$ with three phases. A measurement of the trace's
modulus is a measurement of the phases' spread, and the spread is the colour rotation the target imposed.

**What the solutions refuse.** They refuse a single number for the phase, refuse the one-scattering truncation at these
couplings, and refuse the identification of the trace with a probability without the appropriate normalization.


**The trace and its bound.** The Wilson line is an element of $\mathrm{SU}(3)$, so its eigenvalues are three phases
$\theta_{\mathrm{pha},i}$ summing to zero modulo $2\pi$, and $\mathrm{tr}\,U=\sum_ie^{i\theta_{\mathrm{pha},i}}$ is bounded by $3$ in magnitude.
That bound is the corner's most robust statement: however strong the field, the phase cannot accumulate without bound in
the trace, because the trace is a unitary matrix's.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The phase's size.** A single line through a field of strength $A$ and length $L$ accumulates $\theta_{\mathrm{pha}}\sim g_sAL$, and
at $g_s=1.5$, $A\sim T^2=4.27\times10^{-41}$ and $L=1.23\times10^{20}$ the phase is $1.5$ — of
order one. So the eikonal phase is not a small expansion parameter at hadronic lengths, and the exponentiation is what
keeps the answer bounded.

**What the solutions establish.** A unitary phase, a bound of $3$, and an accumulated angle of order one at $1.23\times10^{20}$. The
three together are the reason the eikonal is written as a phase and not as a series: the series would need many terms
where the phase needs one exponential.

## The Effective Theory

**The eikonal propagator.** A fast particle's propagator becomes $1/(k_{+}+i\epsilon)$ in the eikonal limit, because its
transverse and minus components are negligible against its large plus component. The substitution is the effective
theory's whole content: the particle becomes a static colour source moving at the speed of light, and its interactions
become a phase.

**The size of the neglected terms.** The correction to the eikonal propagator is of order $k_\perp/(xE)$, which at
$x=0.1$, $E=3.27\times10^{-19}$ and $k_\perp=3.27\times10^{-20}$ is $1/10=0.1$: ten per cent. At $x=0.01$ it is one per cent, and at
$x=10^{-4}$ it is $10^{-3}$. So the effective theory's accuracy is a function of $x$, and that is the same parameter
that appears in the logarithm.

**What the effective theory refuses.** An eikonal exact at finite energy. The approximation is the leading term of an
expansion in $k_\perp/(xE)$, and the corner prints the expansion's parameter with the phase, so that the reader knows
which of the two numbers is exact and which is approximate.

## The Applications

**The phase in the S-matrix.** A scattering amplitude in the eikonal approximation is the Wilson line's matrix element,
so the cross section is $|1-\mathrm{tr}\,U/3|^2$ for a single-line probe. With $\mathrm{tr}\,U=3e^{i\theta_{\mathrm{pha}}}$ that is
$2-2\cos\theta_{\mathrm{pha}}=4\sin^2(\theta_{\mathrm{pha}}/2)$, which at $\theta_{\mathrm{pha}}=\pi/2$ is $2$: the phase's size sets the cross section's
interference.

**What the application measures.** The phase is not an observable; the interference is. So the corner's content is that
the Wilson line's eigenvalues, three phases, are what the cross section samples, and a measurement of the cross section
is a measurement of their differences.

**What the applications refuse.** A phase-free eikonal. The eikonal amplitude is a phase and the phase is unitary, so a
calculation that treats the eikonal as a small perturbation of the identity is treating a unitary matrix as close to
one — which is true only when all three phases are small, and at $1.23\times10^{20}$ they are not.

## The Particular Cases

**The abelian case.** $U=e^{i\theta_{\mathrm{pha}}}$ with one phase: the trace is a number of modulus one and the commutator is zero.
The case is the eikonal of QED, and the difference is the whole non-abelian content.

**The pure-gauge case.** The Wilson line is still defined, but there is no parton to multiply it by. The case isolates
the line from the chain.

**The thick-target case.** Many scatterings: the phases' spread grows and the trace's modulus falls. The case is the
one in which the eikonal's matrix character is most visible.

**The thin-target case.** One scattering: the trace's modulus is near three and the Born term is the answer. The case
is the corner's other end.

## Checks

1. **The first-order phase.** $\alpha_s=0.2672$: the single-scattering term's size.
2. **The second-order term.** $\alpha_s^2=0.0714$: a quarter of the first, and the commutator's order.
3. **The trace's bound.** $\lvert\mathrm{tr}\,U\rvert\le N_c=3$, with equality when all three phases coincide.
4. **The phases' count.** Three eigenvalues for $N_c=3$; a general $\mathrm{SU}(3)$ element has eight parameters and the
   Wilson line explores all of them.
5. **The generators' count.** Eight, from $N_c^2-1=8$.
6. **The commutator's coefficient.** $f_{ab}$ with $f_{123}=1$: the structure constants are what make the second term
   non-zero.

## Summary

The corner's chain runs from the density to the cross section through a Wilson line, and the line's value is an element
of $\mathrm{SU}(3)$: a path-ordered exponential with three eigenvalues, whose trace is bounded by three.

The first scattering is of order $\alpha_s$ and the second's commutator term of order $\alpha_s^2=0.071$, so the
non-abelian content enters at the second order and is a quarter of the first at these couplings.

The corner refuses the phase as a number, refuses the one-scattering truncation, and refuses the line's gauge
invariance on its own. The line is covariant along a path, and the path is the eikonal's content.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $U(x_\perp)$ | the Wilson line at transverse position $x_\perp$ |
| $A_{-}$ | the light-cone component of the field, $A_{-,a}T_{a}$ |
| $\mathcal P$ | path ordering |
| $\theta_{\mathrm{pha},i}$ | the three eigenvalue phases |
| $N_c$ | $3$ |
| $\alpha_s$ | $0.2672$ |

## Further Reading

- [Two Ratios and Neither Is $2\pi Z\alpha_u$](../articles_physics/two-ratios-and-neither-is-z-alpha-the-photon-and-the-parton-in-one-corner.html). The corner's parameters.
- [Colour Transparency](../articles_physics/colour-transparency-why-the-singlet-exponentiates-and-the-octet-does-not.html). Where the trace exponentiate or not.
- [The Glauber Gluon](../articles_physics/the-glauber-gluon-the-mode-the-corner-keeps-and-the-coulomb-one-it-drops.html). The mode that builds the line.
- [Jets: The QCD Cross Section and the Infrared Structure](../articles_physics/jets-the-qcd-cross-section-and-the-infrared-structure.html). The chain's end.
