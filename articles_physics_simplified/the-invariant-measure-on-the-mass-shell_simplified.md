# __The Invariant Measure on the Mass Shell (simplified)__

----> <a href="../articles_physics/the-invariant-measure-on-the-mass-shell.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A mass shell is a homogeneous space $G/G_{\tilde P}$ (the group $G$ modulo the stabiliser of the momentum $\tilde P$), and because the group and its little groups are unimodular it carries an invariant measure — the density $d^{3}p/(2E)$ on the hyperboloid, or equivalently the four-dimensional integral $d^{4}p\,\delta(N+m^{2})\,\mathrm{H}_{\mathrm{hvs}}(p_0)$, with every Lorentz-invariant momentum integral written with it.

## The Load-Bearing Ideas

### 1. The orbit is a quotient, and that is why the measure exists

For a momentum $\tilde P$ on the orbit $\mathcal O$ the stabiliser is $G_{\tilde P}$ (the little group — the transformations leaving $\tilde P$ fixed), and the map $G\to\mathcal O$, $\tilde U\mapsto\mathrm{Cg}_{\tilde U}(\tilde P)$ is surjective with fibre $G_{\tilde P}$, so $\mathcal O\cong G/G_{\tilde P}$. The three orbits give three quotients — timelike $SU(2)$ with $\mathbb{H}^{3}$ (hyperbolic three-space), null $E(2)$ with $\mathbb{R}_{>0}\times S^{2}$, spacelike $SU(1,1)$ with $S^{2}\times\mathbb{R}$ — each of dimension $6-3=3$. The three are different manifolds with different geometry, but the construction is the same in all three: the invariant measure on $G$ descends to the quotient when the stabiliser is unimodular, one takes a measure on $G$, integrates out the fibre, and the result is invariant. Both the Lorentz group and each little group are unimodular, so the construction goes through: the existence of the measure is a unimodularity theorem, not a guess.

### 2. Invariance is one Jacobian identity

A measure $\mu$ is invariant when $\mu(\Lambda A)=\mu(A)$ for every Borel set $A$ and every group element $\Lambda$, equivalently when $\int f(\Lambda p)\,d\mu(p)=\int f(p)\,d\mu(p)$ for every integrable $f$. In coordinates the invariance is a Jacobian identity: for a boost along $z$ with velocity $\beta=\tanh\theta_{\mathrm{rap}}$,

$$
p_z'=\gamma\bigl(p_z+\beta E\bigr),\qquad E'=\gamma\bigl(E+\beta p_z\bigr),\qquad \det\frac{\partial\vec p'}{\partial\vec p}=\frac{E'}{E},
$$

verified numerically to twelve digits at three momenta — the determinant and the ratio both coming out $1.556186218$ at $E=1.224745$ — so

$$
\frac{d^{3}p}{2E}
$$

is invariant, and everything else in the article is a consequence of this one identity. Here $E$ denotes $p_t$, the temporal coefficient of the momentum, so the four-momentum element is $\tilde P_\Phi=iE e_t+\vec p_\Phi$ and the interval is $N=-E^{2}+\lvert\vec p_\Phi\rvert^{2}=-m^{2}$; the energy is $E$, the boost law then needs no conversion factor, the velocity $\vec v=\vec p/E$ is in units of the unit speed, and the factor $\tfrac{1}{2E}$ is the delta function's Jacobian.

### 3. Three coordinate forms of the same density

| coordinates | density | invariant? |
|---|---|---|
| $\vec p$ | $d^{3}p/(2E)$ | yes |
| $\vec v$ | $m^{2}d^{3}v/2(1-v^{2})^{2}$ | yes |
| $E,\Omega$ | $\tfrac12\,p\,dE\,d\Omega$ | yes in the angular part only |

The invariant volume on the hyperboloid is $d\mu=d^{3}p/(2p_0)$ at $p_0=E_{\vec p}=\sqrt{m^{2}+\lvert\vec p\rvert^{2}}$: positive, smooth on the interior of the orbit, of infinite total volume, as it must be for a non-compact space of finite dimension. In the velocity form the check at $\vec v=(0.3,0.4,0.5)$, with velocity in units of the unit speed and momentum in units of $m$, gives both the Jacobian over $E$ and $m^{2}/(1-\lvert\vec v\rvert^{2})^{2}$ as $4.000000000$; the denominator is the square of the reciprocal Lorentz factor, i.e. the hyperbolic volume form of the velocity ball — the ball with the metric of constant negative curvature. In the energy–angle form the derivation is one line: with $p=\lvert\vec p\rvert$, $d^{3}p=p^{2}dp\,d\Omega$ and $p\,dp=E\,dE$, the second because $\lvert\vec p\rvert^{2}=E^{2}-m^{2}$. The third row's caveat is the point: $d\Omega$ alone is invariant under rotations but not under boosts, and $E$ transforms under boosts, so the factorisation is useful only for rotation-invariant integrands — though the angular part is the round measure on the sky, which is why the sky's measure is the one an observer integrates over in the cosmic microwave background.

