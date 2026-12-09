# __The Chain of the Degenerate-Scalar Case: A Gaussian Without Zero Modes and a Determinant That Splits at One Loop__

----> <a
href="../articles_physics_simplified/the-chain-of-the-degenerate-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What are the correlators of the case, collected into functionals, and what does the free
Gaussian look like when the sixteen scalar masses are equal?

**The answer.** The parent's generating functional with the scalar quadratic operator $-\Box+\mu_{\Xi}$ on all
sixteen components. The free Gaussian is the sixteenth power of one scalar Gaussian, and because there is no
zero mode the functional is defined without an infrared regulator. The one-loop effective potential is the
first non-trivial term and is organised by the quartics; it is the object *The Effective Theory* differentiates
twice.

**Why the chain is a chain.** A generating functional is built in steps: the free Gaussian, the perturbative
expansion about it, the connected functional, the effective action. Each step inherits the previous one's
properties. Here the first step is unusually clean — one determinant, one mass — and the later steps inherit the
cleanliness until the quartic vertices enter. The article marks exactly where they enter.

**The scope and the position.** Above $M_{\mathrm{VR}}$, with the scalar at $\Xi=0$. Ninth article of
*Biquaternion Universe Primordial Model Degenerate-Scalar*. It cites the parent's functionals, states the
equal-mass determinant, and hands the one-loop potential to *The Effective Theory*.

## The Generating Functional

**The sources.** One source per field: an adjoint source for the fifteen connections, a pair of Grassmann
sources for the eight Weyl fields, and a Hermitian source $J$ for the sixteen scalar components. The functional
is

$$
Z[J,\bar\eta,\eta]=\int\mathcal D A\,\mathcal D\xi\,\mathcal D\bar\xi\,\mathcal D\Xi\;
e^{\,iS_{\mu_{s}=0}+i\int(J\Xi+\bar\eta\xi+\bar\xi\eta+A\cdot J_{A})},
$$

with the gauge fixing and the ghosts included in the measure as in the parent.

**What is the parent's.** The sources, the measure, the ghost sector, the gauge-fixing term and the fermion
part are the parent's. The case changes one quadratic operator, and the change is a coefficient.

**What is the case's.** The scalar's free operator is $-\Box+\mu_{\Xi}$ on the full sixteen-dimensional space,
with no second eigenvalue. In the parent the same operator is $-\Box+\mu_{\Xi}$ on the fifteen and
$-\Box+\mu_{\Xi}+4\mu_{s}$ on the trace, and a functional that wanted to treat them separately needed two
scalar determinants.

## The Free Gaussian

**The determinant.** Integrating over the sixteen scalar components at $J=0$, with the connection and fermion
integrals set aside,

$$
Z_{0,\mathrm{scalar}}=\bigl[\det\bigl(-\Box+\mu_{\Xi}\bigr)\bigr]^{-1/2\,\times\,16}
=\bigl[\det\bigl(-\Box+\mu_{\Xi}\bigr)\bigr]^{-8},
$$

the sixteenth power of one scalar Gaussian, or the eighth power of one determinant. The two ways of saying it
are the same number and name different facts: the sixteenth power counts the components, the eighth power is
what a real scalar's Gaussian contributes.

**What the equality buys.** In the parent the scalar Gaussian is
$[\det(-\Box+\mu_{\Xi})]^{-15/2}[\det(-\Box+\mu_{\Xi}+4\mu_{s})]^{-1/2}$, two determinants and a ratio of
masses. Here there is one determinant, no ratio, and no need to expand in $4\mu_{s}/\mu_{\Xi}$. Every statement
about the free Gaussian is a statement about one operator.

**No zero mode.** $-\Box+\mu_{\Xi}$ has no kernel on the space of fields that vanish at infinity, because
$\mu_{\Xi}>0$. So the determinant is defined without a zero-mode subtraction, and the functional needs no
infrared regulator. This is the chain-level consequence of *The Promotion*'s spectrum.

**The connection and fermion determinants.** The parent's: fifteen connection modes, fifteen ghosts, eight Weyl
fields. At $\Xi=0$ the fermions are massless, so their determinant is the massless one, and it contributes no
scalar mass at this order.

## The Perturbative Expansion

