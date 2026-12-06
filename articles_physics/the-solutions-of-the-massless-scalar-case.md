# __The Solutions of the Massless-Scalar Case: Sixteen Zero Modes and the Flat Directions__

----> <a href="../articles_physics_simplified/the-solutions-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The equation is known and its linearisation at the symmetric point is free. What are the
solutions, and what do they look like as a spectrum?

**The answer.**

$$
\boxed{\;m^{2}=0\ \text{on all sixteen};\quad \text{the classical minimum is the single point }\Xi=0;\quad
\text{no Goldstones, no eaten directions, no gap.}\;}
$$

**The three statements.** The tree spectrum is sixteen massless scalars — the fifteen traceless directions and
the trace alike — beside the parent's fifteen massless connections and eight massless Weyl fields. The classical
vacuum is the *point* $\Xi=0$, with a Hessian that is degenerate along all sixteen but no manifold of minima:
degenerate curvature at one point is not a valley. And because the vacuum is symmetric, the sixteen flat
directions are flat directions of a symmetric phase and not Goldstones of a broken one.

**A solution is not a case.** A case is a deletion or a value and stands in the origin article; a solution is
what the case's equation does on a stated background. This article states the tree solutions and the zero-mode
problem. The one-loop solutions belong to the effective-theory article.

**The scope.** Above $M_{\mathrm{VR}}$, with the group unbroken, and — wherever a finite-amplitude statement is
made — inside the boundedness cone. Outside it the quartic is unbounded along some direction and the "massless
directions" are not the whole of the potential's behaviour.

**Position.** The solution article of *Biquaternion Universe Primordial Model Massless-Scalar*. It states the
tree spectrum and the flat directions; it does not re-derive the parent's dispersions and it does not compute
the loop.

## The Free Solutions

**Plane waves.** Write $\Xi=\varepsilon\,e^{ikx}$ with $\varepsilon$ a fixed Hermitian polarisation and
$k^{2}=\omega^{2}-\mathbf k^{2}$. The linearised equation $D^{2}\delta\Xi=0$ becomes $k^{2}\varepsilon=0$, and a
non-zero polarisation requires

$$
k^{2}=0,\qquad \omega=\lvert\mathbf k\rvert ,
$$

for **every** one of the sixteen polarisations. The solution space at fixed momentum is sixteen-dimensional and
the dispersion is the same on all of it.

| species | count | dispersion |
| --- | --- | --- |
| scalar | $16$ | $\omega=\lvert\mathbf k\rvert$ |
| connection | $15$ | $\omega=\lvert\mathbf k\rvert$ |
| Weyl field | $8$ | $\omega=\lvert\mathbf k\rvert$ |

**The table is the whole tree spectrum.** Every entry is massless, and the three rows are the parent's three
rows: the deletion of two scalar coefficients did not touch a connection or a fermion row, and it removed the
only gap the scalar sector had.

**The contrast with the sibling, in one line.** In the massless-traceless case the last scalar entry reads
$\omega=\sqrt{\mathbf k^{2}+4\mu_{s}}$; here it reads $\omega=\lvert\mathbf k\rvert$. That single change is what
the category's central computation has to work with: there is no scale in the spectrum at all.

## The Classical Vacuum Is a Point

**The minimum.** Inside the boundedness cone the quartic is strictly positive on the unit sphere, so
$V=\phi^{4}f(\mathsf U_{\mathrm{dir}})$ is non-negative and vanishes only at $\phi=0$. The minimum is therefore the single point
$\Xi=0$, and its value is $V=0$.

**Degenerate curvature is not a valley.** At $\Xi=0$ the Hessian is the zero matrix — sixteen zero eigenvalues —
because every term of $V$ is quartic. A reader may be tempted to call the sixteen directions a manifold of
minima. They are not: a manifold of minima is a set of *points* at which the potential attains its minimum, and
here the only such point is the origin. The sixteen directions are directions in which the potential is flat to
second order at that one point; the potential grows quartically along each of them. The distinction is the one
the corpus insists on everywhere, and the sentence that states it is short: zero curvature at a point is not a
family of vacua.

**Why the distinction is load-bearing.** If the sixteen were a manifold of minima, the theory would have
sixteen massless scalars by a symmetry argument, and the count would be protected. They are not, so the count is
not protected: it is an accident of the quartic, and the loop may gap any of them. That is exactly what the
effective-theory article finds when it pushes the background off the origin.

## No Goldstones and No Eaten Directions

**The count is not a coset.** A Goldstone boson is counted by the dimension of a broken coset,
$\dim(G/H)$, and it exists because a nonzero vacuum is invariant under $H$ and not under $G$. Here there is no
nonzero vacuum: $\Xi=0$ is invariant under all of $\mathrm{SU}(4)$, so $H=G$, the coset is empty, and its
dimension is zero. The sixteen massless scalars are therefore not Goldstones; they are the sixteen components
of a field whose potential happens to have zero curvature where it sits.

