# __The First Neglected Term Is a Constant: What a Free Theory's Loop Expansion Leaves__

----> <a href="../articles_physics_simplified/the-first-neglected-term-is-a-constant-what-a-free-theory-s-loop-expansion-leaves_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The loop expansion is an expansion in powers of the quantum of action. Its first term is
the classical action, its second the Gaussian integral around the saddle, its third a diagram with one vertex.
The free layer has no vertex. So what is the expansion, where does it stop, and what is the term a reader would
have to neglect if he wanted to go one order further?

**The claim.** The series has two terms, and its second term is a constant. The Gaussian determinant is the last
term that can be written, its logarithm is the vacuum energy density, and the term after it needs a vertex and is
therefore exactly zero. The corner's remainder is not a correction to a row, a mass or a propagator: it is one
number added to the action, and the only way to see that number is to compare two boundary conditions.

**The answer.**

$$
\boxed{\;\Gamma[\phi_{\mathrm{cl}}]=S_{\mathrm{cl}}[\phi_{\mathrm{cl}}]+\frac{h}{2\pi}\,(\text{constant})+0\cdot\frac{h^{2}}{4\pi^{2}}+\cdots\;}
$$

**The four parts.** (1) The corner is the classical limit, $\varepsilon_{\mathrm{cls}}\to0$, and the coordinate it moves is the one the
loop expansion counts in. (2) The term it *exploits* is the Gaussian determinant $\det K^{-1/2}$; the term it would
*delete* at the next order is a diagram with one vertex, and there is none. (3) The number it prints is $0$: the
coefficient of every non-constant term in $\frac{h}{2\pi}$ is zero. (4) What it refuses is a truncation error — there is no
order at which anything is left out, only a constant that is there.

**Standing.** The density is $\mathcal L_{\mathrm{free}}$, twenty-nine rows, no vertex, ten parameters. The
functional integral is Gaussian, so its determinant is computable and its logarithm is translation invariant. The
one divergence is the vacuum energy, removed by normal ordering; the one observable remainder is the Casimir
difference. Both are stated in [the Regulator article](../articles_physics/the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html).

## Origin of the Model

The loop expansion is a bookkeeping of powers of $\frac{h}{2\pi}$, and in a theory with no vertex the bookkeeping stops after
one line.

**The expansion.** For a field $\phi$ with action $S$, the generating functional is

$$
Z[J]=\int\mathcal D\phi\;\exp\left(\frac{2\pi i}{h}\left(S[\phi]+\int J\phi\right)\right).
$$

Expanding around the saddle $\phi_{\mathrm{cl}}$ and keeping the quadratic term gives

$$
Z[J]=e^{\frac{2\pi i}{h}S[\phi_{\mathrm{cl}}]}\;\det\left(K\right)^{-1/2}\left(1+\mathcal O(\frac{h}{2\pi})\right),
$$

where $K$ is the second variation of the action at the saddle. The determinant is the one-loop term; the
$\mathcal O(\frac{h}{2\pi})$ is the first term that a vertex could correct.

**Where the series stops.** In an interacting theory the $\mathcal O(\frac{h}{2\pi})$ bracket is a sum over diagrams with one
vertex, the next order a sum over two, and the expansion is asymptotic. In this layer every vertex is deleted, so
every bracket beyond the determinant is the empty sum:

$$
Z[J]=e^{\frac{2\pi i}{h}S[\phi_{\mathrm{cl}}]}\;\det\left(K\right)^{-1/2}\left(1+0+0+\cdots\right).
$$

The series does not fail to converge. It terminates, at the second term, for want of objects to sum.

**What the two terms are.** The first is the classical action, which carries the ten masses and nothing else. The
second is the determinant, which is the product of the eigenvalues of $K$ and whose logarithm is

$$
\frac{h}{4\pi}\mathrm{Tr}\ln K=-\int\mathrm d^4x\;\mathcal E_0,
$$