### 4. The four-dimensional form, and why $\tfrac{1}{2E}$ is not a convention

The same integral in four dimensions is

$$
\int d^{4}p\;\delta\bigl(N(\tilde Q_\Phi)+m^{2}\bigr)\,\mathrm{H}_{\mathrm{hvs}}(p_0)\,f(\tilde Q_\Phi)=\int\frac{d^{3}p}{2E_{\vec p}}\,f_{\mathrm{shell}}(\vec p),
$$

with $f_{\mathrm{shell}}(\vec p)$ the restriction of $f$ to the shell, $N(\tilde Q_\Phi)=-p_0^{2}+\lvert\vec p\rvert^{2}$ on the free material element and $\mathrm{H}_{\mathrm{hvs}}$ the Heaviside step that keeps the energy positive. The particle's own momentum is the fixed comparison point with $N(\tilde P_\Phi)=-m^{2}$, so the delta's argument is $\mathcal M(\tilde Q_\Phi)=N(\tilde Q_\Phi)-N(\tilde P_\Phi)$ and the shell it selects is $N(\tilde Q_\Phi)=-m^{2}$. The root contributes the factor,

$$
\delta\bigl(N(\tilde Q_\Phi)+m^{2}\bigr)=\frac{1}{2E}\Bigl[\delta\bigl(p_0-E\bigr)+\delta\bigl(p_0+E\bigr)\Bigr],
$$

and the step function keeps the positive-energy root; so the $\tfrac{1}{2E}$ is the Jacobian of the delta function and *not* a convention — the convention is only whether one writes it inside or outside. The simplest invariant integral is $\int\frac{d^{3}p}{2E_{\vec p}}e^{-ip\cdot x}$, the positive-frequency part of the invariant delta function; its invariance follows from the measure's, and although it does not vanish outside the light cone (it decays exponentially), its antisymmetric combination does — the commutator is supported on the light cone and vanishes at spacelike separation, which is the microcausality statement, and it too follows from the measure's invariance.

### 5. Normalisation is a choice, stated once

There are three standard normalisations, differing by powers of $2E$ and $2\pi$: covariant with $(2\pi)^{3}$, $\langle\vec p\vert\vec q\rangle=2E_{\vec p}(2\pi)^{3}\delta^{3}(\vec p-\vec q)$; covariant without it, $\langle\vec p\vert\vec q\rangle=2E_{\vec p}\delta^{3}(\vec p-\vec q)$; and non-relativistic, $\langle\vec p\vert\vec q\rangle=\delta^{3}(\vec p-\vec q)$ with the amplitude absorbed into the state, $N_{\vec p}^{2}=2E_{\vec p}$. They are related by absorbing that amplitude and by a power of $2\pi$; the root is a half power of the base units and is never printed. The corpus uses the covariant one, because it makes the measure's invariance manifest: the identity operator reads

$$
1=\int\frac{d^{3}p}{2E_{\vec p}}\,|p\rangle\langle p| ,
$$

with no extra factor. A normalisation error is a factor of $2E$ per external leg, and it is the most common error in a calculation that mixes conventions, which is why the convention is stated once and referred to thereafter. The measure itself has the dimension of a momentum squared, $M^{2}L^{2}T^{-2}$, since $d^{3}p$ is a momentum cubed and $E$ a momentum; a dimensionless measure divides by $(2\pi)^{3}$ and multiplies by the volume, the counting convention of statistical mechanics.

### 6. The exceptional cases

The vertex. At $p=0$ the orbit degenerates to a point and its stabiliser is the whole group; the measure on a point is the counting measure and the invariant "integral" is evaluation at zero — the zero-momentum state is the vacuum, and its measure is not a density at all. This is the one place where the homogeneous-space description fails, and it fails because $G/G$ is a point and not a manifold.

