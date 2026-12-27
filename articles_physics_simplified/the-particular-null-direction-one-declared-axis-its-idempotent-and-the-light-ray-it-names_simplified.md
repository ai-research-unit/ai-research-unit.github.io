# __The Particular Null Direction: One Declared Axis, Its Idempotent and the Light Ray It Names (simplified)__

----> <a href="../articles_physics/the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A declared spatial direction and a null ray are one datum read in two sectors. The declared axis $\vec u_{\mathrm r}$ fixes two idempotents; multiplied by $i$ they are the two future null rays along that axis,
$$
\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),
\qquad
\langle\tilde{\mathcal L}_{\Phi,+}\rangle_\natural=0.
,\qquad 
\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r}),
\qquad
\langle\tilde{\mathcal L}_{\Phi,-}\rangle_\natural=0.
$$
A null leg of a null field is a positive multiple of one of them, so "which ray" is a discrete choice — the choice of idempotent — and not a sign convention. A congruence is the same declaration made at every point, a map into the sphere.

**Symbols:** $\vec u_{\mathrm r}$ the declared real unit pure element with $\vec u_{\mathrm r}^{2}=-1$; $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ its ordered completion; $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ the two projectors; $\zeta=(1,G)$ the spinor with stereographic coordinate $G$; $\vec n$ its Bloch vector.

## The Load-Bearing Ideas

### 1. One datum, two idempotents

$\vec u_{\mathrm r}$ is Hermitian and pure: it is an observable, and its square is $-1$. It fixes $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, which are Hermitian, idempotent, orthogonal, sum to the identity, and have vanishing norm — a projector onto a null direction is a zero divisor.

### 2. Multiplying by $i$ moves to the material sector

$\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(ie_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(ie_t+\vec u_{\mathrm r})$ is anti-Hermitian, hence an element of $\mathbb{B}_\Phi$, with $\langle\tilde{\mathcal L}_{\Phi,\pm}\rangle_\natural=0$: the two null rays of the axis. So the declared direction names a plane of projectors in one sector and the two light rays in the other, and the passage is multiplication by $i$.

### 3. The frame legs are the rays

The orthonormal frame adapted to the axis has legs $\vec u_t\pm\vec u_{\mathrm r}$; their null directions are those of the material N-null elements $\tilde{\mathcal L}_{\Phi,\mp}$. The correspondence is $\vec u_t+\vec u_{\mathrm r}\leftrightarrow2\tilde{\mathcal L}_{\Phi,-}=2i\tilde\Pi_{\mathrm{id},--}$ and $\vec u_t-\vec u_{\mathrm r}\leftrightarrow2\tilde{\mathcal L}_{\Phi,+}=2i\tilde\Pi_{\mathrm{id},++}$. The correspondence is an equality of null directions, not of elements: a frame leg is a basis letter, an idempotent is a projector.

### 4. Inward and outward are the two projectors

A null direction is a ray, not a line. The future ray along the axis and the future ray against it are $\tilde\Pi_{\mathrm{id},--}$ and $\tilde\Pi_{\mathrm{id},++}$. Calling a null direction "outward" or "inward" names one of the two, and that choice of projector is the whole ambiguity, not a convention about signs.

### 5. A congruence is a direction field

A single declared axis fixes a direction at one point. A congruence declares one at every point: a map $\vec u_{\mathrm r}:\text{domain}\to S^{2}$. Geodesy is the transport equation $\partial\vec n/\partial r'_t+(\vec n\cdot\vec\nabla_\Phi)\vec n=0$, and shear-freeness is the conformal distortion of the transverse metric. Both are conditions on one map into $S^2$.

### 6. Chart, spinor, Bloch vector

$G=\tan(\theta/2)e^{i\theta_{\mathrm{azm}}}$, $\zeta=(1,G)$, and $\vec n=(G+\bar G,-i(G-\bar G),1-\lvert G\rvert^{2})/(1+\lvert G\rvert^{2})$ returns $\vec u_r$. The declared axis, the Bloch vector of the spinor and the principal null direction are one direction in three languages.

### 7. The chart caveat

The second chart $G'=1/G$ returns $(x,-y,-z)/r$, a half-turn about the $x$-axis, **not** $-\vec u_r$. The antipodal direction is $G\mapsto-1/\bar G$. A formula moved between charts without the substitution reverses the wrong components, and the error is invisible in the modulus. The two charts and the substitution are the subject of [the string is the chart](the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move_simplified.html).

## The Accounting

| Statement | Status | Where it comes from |
| --- | --- | --- |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are idempotent and null | Derived | $\vec u_{\mathrm r}^{2}=-1$ |
| $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++},\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ are N-null elements of $\mathbb{B}_\Phi$ | Derived | $Q_t=i q'_t$ |
| The frame legs are the two rays | Derived | comparison of null directions |
| A congruence is a direction field | Definition | the map into $S^{2}$ |
| The second chart is a half-turn | Checked | the formula at $G'=1/G$ |

## The Last Line

One datum is written in two languages: the declared direction appears as its projectors and as its rays, and the sign is the choice of projector.