**Nothing is eaten.** A would-be Goldstone is eaten when a connection acquires a mass through the
Higgs mechanism. A connection mass needs $\operatorname{tr}\Xi^{2}\neq0$ in the background, and the background
is zero. So the fifteen connections stay massless, no longitudinal mode is absorbed, and the sixteen scalars
remain in the spectrum. The counting is $16$ scalars $+2\times15$ transverse connections $=46$ massless bosonic
degrees of freedom, with no longitudinal additions and no subtractions.

**The word refused.** The corpus refuses "Goldstone" for the sixteen for the reason above, and the refusal is
not pedantry: a reader who believes the sixteen are Goldstones will expect them to be stable under perturbations
that preserve the symmetry, and they are not. The loop's corrections act on all sixteen alike.

## The Directions at Fixed Amplitude

The vacuum is a point, but the *shape* of the potential still has an opinion about directions, and the category
uses it. On the sphere $\operatorname{tr}\Xi^{2}=\phi^{2}$ the stationarity condition is

$$
4\lambda_{1}\Xi^{3}+\Bigl(4\lambda_{2}\operatorname{tr}\Xi^{2}+2\lambda_{3}(\operatorname{tr}\Xi)^{2}-\nu\Bigr)\Xi
+\Bigl(2\lambda_{3}\operatorname{tr}\Xi\,\operatorname{tr}\Xi^{2}+4\lambda_{4}(\operatorname{tr}\Xi)^{3}\Bigr)\mathbb 1=0 ,
$$

a single cubic matrix relation, so every stationary direction has at most three distinct eigenvalues. The four
reference directions are the ones the category prints, and their values are the direction rule's input:

| direction | pattern | $\operatorname{tr}\mathsf U_{\mathrm{dir}}$ | $f(\mathsf U_{\mathrm{dir}})$ |
| --- | --- | --- | --- |
| $D$ | $(-3,1,1,1)/\sqrt{12}$ | $0$ | $7\lambda_{1}/12+\lambda_{2}$ |
| $E$ | $(1,1,-1,-1)/2$ | $0$ | $\lambda_{1}/4+\lambda_{2}$ |
| $I$ | $(\tfrac12,\tfrac12,\tfrac12,\tfrac12)$ | $2$ | $\lambda_{1}/4+\lambda_{2}+4\lambda_{3}+16\lambda_{4}$ |
| $P$ | $(1,0,0,0)$ | $1$ | $\lambda_{1}+\lambda_{2}+\lambda_{3}+\lambda_{4}$ |

With the trace quartics switched off, $f(I)=f(E)$: the identity is then indistinguishable from the even split in
the potential, and only the gauge and fermion determinants can separate them. That is the sharpest statement of
what the trace channel is for.

**The orbit is free.** Because $V$ is $\mathrm{SU}(4)$-invariant, every direction on the orbit
$\{U\mathsf U_{\mathrm{dir}}U^{\dagger}\}$ has the same $f$. Rotating a candidate costs nothing, at any amplitude, so the
direction rule decides only the *shape* and the rotation is a gauge choice. The number of independent shapes is
therefore the number of eigenvalue patterns, which the cubic relation caps at three.

## The Edges of the Cone

**When $f$ has a zero.** If the couplings sit on the boundary of the boundedness cone, $f$ vanishes at some
direction $\mathsf U_{\mathrm{dir},0}$. Then the potential vanishes along the whole ray $\phi\mathsf U_{\mathrm{dir},0}$ and along its orbit,
and the minimum set is no longer a point: it is the manifold $\{c\,U\mathsf U_{\mathrm{dir},0}U^{\dagger}\}$.

**What that would mean.** A manifold of minima is a genuine degenerate vacuum, and then the would-be Goldstones
are real: at $D$ the stabiliser is $S(U(3)\times U(1))$ of dimension nine, so the orbit has dimension
$15-9=6$ and six directions are flat; at $E$ the stabiliser is $S(U(2)\times U(2))$ of dimension seven, so eight
are flat; at the identity the stabiliser is all of $\mathrm{SU}(4)$ and the orbit is a point. A vacuum at $D$
would therefore give six Goldstones and six massive connections, which is the restructuring's spectrum — reached
here by *tuning* the quartics to the cone's edge, not by any mechanism.

**Why this is stated and not used.** The corpus's rule is that flat by tuning and flat by symmetry are different
objects: only the first is lifted by the loop. This case is flat by tuning, and the tuning is on the cone's
boundary, which is a set of measure zero in coupling space. The generic case has the point vacuum of the
previous section. The article states both and does not let the tuned one stand for the generic one.