with $\mathcal E_0$ the zero-point energy density. The right-hand side is a constant times the volume: the
determinant contributes a number, not a function.

**Why the constant cannot be a correction.** A correction must have something to correct. The classical action has
rows, and a row is corrected by changing its coefficient; the determinant changes no coefficient, because its
variation with respect to any parameter is a total derivative. That is the whole content of the article's title: the
first term after the classical action is a constant, and a constant is the one kind of term that cannot shift
anything.

## The Density and the Action from the Force

The constant is visible in the action and invisible in the density, and the reason is the same reason the density
has no coupling.

**The density is blind to it.** The determinant is not a term of $\mathcal L_{\mathrm{free}}$; it is the integral
over the fluctuations of the terms that are there. Written as a density it is $\mathcal E_0$, a number independent
of $x$ for a translation-invariant measure. A constant added to the density changes no Euler–Lagrange equation,
because every derivative of a constant is zero. So the corner's remainder is the one contribution that the
variational principle cannot see.

**The action sees it, once.** The action is the integral of the density, and the constant integrates to
$\mathcal E_0 V T$. That is a shift of the action's zero, and the zero of the action is not observable by itself. It
becomes observable when two configurations with different spectra are compared at the same volume — which is exactly
the Casimir experiment, and exactly why [the Regulator
article](../articles_physics/the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html) is the only place
the corner can be measured.

**What it cannot shift.** There are three things the determinant could in principle change, and it changes none of
them.

| object | how a quantum correction would enter | here |
|---|---|---|
| a mass | a shift $\delta m^2$ from a loop with two vertices | $0$: no vertex |
| a propagator | a wave-function renormalisation $Z\neq1$ | $1$: no loop |
| a row | a counterterm proportional to the row | $0$: no divergence in the row |

The table is the reason every quantity built from the rows is exact. The masses are the bare masses and the physical
ones; the propagators are the inverses of the classical operators; the rows are the rows printed.

**The constant's size.** The zero-point sum is quartically divergent and is removed by normal ordering, so its
absolute value is not a prediction. What is finite is the difference between two boundary conditions. For two
parallel plates separated by $L$ the difference is

$$
\frac{E_{\mathrm{Casimir}}}{A}=-\frac{\pi^{2} hc}{2\pi 720L^{3}},
\qquad
P=\frac{\pi^{2} hc}{2\pi 240L^{4}}.
$$

At $L=1\ \mu$m the pressure is $1.3\times10^{-3}$ Pa. That number is the corner's only observable shadow, and it is a
difference, not a term.

## The Chain

The chain from the density to a number has one link fewer here than in any interacting category, and the missing
link is the vertex.

**The links.** The density gives the quadratic operator $K$; the operator gives its determinant; the determinant
gives the vacuum energy; the vacuum energy gives the Casimir difference. Four links, and not one of them is a
diagram.

**The comparison.** In electrodynamics the same chain runs density, operator, determinant, and then continues:
the determinant's variation with the coupling gives the vacuum polarisation, the polarisation gives the running, the
running gives a measurement. The continuation needs a vertex at each step. Here the chain ends at the determinant
because the next link would be a vertex insertion, and the number of vertex insertions available is $53-53=0$.

**Why the chain is not short by accident.** It is short by construction. The de-gauging ray sets the five couplings
to zero, and a vertex is a coupling times a structure; with the coupling zero the vertex is zero, not small. So the
chain is not truncated at one loop — it has one loop and no more, and "no more" is exact rather than approximate.

**What the chain still computes.** Every tree quantity: the four propagators, the dispersion laws, the free
thermodynamics, the Casimir difference. Those are the layer's content, and the corner leaves all of them alone. The
corner's only contribution is the last link, and that link is a constant.

## The Effective Theory

The effective action is the natural home of the loop expansion, and in this layer it is the classical action plus a
constant.

