# __Wave–Particle Duality and the Weight of a Level Set: Coarea, Exponential Type and the Projection That Cannot Be Local (simplified)__

----> <a href="../articles_physics/wave-particle-duality-and-the-weight-of-a-level-set.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A level set is a set and a set carries no measure, so the count of states needs a density on the shell — the coarea weight, one over the gradient of the dispersion — and the same reading of a transform of an indicator gives the reach of a state and the impossibility of a sharp, local cut.

**Symbols:** $\sigma_{\mathcal{P}}$ the symbol; $\nu_t^{\prime}(\vec\nu_\Phi)$ the dispersion; $\kappa$ a value of the energy wave number; $S_\kappa$ the shell at that value; $\rho(\kappa)$ the weight (density of labels per unit energy); $\nu_m=mc/h$; $R$ the support radius; $B$ the band half-width; $\chi$ a multiplier symbol; $P$ a multiplier; $K(x)$ a kernel; $\mathcal{F}$ the transform.

## The Load-Bearing Ideas

### 1. The weight is a Jacobian

The density of states is a delta on the symbol's zero set: $\rho(\kappa)=\int_{\mathbb{R}^3}\delta(\nu_t^{\prime}(\vec\nu_\Phi)-\kappa)d^3\nu_\Phi$, the delta saying only the labels on the shell contribute and the integral that all of them do, with nothing assumed about a state — the number is a property of the symbol alone. Evaluating the delta by a change of variable, with $\nu_t^{\prime}$ normal to the shell and $S_\kappa$ the shell, gives $\rho(\kappa)=\oint_{\nu_t^{\prime}=\kappa}\frac{dS}{|\partial\nu_t^{\prime}/\partial\vec\nu_\Phi|}$ — the coarea formula, which contains no dynamics. A steep dispersion carries little weight and a flat one a great deal, because the same interval of energy spans a thin or a thick slab of wave-number space. That Jacobian is one over the derivative of the dispersion and nothing else: two symbols with the same zero set have different weights whenever their gradients differ.

The relativistic instance exactly: for $\nu_t^{\prime}=\sqrt{\nu_\Phi^2+\nu_m^2}$ the gradient is $\vec\nu_\Phi/\nu_t^{\prime}$ with modulus $\nu_\Phi/\nu_t^{\prime}$, the shell at fixed $\kappa$ is a sphere of radius $\nu_\Phi=\sqrt{\kappa^2-\nu_m^2}$ and area $4\pi\nu_\Phi^2$, so the weight is $4\pi\nu_\Phi^2\frac{\kappa}{\nu_\Phi}=4\pi\nu_\Phi\kappa$ — a form with a threshold and no other structure: at $\kappa=\nu_m$ the momentum vanishes and the weight with it, and above the threshold it grows without bound. One factor is easy to miss: if the delta is written in the symbol instead of in the dispersion, the integral returns $1/(2\nu_t^{\prime})$ times the weight.

### 2. The weight checked

On a lattice the histogram is the definition, not an approximation to it, and the coarea formula is a claim about it: the measured bin counts and shell integrals agree with relative differences from $2.9\times10^{-3}$ down to $3.3\times10^{-4}$, the finest bin tried. The residual is the bin width and not the formula, degrading on either side of the best bin because a narrower bin counts fewer points and a wider one averages. The symmetry is a check the counting cannot fake: the symbol satisfies $\sigma(-\vec\nu_\Phi)=-\sigma(\vec\nu_\Phi)$, so the weight at $+E$ equals the weight at $-E$, and the measured counts are equal to every printed digit. The relativistic identity closes to six digits: a narrow Gaussian stand-in for the delta at $\nu_m=1$ gives $0.084960558$ against $0.084960395$ at $\kappa=1.5$ (relative difference $1.9\times10^{-6}$), $0.175493633$ against $0.175493438$ at $\kappa=2.0$ ($1.1\times10^{-6}$), and $0.429869578$ against $0.429869376$ at $\kappa=3.0$ ($4.7\times10^{-7}$) — the error falling as the shell moves from the threshold, which is the mark of a Gaussian standing in for a delta.

### 3. Three shapes of symbol, three weights

The weight is a property of the gradient, so it classifies symbols by their gradients and not by their equations: a linear symbol has a constant gradient, which is the whole graphene result; a hyperbolic symbol has a gradient vanishing at the threshold, which is the whole massive result; a constant symbol has no gradient and the formula fails at the only place it is used.