**The vertices.** The seven types of the parent: $AAA$, $AAAA$, $\bar\xi A\xi$, $A\Xi\Xi$, $AA\Xi\Xi$,
$\Xi\Xi\Xi\Xi$ and $\bar\xi\xi\Xi$. The case adds none and removes none; the expansion is the parent's with one
propagator.

**The order counting.** The expansion is in $g_{4}$, $y$, $y'$ and the four quartics. The scalar mass
$\mu_{\Xi}$ is not a coupling: it sits in the propagator. So a one-loop scalar diagram is order
$\lambda^{2}\mu_{\Xi}^{4}$-like in the potential's terms and order $\lambda$ in the coupling, which is the
standard counting.

**Where the equality simplifies the sum.** A diagram with a scalar loop and two external scalars sums over the
sixteen internal components. Because the mass is the same for all of them, the sum factorises into a
representation factor times one integral, and the representation factor is a trace over the sixteen. This is
the same factorisation as *The Applications*' channel sum, now at the level of the functional.

**Where the equality stops helping.** A diagram with four external scalars and a scalar loop carries the quartic
vertex, which is not $\mathrm{O}(16)$-invariant. The factorisation of the internal sum still holds, but the
vertex's group factor is not proportional to a single trace, and that is where the split enters. The
one-loop potential is therefore not a function of $\operatorname{tr}\Xi^{2}$ alone.

## The Connected Functional and the Effective Action

**The connected functional.** $W=-i\ln Z$ is the parent's construction, and the case's $W$ has the same
diagrammatic content with the equal-mass propagator. The classical limit is the tree action; the first
correction is the one-loop determinant.

**The effective action.** $\Gamma$ is the Legendre transform, and its second functional derivative at
$\Xi=0$ is the inverse propagator including the one-loop correction. The case's central object is that second
derivative, because the potential has no cubic term and no flat direction: there is no Coleman–Weinberg
comparison of two vacua to make, only a mass matrix to compute.

**The one-loop potential.** The standard form is

$$
V_{1}=\frac{1}{64\pi^{2}}\sum_{a}\bigl(M^{2}_{a}\bigr)^{2}
\Bigl(\ln\frac{M^{2}_{a}}{\mu^{2}}-\frac32\Bigr),
$$

with $M^{2}_{a}$ the sixteen eigenvalues of the scalar Hessian at the background. At a nonzero background this
is the object the existing one-loop article evaluates, and its coefficient $0.0570\lambda_{1}^{2}$ is a
$\rho^{4}\ln\rho^{2}$ number at that background. At $\Xi=0$ the eigenvalues are all $\mu_{\Xi}$, and the
interesting quantity is not $V_{1}$ itself but its second derivative, which is the mass matrix.

**Why the two are different computations.** $V_{1}$ at a background measures the curvature of the potential
along a direction; $\partial^{2}V_{1}$ at the origin measures the curvature of the mass matrix in field space.
The first is the Coleman–Weinberg question "is there a better vacuum"; the second is the case's question "does
the degeneracy survive". The article cites the first and performs the second in *The Effective Theory*.

## The Fluctuation Operator at a Background

**The operator.** Expanding $V$ about a background $\Xi_{b}$ gives the fluctuation operator
$M^{2}_{ab}=\partial_{a}\partial_{b}V(\Xi_{b})$, a $16\times16$ symmetric matrix that depends on the
background and on the four quartics. The one-loop effective potential is the trace of its logarithm,

$$
V_{1}=\frac{1}{64\pi^{2}}\sum_{\imath=1}^{16}m_{i}^{4}\Bigl(\ln\frac{m_{i}^{2}}{\mu^{2}}-\frac32\Bigr),
$$

with $m_{i}^{2}$ the eigenvalues of $M^{2}$, so everything the chain computes at one loop is a statement about
that matrix's spectrum.

**At the origin.** $M^{2}=\mu_{\Xi}\mathbb 1$, so the sixteen eigenvalues coincide and the sum is sixteen
times one term. That is the chain's version of the degeneracy, and it is why the free Gaussian is a sixteenth
power and the one-loop vacuum energy is sixteen times a single scalar's.

**At the identity background.** For $\Xi_{b}=\rho\,\mathbb 1/2$ the parent's Hessian has fifteen eigenvalues
$\tfrac32\lambda_{1}\rho^{2}+2\lambda_{2}\rho^{2}$ and one $\tfrac32\lambda_{1}\rho^{2}+6\lambda_{2}\rho^{2}$,
plus $\mu_{\Xi}$. The two values are the $\mathrm{U}(4)$ blocks, and their difference is the background's
version of the split: a classical, amplitude-dependent splitting that exists at $\mu_{s}=0$ and is not the
loop's.