**The definition.** The effective action $\Gamma[\phi_{\mathrm{cl}}]$ is the Legendre transform of the generating
functional; its derivative gives the one-particle-irreducible vertices. In an interacting theory it is the sum of all
one-particle-irreducible diagrams. In this layer there are no such diagrams beyond the determinant, so

$$
\Gamma[\phi_{\mathrm{cl}}]=S[\phi_{\mathrm{cl}}]+\frac{h}{4\pi}\mathrm{Tr}\ln K.
$$

**The comparison with the display.** The display's effective action begins with the classical action, continues with
the one-loop Coleman–Weinberg term, and then with the two-loop and higher terms. The Coleman–Weinberg term is not a
constant: it is a function of the field, and it is a function because the loop carries a field-dependent mass. Here
the loop is the free Gaussian and its mass is the constant $m_f$ or $M_W$; the trace is field independent, so the
term is a constant.

**The truncation is the census, not the ray.** The ray removes the vertices, but it does not remove
higher-derivative operators built from the fields alone; [the Cut
article](../articles_physics/the-cut-the-couplings-were-doing-why-dimension-six-survives-the-ray-and-not-the-census.html)
is about that distinction. What the loop expansion adds is a separate question, and its answer is that the expansion
has nothing to add: the determinant is the whole of it.

**The one place the constant matters.** In a curved background or between boundaries the zero-point sum is
boundary dependent, and then the constant is a force. In flat space with no boundaries it is unobservable. That is
the exact sense in which the corner is invisible in the layer and visible in the apparatus.

## The Solutions

The corner's order-zero object is a solution, and in a Gaussian theory the solution is not an approximation to
anything.

**What the exponent exponentiates.** The exponential in the formula above carries $S[\phi_{\mathrm{cl}}]$, so the
classical solution is the argument of the phase and not the first term of a series. With a source the solution is
$K\phi=J$, and the action on it is $-\tfrac12\int J K^{-1}J$: quadratic in the source, which is the algebraic reason
the saddle is exact. A quadratic exponent is a Gaussian, and a Gaussian's saddle-point formula *is* the integral. A
theory with a vertex breaks the statement at both ends at once, because there the saddle is only the first term of
one series and the determinant only the first term of another.

**What the corner selects.** $\varepsilon_{\mathrm{cls}}\to0$ does not choose one solution. It declares the space of solutions to be the
object, and that space is a vector space: the four leaves' solution spaces add freely, and a sum of two solutions is
a solution. That is the precise sense in which the corner's one history is a choice of initial data and not a
collapse. Nothing in the limit is nonlinear, so superposition survives inside the classical theory exactly as it
survives inside the quantum one — a point the fourth article of this group states from the other side.

**The boundary conditions.** The determinant depends on the boundary conditions attached to $K$: retarded, advanced
and Feynman agree up to a solution of the homogeneous equation, and the constant they contribute differs by the same
amount. Nothing else in the layer can tell them apart, because nothing else depends on them. That is the whole
content of the phrase "observable only as a difference between two boundary conditions": the difference is a
difference of two constants, and only a quantity that is itself a difference of two such constants — the Casimir
energy of [the Regulator article](../articles_physics/the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html)
— can see it.

**What a solution does not carry.** No solution carries a width, a lifetime or a branch. Those are properties of a
transition amplitude, and the transition amplitude is the antisymmetric part of the two-point function, which is the
fourth article's subject. A solution carries an energy, a momentum and a polarisation, and in the free layer those
three exhaust it. A reader who expects the corner to hand back a particle with a lifetime has asked the corner for
something the layer never had.

| object | order in $h/2\pi$ | changes a row? | changes a solution? |
|---|---|---|---|
| the classical action $S_{\mathrm{cl}}$ | $0$ | no | yes: it is the solution |
| the determinant $\det K^{-1/2}$ | $1$ | no | no: it multiplies by a constant |
| a vertex correction | $\ge2$ | would | would |
| the layer's remainder at order $\ge2$ | — | — | —: there is none |