| dispersion | gradient | level set | weight |
| --- | --- | --- | --- |
| $v\nu_\Phi$, linear | the constant $v$ | a sphere | $\kappa^2/(2\pi^2v^3)$ |
| $\sqrt{\nu_\Phi^2+\nu_m^2}$, hyperbolic | $\nu_\Phi/\nu_t^{\prime}$, zero at the threshold | a sphere in $\vec\nu_\Phi$ at each $\kappa$ | $\nu_\Phi\kappa/(2\pi^2)$ |
| constant | zero | a surface of positive measure | a delta on that surface |

For the linear case the gradient has modulus $v$ everywhere, the shell is a sphere of area $4\pi\kappa^2/v^2$, so $\rho(\kappa)=4\pi\frac{\kappa^2}{v^2}\frac{1}{v}=\frac{4\pi\kappa^2}{v^3}$; measured against a numerical delta integral at $v=1,2,4$ and $\kappa=0.2,0.4$, the relative differences are $1.0\times10^{-4}$ and $2.5\times10^{-5}$. The third row is not a pathology: a flat band is a symbol with no gradient on a set, and the weight's divergence there is the exact statement that the set has positive measure.

### 4. Where the weight becomes infinite

The formula fails where the gradient vanishes, and the failure is local: a regular point has a neighbourhood in which the shell is a graph, a critical point has none. A saddle gives a logarithmic divergence with coefficient exactly $1/(2\pi^2)$: on the square lattice with $\sigma=-2(\cos k_x+\cos k_y)$ the critical points are the four where both sines vanish, and the seven successive slopes against $\log E$ are $-0.050889$, $-0.050242$, $-0.050585$, $-0.050350$, $-0.051021$, $-0.050520$, $-0.050115$ against $-1/(2\pi^2)=-0.050661$ from the saddle's quadratic form. A periodic symbol must have critical points, and that is why the weight is a distribution on every lattice: a continuous function on a compact set attains a maximum and a minimum, and at each the gradient of the symbol vanishes.

### 5. The reach of a state is exponential type

By Paley–Wiener, a state supported in a ball of radius $R$ has a transform of exponential type $R$, entire and obeying the bound, so $R=\lim_{b\to\infty}\frac{1}{b}\log|\mathcal{F}[\tilde F](ib)|$ — proved for $\mathbb{B}$-valued functions in the companion article. The limit is approached from below, and how far below is arithmetic: for the indicator of an interval of half-width $1$ the estimate at finite $b$ is exactly $1+b^{-1}\log[(1-e^{-2b})/b]$, which is $0.94522467$ at $b=80$ and $0.96828016$ at $b=160$; on a $C^\infty$ bump of the same radius it is $0.39795817$, $0.58025586$, $0.71150692$, $0.80287960$, $0.86541704$ at $b=10,20,40,80,160$ — the smoother the state, the further out the limit is pushed. Two things the maths articles do not carry: a front moves the type at exactly the speed of the front, since for $u(x,t)=f(x-t)$ with $f$ the indicator the transform acquires the factor $e^{i\theta}$ of a shift and no more; and the degree of the symbol decides whether that rate is finite at all, since for the heat equation the multiplier $e^{-\zeta^2t}$ at $\zeta=ib$ is $e^{b^2t}$ and the estimate grows like $bt$. A decay rate and a support radius are numbers read at the two ends of one axis, and the exclusivity is already a corollary: the retarded Green's function is supported on the cone and has no decay constant, the Euclidean one has the decay constant $\nu_m$ and infinite support.

### 6. The cut that cannot be sharp, and the tail it forces

An exact projection is an indicator, in one line: for a multiplier $P$ with symbol $\chi$, $P^2=P$ if and only if $\chi^2=\chi$ pointwise if and only if $\chi\in\{0,1\}$ pointwise — idempotence is a pointwise condition on the symbol, so a projection selects a set. Measured, $\max|\chi^2-\chi|$ is exactly $0$ for the indicator of an interval and $0.250000$ for the Gaussian. The transform of an indicator is a sinc and a sinc has a $1/x$ tail: for the band $[-B,B]$, $K(x)=\frac{1}{2\pi}\int_{-B}^{B}e^{-i\zeta x}d\zeta=\frac{\sin(Bx)}{\pi x}$, whose envelope is exactly $1/(\pi x)$; measured at the six points where $\sin(Bx)=\pm1$ with $B=3$, the product $xK(x)$ is $0.31830989$ at each. The tail's order is the order of the symbol's first broken derivative — the same ladder as the weight: an indicator jumps, so its kernel decays as $1/x$; a tent has a broken slope, so its kernel decays as $1/x^2$. So resolution and range are conjugate and the trade is quantitative: a sharp band edge acts by convolution with a $1/(\pi x)$ kernel and its range is infinite, while a graded edge has finite range. On the lattice the obstruction disappears: every symbol is periodic, the band is closed by construction, and an idempotent multiplier is available with no tail.

