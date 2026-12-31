# __The Domain of the Polar Decomposition: N-Regular Elements and the Zero-Divisor Cone (simplified)__

----> <a href="../articles_physics/the-domain-of-the-polar-decomposition-n-regular-elements-and-the-zero-divisor-cone.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The polar word $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm r}$ exists exactly on the elements of nonzero quaternionic norm — a complex hypersurface's complement — and on its complement, the zero-divisor cone where $N=0$, the field is not zero and its density is usually not zero, so the reading is a chart with a populated boundary and not a field: the equation lives on the whole algebra, only the word does not.

The boost factor is the rotor of the rapidity, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. The domain, and why the failure is one failure and not four

The word divides by the modulus $\varrho e^{i\theta_{\mathrm{pha}}}$, and $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}=N(\tilde\Xi)$, so it is a division by zero exactly where $N$ vanishes; conversely, where $N\neq0$ the modulus is a nonzero central number, $\tilde\Xi/(\varrho e^{i\theta_{\mathrm{pha}}})$ is invertible, and the polar decomposition into a Hermitian boost and a real rotor applies to every invertible element. Nothing in the field equation enters the statement: the equation decides which elements occur, the algebra decides which occur in the chart.

| extraction | formula | fails because |
|---|---|---|
| density | $\rho_{\mathrm{num}}=\varrho^{2}$ | $\varrho=0$ on the cone |
| phase | $\theta_{\mathrm{pha}}=\tfrac12\arg N$ | $\arg0$ is undefined |
| velocity | $\tilde V_{\Phi}=ic\tilde U_{\Psi,\mathrm{b}}^{-2}$ | the boost is not extracted |
| spin | $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ | the rotor is not extracted |

The three frames are read from one unit, and the unit is what the modulus normalises, so the chart either exists whole or not at all: there is no partial word keeping the density and dropping the velocity. That is the sharp difference between a chart and a field — a field has a value at every event, a chart only where its coordinates exist — and the two must not be identified on the boundary.

### 2. Codimension two, not one

For $\tilde Q=Q_t e_t+\vec Q$,

$$
N(\tilde Q)=Q_t^{2}+\vec Q\cdot\vec Q,
$$

with both $Q_t$ and $\vec Q$ complex, so $N=0$ is two real equations on eight real parameters and the solution set has six real dimensions. Checked by perturbing the zero divisor $e_t+i\vec e_z$ along each of the eight real directions by $0.1$: $\lvert N\rvert$ becomes $0.21$, $0.2002$, $0.01$, $0.01$, $0.01$, $0.01$, $0.2002$, $0.21$ for perturbations of $\mathrm{Re}\,Q_t$, $\mathrm{Im}\,Q_t$, $\mathrm{Re}\,Q_x$, $\mathrm{Im}\,Q_x$, $\mathrm{Re}\,Q_y$, $\mathrm{Im}\,Q_y$, $\mathrm{Re}\,Q_z$, $\mathrm{Im}\,Q_z$ — every direction leaves the cone, so it has no open neighbourhood anywhere. The two small values are the tangent plane and confirm the count: the $x$ and $y$ directions displace $N$ quadratically ($\lvert N\rvert=d^{2}=0.01$ at $d=0.1$), the temporal and $z$ directions linearly ($\lvert N\rvert=2d+d^{2}=0.21$) — two directions flat, six transverse, real codimension two measured at a point. The matrix picture agrees: the algebra is the complex $2\times2$ matrices, $N$ is the determinant up to a factor, and the cone is the singular matrices — complex dimension three, real dimension six. "Hypersurface" needs its qualifier: a hypersurface over $\mathbb{C}$, a codimension-two set over $\mathbb{R}$; calling it a real hypersurface is off by one dimension, and the perturbation check shows why it matters, since a real hypersurface would be left by a generic perturbation in one direction while a codimension-two set is left by every direction.

### 3. It is a cone, and it fails at every amplitude