## Checks

1. The determinant's order. $\Gamma=S+\frac{h}{4\pi}\mathrm{Tr}\ln K+\mathcal O(\frac{h^{2}}{4\pi^{2}})$, and the
   $\mathcal O(\frac{h^{2}}{4\pi^{2}})$ term needs a vertex, so it is $0$.
2. The scan of the vertex count. $53$ printed vertices, $53$ deleted by the ray, $0$ available, so the number of
   diagrams at every loop order is $0$.
3. The mass shift. $\delta m^{2}\propto g^{2}\Lambda^{2}$ with $g=0$, so $\delta m^{2}=0$ and
   $\delta m^{2}/m^{2}=0$.
4. The wave function. $Z=1+0$, so $\gamma=\tfrac12\mu\,\mathrm d\ln Z/\mathrm d\mu=0$.
5. The Casimir pressure. $P=\pi^{2}\frac{hc}{2\pi}/(240L^{4})$; at $L=10^{-6}$ m,
   $P=\pi^{2}(3.16\times10^{-26})/(240\times10^{-24})=1.3\times10^{-3}$ Pa.
6. The energy per area. $|E|/A=\pi^{2}\frac{hc}{2\pi}/(720L^{3})=3.12\times10^{-25}/(7.2\times10^{-16})=4.3\times10^{-10}$
   J m$^{-2}$ at the same $L$, and the product $P\cdot L=1.3\times10^{-9}$ J m$^{-2}$ equals $3|E|/A$, as it must
   for a Casimir energy.

## Summary

The loop expansion of a free theory has two terms and no more. The first is the classical action; the second is the
Gaussian determinant, whose logarithm is the vacuum energy density. The third term would need a vertex and is
identically zero, not small.

The determinant shifts no row, no mass and no propagator, so every quantity built from the rows is exact. The
corner's remainder is a constant, and a constant is observable only as a difference between two boundary
conditions. The Casimir pressure at one micrometre, $1.3\times10^{-3}$ Pa, is the whole of what the corner leaves
behind.

The corner is therefore both the weakest and the cleanest in the layer: it changes no formula, prints one number,
and the number is a zero.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Gamma$ | the effective action |
| $Z[J]$ | the generating functional |
| $K$ | the second variation of the action at the saddle |
| $\mathcal E_0$ | the zero-point energy density |
| $L$ | the plate separation in the Casimir comparison |
| $\frac{h}{2\pi}$ | the quantum of action, the corner's coordinate |
| $K$ | the fluctuation operator, field-independent here |
| $S_{\mathrm{cl}}[J]$ | the classical action on the solution of $K\phi=J$ |
| $Z[J]$ | the generating functional, a Gaussian in $J$ |

## Further Reading

- [The Zero Coefficient: Why the Free Layer Has No Beta Function](../articles_physics/the-zero-coefficient-why-the-free-layer-has-no-beta-function.html). The same exactness stated for the coupling.
- [The Free Regulator: The Vacuum Energy and the Casimir Difference](../articles_physics/the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html). Where the constant becomes a force.
- [The Empty Diagram: The Free S-Matrix and Why There Is No Cross Section](../articles_physics/the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section.html). The other side of the same emptiness.
- [The Chain of the Free Layer: The Gaussian Functional and the Four Propagators](../articles_physics/the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators.html). The determinant computed for the four leaves.
- [The Density and the Action of the Free Layer: The Four Lines and the Quadratic Action](../articles_physics/the-density-and-the-action-of-the-free-layer.html). The rows the constant cannot shift.
- [The Chain of the Free Layer: The Gaussian Functional and the Four Propagators](../articles_physics/the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators.html). The generating functional whose Gaussian form makes the saddle exact.
- [No Running: What the Free Layer Cannot Measure](../articles_physics/no-running-what-the-free-layer-cannot-measure.html). The counterterm side of the same silence.