### 7. The three are one statement, and what it does to the duality

| the set | its indicator | the transform | the number |
| --- | --- | --- | --- |
| the shell $\nu_t^{\prime}=\kappa$ | $\delta(\nu_t^{\prime}(\vec\nu_\Phi)-\kappa)$ | the weight $1/\lvert\partial\nu_t^{\prime}/\partial\vec\nu_\Phi\rvert$ | a density of labels per unit energy |
| a ball of radius $R$ | the indicator of the ball | a function of exponential type $R$ | the reach of the state |
| a band $[-B,B]$ | the multiplier's symbol | $\sin(Bx)/(\pi x)$ | the range of the projection |

The middle row looks different and is not: a support is a set in position space, its indicator is a state, and the transform's growth at infinity is the set's radius, so the radius is read off the transform exactly as the weight is read off the gradient. In the duality, the wave arm is a level set and the particle arm a count, and the weight is the only place the two meet: a level set alone cannot be counted and a count alone has no set — the count is the level set plus the weight, a spectrum being a measure, and a measure a set and a density. The two defects and their repairs sit one sentence apart: a count built on the quaternion norm would count nothing because the norm vanishes on the state module, and a count built on a level set would count nothing because a set has no measure. Nothing is added to the duality — no form, no arm, no equation — only one property of the zero set the earlier articles located.

Limits: the weight is a distribution and not always a function, unusable as a density at a critical point or a flat band; coarea needs a non-vanishing gradient, so the first result is a statement about regular points; the density counts labels, and that a label is a state is an identification imported from the quantum articles, not derived here; Paley–Wiener is stated in one variable and used on a four-dimensional transform, the type being the larger of the two sides; the reach is a property of a particular solution and not of the algebra; the sinc tail does not make measurement impossible, only forbids an exact projection with a finite range; and none of the ingredients — coarea, density of states, van Hove singularity, Paley–Wiener, the sinc kernel, the resolution–range trade — is claimed as new physics.

## Five-Sentence Summary

1. A set carries no measure, so the count of states on the mass shell needs a density, and that density is one over the gradient of the dispersion.
2. The coarea formula gives that weight, with the relativistic case $4\pi\nu_\Phi\kappa$, and the lattice counts and Gaussian checks confirm it to $3.3\times10^{-4}$ and six digits.
3. The weight classifies symbols by their gradients, diverges logarithmically at a saddle with coefficient $1/(2\pi^2)$, and is a distribution on every lattice.
4. The same reading of a transform of an indicator gives the reach of a state as an exponential type, and forbids a sharp, local cut because an indicator's kernel has a $1/(\pi x)$ tail.
5. The three — weight, reach, range — are one operation on three sets, and together they supply the density the earlier articles' level set lacked.

## One-Sentence Version

The count of states is the level set plus the weight, and the same transform-of-an-indicator reading gives the reach of a state and the impossibility of a sharp, local projection.

## What This Simplification Omits

- The open questions, the summary, the notation table, the further reading, and the middle rows of the measured histograms and slope tables.

Kept: the claim; the symbol list; the delta definition, the coarea box and the slab reading; the "two symbols, two weights" remark; the full relativistic computation and the $1/(2\nu_t^{\prime})$ factor; the lattice-as-definition statement, the $3.3\times10^{-4}$ best agreement and the residual explanation; the symmetry check; all three Gaussian comparisons with their relative differences; the three-shapes table, the linear computation and its measured differences, and the flat-band remark; the regular-versus-critical distinction; the saddle coefficient with all seven slopes and $-0.050661$; the compactness argument; the Paley–Wiener formula with $0.94522467$; the front and heat-equation statements; the decay-rate-versus-support exclusivity; the idempotence equivalence with both measured residuals; the sinc display, envelope and $0.31830989$; the derivative ladder and the resolution–range trade; the lattice escape; the three-set table and its middle-row explanation; the duality reading with the two defects; and every limit including the no-novelty disclaimer.