The null orbit. On it $E=\lvert\vec p\rvert$, so $d^{3}p/(2E)$ is singular at the vertex and not integrable there; the correct statement keeps the vertex out and uses $d^{4}p\,\delta(N)\,\mathrm{H}_{\mathrm{hvs}}(p_0)$, which on the cone becomes $\tfrac12E\,dE\,d\Omega$ with $E>0$ — a genuine density, since $E$ is now the radial coordinate of the cone. So the massless measure exists and is well behaved away from the vertex; what fails is the *massive* form's limit, because the massive form's $E$ does not vanish as $m\to0$.

The boundary between them. As $m\to0$ the normalisation $m^{2}/2$ of the velocity form vanishes, so the massive measure degenerates to zero on the velocity ball and the whole mass moves to the boundary — the measure-theoretic form of the statement that a massless particle is not a limit of massive ones with a finite mass.

The spacelike orbit. There the measure is $d^{3}p/(2\lvert p_3\rvert)$ with $p_3$ the chosen coordinate, because the one-sheeted hyperboloid meets each line of constant $(p_0,p_1,p_2)$ twice and $\delta(N-\mu^{2})$ has two roots, at $p_3=\pm\sqrt{\mu^{2}+p_0^{2}-p_1^{2}-p_2^{2}}$; the step function is replaced by a choice of branch. The construction is the same and the physical interpretation is different.

## What the Article Does Not Claim

- $\tfrac{1}{2E}$ is not a convention: it is the delta function's Jacobian; only its placement is conventional.
- The $d\Omega$ factorisation is not boost-invariant: it holds for rotation-invariant integrands only.
- The massless orbit is not the limit of massive orbits with finite mass; the massive measure degenerates to zero instead.
- The vertex is not a manifold, and its "measure" is the counting measure.
- The normalisation choice is not physical content; it is a bookkeeping convention stated once.

## Five-Sentence Summary

1. A mass shell is the homogeneous space $G/G_{\tilde P}$, and unimodularity of the group and its little groups is what guarantees an invariant measure on it.
2. In momentum coordinates that measure is $d^{3}p/(2E)$, whose invariance is the Jacobian identity $\det(\partial\vec p'/\partial\vec p)=E'/E$, verified to twelve digits.
3. The same density appears as $m^{2}d^{3}v/2(1-v^{2})^{2}$ in velocity and as $\tfrac12p\,dE\,d\Omega$ in energy and angle, the last invariant in its angular part only.
4. The four-dimensional form $d^{4}p\,\delta(N+m^{2})\mathrm{H}_{\mathrm{hvs}}(p_0)$ is the same measure, with $\tfrac{1}{2E}$ the delta function's Jacobian, and the corpus normalises states covariantly so that the identity is $\int\frac{d^{3}p}{2E}|p\rangle\langle p|$.
5. The vertex is a degenerate orbit, the null orbit needs the cone form, the spacelike orbit needs a branch choice, and the massive measure degenerates to zero as $m\to0$.

## One-Sentence Version

The invariant measure on a mass shell exists because the orbit is a quotient by a unimodular stabiliser, and in every coordinate system it is the one density whose Jacobian under a boost is exactly $E'/E$.

## What This Simplification Omits

- The cross-references to the Wigner-classification, little-group, null-cone and aberration articles, the derivations of the quotient dimensions, and the Summary of Notation and Further Reading.

Kept: the quotient construction and fibre description; all three orbits with their stabilisers, quotients and $6-3=3$ dimension count; the invariance definition in both forms; the boost law, the Jacobian identity and the twelve-digit check with $1.556186218$ at $E=1.224745$; the $E=p_t$ reading with $N=-E^{2}+\lvert\vec p\rvert^{2}=-m^{2}$ and the dimensional remarks; the three-row table with its third-row caveat; $d\mu$ with $E_{\vec p}$, positivity, smoothness and infinite volume; the velocity form with the $4.000000000$ check at $\vec v=(0.3,0.4,0.5)$ and the hyperbolic metric; the energy–angle derivation and the sky remark; the four-dimensional form with $\mathcal M(\tilde Q_\Phi)$, the root decomposition and the step function; the two-point function, the exponential decay and the commutator's support; all three normalisation conventions with $N_{\vec p}^{2}=2E_{\vec p}$; the identity operator; the per-leg $2E$ error warning; the dimension $M^{2}L^{2}T^{-2}$; the vertex, null-orbit, boundary and spacelike cases with $d^{3}p/(2\lvert p_3\rvert)$ and both roots; and all five disclaimers.