$N(\alpha\tilde Q)=\alpha^{2}N(\tilde Q)$ for central $\alpha$, so the set is a union of complex lines through the origin — the name is exact and the failure is uniform in amplitude. Checked on a family: for $\tilde X=e_t+i\vec e_z$ scaled by $0.3$, $1$ and $5$, the norm is $0$ in all three cases while the Hermitian norm is $0.18$, $2$ and $50$ — the field grows and the chart never returns.

### 4. Two named families sit on the cone with non-zero density

Elements of definite value. If $\tilde X\vec e_z=\pm i\tilde X$ then $\tilde X(\vec e_z\mp ie_t)=0$ with $\vec e_z\mp ie_t\neq0$, so $\tilde X$ annihilates a nonzero element and is a zero divisor — the algebra's own statement, independent of the size of $\tilde X$. This family is the field of definite value: the eigenvalue equation projects onto one chiral piece, so a chiral field of any strength is outside the chart, and the Hermitian norms $0.18$, $2$, $50$ above show the density growing while the word stays undefined. A reader equating "no word" with "no field" would be wrong by the whole amplitude.

One-sided plane waves. With $\tilde\Upsilon_{\Phi}$ null (that is, $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=0$) and $\tilde\Xi_{0}$ a nonzero zero divisor, the plane wave $\tilde\Xi=\tilde\Xi_{0}e^{2\pi i\tilde\Upsilon_{\Phi}\cdot\tilde X}$ satisfies the field equation and

$$
N(\tilde\Xi)=N(\tilde\Xi_{0})e^{4\pi i\tilde\Upsilon_{\Phi}\cdot\tilde X}=0
$$

at every event, since a nonzero zero divisor times anything is a zero divisor. This is the massless one-sided wave, and it differs from the first family in kind: a pointwise condition on the value against a condition on the wavevector holding at every event of a solution. These two families answer the obvious objection that the cone is measure zero and ignorable: the chiral fields and the one-sided massless waves are standard fields, so the set is a place where physics sits, not a curiosity of parameter space.

### 5. The cone against the nodal set

The cone contains the nodal set and is strictly larger. On the centre the element is one complex number, the norm is its square, and the norm vanishes exactly when the number does — so the scalar fluid's chart fails exactly at the wave's nodes, where the density vanishes too, which is why the scalar fluid reads as a fluid with vortices rather than a chart with holes. In the spinor case the chart fails where the fluid is loudest: both families have non-vanishing density on part of their extent, so the chart's boundary cuts through the region where a fluid reading would be most confident.

### 6. What survives: the two-factor decomposition, and what it loses

Every element factors as

$$
\tilde\Xi=\tilde\Xi_{H}\tilde\Xi_{0},
$$

with $\tilde\Xi_{H}$ Hermitian positive semidefinite and $\tilde\Xi_{0}$ a partial isometry, defined where the four-factor word is not because it divides by the nonzero singular values of the element rather than by its norm. The Hermitian factor carries the scale, the partial isometry the direction; the split between velocity and spin is not made, because that needs the modulus to normalise two frames against each other. So the loss is specific: the chart loses the separation of the two frames and keeps the separation of scale from direction — and a fluid needs the first, which is why the two-factor form is a fallback for the algebra and not a substitute for the fluid.

### 7. The flow does not preserve the cone, except Schrödinger's

