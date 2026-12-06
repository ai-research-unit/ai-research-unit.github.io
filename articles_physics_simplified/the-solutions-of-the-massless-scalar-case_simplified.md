# __The Solutions of the Massless-Scalar Case: Sixteen Zero Modes and the Flat Directions (simplified)__

----> <a href="../articles_physics/the-solutions-of-the-massless-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The tree spectrum is sixteen massless scalars with $\omega=\lvert\mathbf k\rvert$, beside fifteen
massless connections and eight massless Weyl fields. The classical vacuum is the point $\Xi=0$ with a zero
Hessian — degenerate curvature at one point, not a manifold of vacua. The sixteen are flat directions of a
symmetric phase, not Goldstones, and nothing is eaten.

## The Load-Bearing Ideas

### 1. The spectrum

| species | count | dispersion |
|---|---|---|
| scalar | $16$ | $\omega=\lvert\mathbf k\rvert$ |
| connection | $15$ | $\omega=\lvert\mathbf k\rvert$ |
| Weyl field | $8$ | $\omega=\lvert\mathbf k\rvert$ |

Every entry is massless. The one-line contrast with the sibling: its last scalar entry reads
$\omega=\sqrt{\mathbf k^{2}+4\mu_{s}}$; this one reads $\omega=\lvert\mathbf k\rvert$. The category has no scale
in its spectrum at all.

### 2. The vacuum is a point

Inside the cone $f>0$ on the sphere, so $V=\phi^{4}f(\mathsf U_{\mathrm{dir}})$ vanishes only at $\phi=0$. The Hessian there is the
zero matrix: sixteen zero eigenvalues. That is degenerate curvature at one point, not a family of minima — the
potential grows quartically along each of the sixteen. The distinction is load-bearing: because the sixteen are
not a manifold of minima, their masslessness is not symmetry-protected and the loop may gap them.

### 3. No Goldstones, nothing eaten

$\Xi=0$ is invariant under all of $\mathrm{SU}(4)$, so the broken coset is empty and its dimension is zero. The
sixteen are not counted by $\dim(G/H)$; they are the sixteen components of a field whose potential happens to
have zero curvature there. No connection gets a mass, so no scalar is eaten and the massless bosonic count is
$16+2\times15=46$. The corpus refuses the word "Goldstone" for exactly this reason.

### 4. Directions at fixed amplitude

On $\operatorname{tr}\Xi^{2}=\phi^{2}$ the stationary directions satisfy a cubic matrix relation and have at
most three distinct eigenvalues:

| direction | pattern | $\operatorname{tr}\mathsf U_{\mathrm{dir}}$ | $f$ |
|---|---|---|---|
| $D$ | $(-3,1,1,1)/\sqrt{12}$ | $0$ | $7\lambda_{1}/12+\lambda_{2}$ |
| $E$ | $(1,1,-1,-1)/2$ | $0$ | $\lambda_{1}/4+\lambda_{2}$ |
| $I$ | $\tfrac12\mathbb 1$ | $2$ | $\lambda_{1}/4+\lambda_{2}+4\lambda_{3}+16\lambda_{4}$ |
| $P$ | $\operatorname{diag}(1,0,0,0)$ | $1$ | $\lambda_{1}+\lambda_{2}+\lambda_{3}+\lambda_{4}$ |

At $\lambda_{3}=\lambda_{4}=0$, $f(I)=f(E)$: the identity is separated from the even split only by the loop.
Rotating a candidate along its orbit is free at any amplitude, so the rule decides shape only.

### 5. The edges of the cone

If $f$ vanishes at some $\mathsf U_{\mathrm{dir},0}$, the minimum set becomes the orbit $\{c\,U\mathsf U_{\mathrm{dir},0}U^{\dagger}\}$ and the
would-be Goldstones become real: dimension $6$ at $D$, $8$ at $E$, $0$ at the identity. That is flat by
*tuning* the quartics to the cone's edge, not flat by symmetry, and it is the only way this case produces
Goldstones. The generic vacuum is the point.

### 6. The zero-mode problem

Sixteen modes, no gap, no scale: every scalar propagator is $1/k^{2}$ and every loop integral with a scalar leg
is infrared sensitive. The resolution is not a mass inserted by hand but the observation that the one-loop
potential is not expanded about $\Xi=0$ when there is a condensate: the background $\phi$ supplies the scale
the logarithms need and gives the modes mass $\sqrt{c_{i}}\,\phi$. That computation is the effective-theory
article's; this article states the problem.

## What This Simplification Omits

- The checks list, the notation table, the orbit-dimension derivation, and further reading.

Kept: the spectrum table and the sibling contrast; the point vacuum and the warning that zero curvature is not a
valley; the empty coset and the $46$ count; the four reference directions with the identity/even-split
degeneracy; the tuned edge vacuum with its orbit dimensions; and the zero-mode problem with its resolution.