**What the background teaches.** A reader who identifies "the split" with the one-loop split will be surprised
by the identity background, where the fifteen and the one have different masses before any loop. The two
splittings have different origins — one is the quartic's index structure at a nonzero background, the other is
the loop's at the origin — and the effective-theory article's tuning surface is about the second.

## The Determinant, and Where the Sixteenth Power Stops

**The free determinant.** $\det(-\Box+\mu_{\Xi})^{16}$, so the one-loop factor is the eighth power of a single
determinant. The exponent is the number of components and not a parameter, which is why the free chain's
result is exact and simple.

**The interacting determinant.** At a background the determinant is $\det(-\Box\mathbb 1+M^{2})$, whose
logarithm is the sum over the sixteen eigenvalues and not sixteen times one logarithm. The sixteenth power
survives only where the sixteen eigenvalues coincide, and they coincide only at the origin.

**The consistency check.** At the origin the two expressions must agree, and they do: $M^{2}=\mu_{\Xi}\mathbb 1$,
sixteen equal eigenvalues, sixteen equal logarithms. That the agreement is exact is the statement that the
deletion's tree-level spectrum is degenerate; that it fails away from the origin is the statement that the
degeneracy is a point.

**Why this matters for the chain's counting.** The chain's perturbative expansion is organised by the number
of loops, and at each order the internal index sums are traces over the sixteen. The free propagator makes
those traces trivial; the background makes them nontrivial; the one-loop coefficient article's $b_{0}$ is the
case in which they are trivial again, which is why it equals the parent's.

## What the Article Does Not Do

It does not compute a correlation function beyond the free one. The Gaussian is exact and the interactions are
organised perturbatively; no loop integral is evaluated here. It does not discuss the renormalisation of the
composite operators that appear in the expansion, which the regulator article does. It does not treat the
background-dependent effective action beyond the identity background, which is the effective-theory article's.
And it does not claim that the chain's structure is special to the case: the chain is the parent's, and the
case's only change is the value of one eigenvalue.

## Checks

1. The generating functional is the parent's with $-\Box+\mu_{\Xi}$ on sixteen components.
2. The free scalar Gaussian is $[\det(-\Box+\mu_{\Xi})]^{-8}$, the sixteenth power of one scalar Gaussian.
3. No zero mode, so no infrared regulator and no zero-mode subtraction.
4. The seven vertex types are the parent's.
5. Scalar loops factorise into a representation trace times one integral.
6. The one-loop potential is organised by the quartics and is not a function of $\operatorname{tr}\Xi^{2}$
   alone.

## Summary

The chain is the parent's with a one-determinant Gaussian. The generating functional carries the same sources
and the same measure; the scalar operator is $-\Box+\mu_{\Xi}$ on sixteen components, so the free Gaussian is
the sixteenth power of one scalar Gaussian and no infrared regulator is needed. The vertices are the parent's
seven types, and a scalar loop factorises into a representation trace times one integral — until a quartic
vertex enters, at which point the group factor stops being a single trace and the split appears. The one-loop
potential at a background is cited from the existing article; the case's own object is its second derivative at
the origin, which is the mass matrix of *The Effective Theory*.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Z[J,\bar\eta,\eta]$ | the generating functional with sources for all fields |
| $\det(-\Box+\mu_{\Xi})^{-8}$ | the free scalar Gaussian, sixteen components |
| $W=-i\ln Z$ | the connected functional |
| $V_{1}$ | the one-loop potential, $\sum M^{4}(\ln-\tfrac32)/64\pi^{2}$ |
| $0.0570\lambda_{1}^{2}$ | the identity-background coefficient of the existing article, cited not reused |

## Further Reading

- [The Generating Functional of the Primordial Model](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html). Sources for the quartet, the eight and the fifteen.
- [The Connected Functional of the Primordial Model](the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit.html). The free Gaussian and the classical limit.
- [The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html). The background computation.
- [The Effective Theory of the Degenerate-Scalar Case](the-effective-theory-of-the-degenerate-scalar-case.html). The second derivative at the origin.