The domain is a condition at each event and is not conserved by any of the corpus's flows except the Schrödinger one. Klein–Gordon fails because the equation is second order; Dirac fails because the mass couples the two chiral pieces. Klein–Gordon check: with $\Xi_t(0,x)=0$ and $\partial_{t'}\Xi_t(0,x)$ an invertible element packet of width $2$, $2\pi\nu_{m}=1$, and a $1+1$ evolution on a periodic grid of $4000$ points spanning $60$ with step $10^{-4}$, the field starts on the cone and its maximum modulus is $0.0500$ at $t=0.05$ and $0.1983$ at $t=0.2$ — it leaves the cone immediately and returns only at isolated events. Dirac check: a field carrying one chiral piece alone is on the cone, and after evolution the modulus of the determinant rises from zero to $0.196$ at $t=0.2$ and $0.369$ at $t=0.4$, because the mass couples the pieces and a field carrying one alone does not keep one alone. The Schrödinger flow is the exception and the reason is multiplicative: it is left multiplication by an invertible element, so $N(\tilde U\tilde\Xi)=N(\tilde U)N(\tilde\Xi)$ with $N(\tilde U)\neq0$ preserves the norm exactly; a cone preserved by a flow is preserved by a group of invertibles, and the relativistic flows are not of that kind. Consequence: the chart is local in time as well as in space — a field's word at one event says nothing about the word nearby, and the chart can fail between two events at which it exists; a fluid reading is a family of chart patches, not a global chart.

### 8. The three limits of the reading

The non-relativistic limit collapses the word to a scale, a phase and a sign, and the fluid to a Madelung fluid: with the boost at $e_t$ and the rotor at $\varepsilon e_t$ the velocity is zero and the spin is the declared axis, and the brackets reduce to a continuity equation and a Hamilton–Jacobi equation with the quantum potential. That is a limit of the reading, not of the field — a slow field still has a spin, and the reading drops it because the rotor's angle has no effect on the remaining brackets; its error is of order the velocity squared over $c^{2}$ and is not uniform in the spin angle, so the limit is in the field's motion, not its amplitude. Zitterbewegung: the bilinears run at twice the field's phase and the doubling survives every limit, so a description resolving finer than $1/(2\omega)$ sees it and one averaging over it sees the mean — a coarse-graining whose scale is the Compton frequency, which is why the reading describes the field at scales long compared with the Compton wavelength. Rotor precession is a motion of the fourth factor with no counterpart in scale and phase, invisible to a central-only reading: the reading is of *all four* brackets or it is not the spin-half fluid. Each is a limit of the reading and none of the field.

## What the Article Does Not Claim

- It does not claim the cone's complement is connected: only the two families are exhibited.
- It does not claim the chart can be extended to the cone by any limiting procedure: the corpus has none.
- It does not claim the non-preservation is a difficulty for the theory — only for a reader who treats a chart as a field.
- It does not add dynamics: the domain is where the chart exists, the families are fields outside it, and the non-preservation belongs to flows already given.
- It does not add a condition excluding the cone; no such condition is in the corpus.

**The reading.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The cone is the boundary of the reading, and of measure zero. See [The Relativistic Quantum Space as a Fluid](../articles_physics/the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Five-Sentence Summary

1. The word exists if and only if $N\neq0$, and all four extractions fail together, so there is no partial word.
2. $N=0$ is two real conditions on eight parameters, a complex hypersurface of real codimension two, verified by perturbing a zero divisor in all eight directions.
3. The cone is a cone because $N$ scales as $c^{2}$, and it carries two named families — fields of definite value and one-sided null plane waves — both with non-vanishing density.
4. The cone is the nodal set in the scalar case and strictly larger in the spinor case, and only the two-factor decomposition survives on it.
5. Klein–Gordon and Dirac flows leave the cone while Schrödinger's preserves it, so the chart is local in space and time, and the reading's three limits are all limits of the reading rather than of the field.

## One-Sentence Version

In biquaternion form the fluid reading is a chart on the invertible elements: exact where the norm is nonzero, undefined on the zero-divisor cone — which is populated by chiral fields and one-sided massless waves — and not preserved in time by the relativistic flows.

## What This Simplification Omits

- The introduction's framing, the detailed discussion of what a reader should and should not conclude, and the summary, notation and further reading.

Kept: the theorem with its division argument; the extraction table; the codimension-two count with the eight-direction perturbation values; the matrix picture; the hypersurface qualifier; the cone property with the three scales; both families with their displays; the nodal-set comparison; the two-factor decomposition and its loss; both flow checks with all numerical values; the Schrödinger exception; and the three limits with the $1/(2\omega)$ and Compton statements.