## The Zero-Mode Problem

**Sixteen modes and no gap.** The linearised operator at $\Xi=0$ has a sixteen-dimensional kernel — the whole
field, not a subspace — and no mass term anywhere. Every scalar propagator is $1/k^{2}$, and every loop
integral with a scalar leg is infrared sensitive at $k\to0$.

**Why that is a problem and not a disease.** The tree approximation is an expansion about $\Xi=0$, and the
expansion parameter is the coupling times a logarithm of the ratio of two scales. With no scale in the
spectrum, there is no ratio, and the loop integrals have nothing to cut them off at small momentum. The
resolution is not a mass inserted by hand; it is that the one-loop potential is not expanded about $\Xi=0$ at
all when there is a condensate. The background $\phi$ does two things at once: it provides the scale that the
logarithms need, and it gives the modes a mass $\sqrt{k_{i}}\,\phi$.

**Where the resolution lives.** In the effective-theory article, which computes
$V_{\mathrm{eff}}=\phi^{4}[f+A\ln(\phi^{2}/\mu^{2})+B]$ on the full sixteen and shows that the competition
between $f$ and $A\ln\phi^{2}$ fixes $\phi=v$. The present article's contribution is the statement of the
problem: sixteen zero modes, no gap, and no scale to organise the expansion. A category that had a tree mass
somewhere would not have this problem; this one has nothing else.

## Checks

1. The dispersion is $\omega=\lvert\mathbf k\rvert$ on all sixteen scalar polarisations, and on all fifteen
   connections and eight Weyl fields.
2. The classical minimum is the single point $\Xi=0$, and the Hessian there is the zero matrix.
3. There are no would-be Goldstones: the coset $\mathrm{SU}(4)/\mathrm{SU}(4)$ is empty.
4. There are no eaten directions: no connection acquires a mass at $\Xi=0$.
5. The massless bosonic count is $16+2\times15=46$, with no longitudinal modes.
6. The stationarity condition at fixed amplitude is cubic in $\Xi$, so at most three distinct eigenvalues per
   direction.
7. On the cone's edge the minimum set is the orbit of the zero direction, with dimension $6$ at $D$, $8$ at $E$
   and $0$ at the identity.
8. At $\lambda_{3}=\lambda_{4}=0$, $f(I)=f(E)$ and the identity is separated only by the loop.

## Five-Sentence Summary

1. The tree spectrum is sixteen massless scalars with $\omega=\lvert\mathbf k\rvert$, beside fifteen massless
   connections and eight massless Weyl fields.
2. The classical minimum is the single point $\Xi=0$ with a zero Hessian: degenerate curvature at one point, not
   a manifold of vacua.
3. The sixteen are flat directions of a symmetric phase, not Goldstones — the coset is empty — and nothing is
   eaten, so the massless bosonic count is $16+2\times15=46$.
4. At fixed amplitude the stationary directions satisfy a cubic matrix equation and have at most three distinct
   eigenvalues; the four reference directions are its natural members.
5. On the cone's edge the minimum set becomes an orbit — six-dimensional at $D$ — but that is flat by tuning,
   not by mechanism, and the generic vacuum is the point.

## One-Sentence Version

Sixteen massless scalars about a point vacuum of zero curvature: no gap, no Goldstones, no eaten directions, and
a scale-free spectrum that only the loop can organise.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathsf U_{\mathrm{dir}}$ | a direction on the sphere $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{2}=1$ |
| $f(\mathsf U_{\mathrm{dir}})$ | $\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\lambda_{2}+\lambda_{3}(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2}+\lambda_{4}(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{4}$ |
| $D$, $E$, $I$, $P$ | the four reference directions of the table |
| $\phi$ | the radial coordinate, $\Xi=\phi\mathsf U_{\mathrm{dir}}$ |
| $c_{i}$ | the coefficients $h_{i}$ of the Hessian's eigenvalues at a background, $H=\phi^{2}\operatorname{diag}(c_{i})$ |

## What This Article Does Not Do

It does not re-derive the parent's dispersions. It does not compute the one-loop potential or the generated
spectrum; the effective-theory article does. It does not claim a dilaton mass. It does not present the tuned
edge vacuum as the generic one.

## Further Reading

- [The Field Equation of the Massless-Scalar Case](the-field-equation-of-the-massless-scalar-case.html). The equation these solutions solve.
- [The Effective Theory of the Massless-Scalar Case](the-effective-theory-of-the-massless-scalar-case.html). The loop, the direction and the sole scale — to follow.
- [The Density and the Action of the Massless-Scalar Case](the-density-and-the-action-of-the-massless-scalar-case.html). The potential and the four reference values.
- [The Primordial Potential: One Symmetric Minimum Above $M_{\mathrm{VR}}$](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The symmetric minimum the parent already has.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
