# __The Particular Null Direction: One Declared Axis, Its Idempotent and the Light Ray It Names (simplified)__

----> <a href="../articles_physics/the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A declared spatial direction and a null ray are one datum read in two sectors. The declared axis $\vec u_{\mathrm r}$ fixes two idempotents; multiplied by $i$ they are the two future null rays along that axis, with four-vectors $\tfrac12(1,\mp\vec u_{\mathrm r})$. A null leg of a null field is a positive multiple of one of them, so "which ray" is a discrete choice — the choice of idempotent — and not a sign convention. A congruence is the same declaration made at every point, a map into the sphere.

**Symbols:** $\vec u_{\mathrm r}$ the declared real unit pure element with $\vec u_{\mathrm r}^{2}=-1$; $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ its ordered completion; $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ the two projectors; $\zeta=(1,G)$ the spinor with stereographic coordinate $G$; $\vec n$ its Bloch vector.

## The Load-Bearing Ideas

### 1. One datum, two idempotents

$\vec u_{\mathrm r}$ is Hermitian and pure: it is an observable, and its square is $-1$. It fixes $\tilde\Pi_{\mathrm{id},\pm}$, which are Hermitian, idempotent, orthogonal, sum to the identity, and have vanishing norm — a projector onto a null direction is a zero divisor.

### 2. Multiplying by $i$ moves to the material sector

$i\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(ie_t\mp\vec u_{\mathrm r})$ is anti-Hermitian, and with $Q_t=i q'_t$ its material four-vector is $\tfrac12(1,\mp\vec u_{\mathrm r})$: null, future, the two rays of the axis. So the declared direction names a plane of projectors in one sector and the two light rays in the other, and the passage is multiplication by $i$.

### 3. The frame legs are the rays

The orthonormal frame adapted to the axis has legs $\vec u_t\pm\vec u_{\mathrm r}$, with four-vectors $(1,\pm\vec u_{\mathrm r})$. These are the same two rays: $\vec u_t+\vec u_{\mathrm r}\leftrightarrow2i\tilde\Pi_{\mathrm{id},-}$ and $\vec u_t-\vec u_{\mathrm r}\leftrightarrow2i\tilde\Pi_{\mathrm{id},+}$. The equality is an equality of four-vectors, not of elements: a frame leg is a basis letter, an idempotent is a projector.

### 4. Inward and outward are the two projectors

A null direction is a ray, not a line. The future ray along the axis and the future ray against it are $\tilde\Pi_{\mathrm{id},-}$ and $\tilde\Pi_{\mathrm{id},+}$. When an article says "outward" or "inward" it is naming one of the two, and the whole ambiguity of the null-field example is that choice, not a convention about signs.

### 5. A congruence is a direction field

The conditional sections declare one axis, once. A congruence declares one at every point: a map $\vec u_{\mathrm r}:\text{domain}\to S^{2}$. Geodesy is the transport equation $\partial\vec n/\partial r'_t+(\vec n\cdot\vec\nabla_\Phi)\vec n=0$, and shear-freeness is the conformal distortion of the transverse metric. Both are conditions on one map, which is why the conditional sections and the null-field articles talk about the same object.

### 6. Chart, spinor, Bloch vector

$G=\tan(\theta/2)e^{i\theta_{\mathrm{azm}}}$, $\zeta=(1,G)$, and $\vec n=(G+\bar G,-i(G-\bar G),1-\lvert G\rvert^{2})/(1+\lvert G\rvert^{2})$ returns $\vec u_r$. The declared axis, the Bloch vector of the spinor and the principal null direction are one direction in three languages.

### 7. The chart caveat

The second chart $G'=1/G$ returns $(x,-y,-z)/r$, a half-turn about the $x$-axis, **not** $-\vec u_r$. The antipodal direction is $G\mapsto-1/\bar G$. A formula moved between charts without the substitution reverses the wrong components, and the error is invisible in the modulus. The two charts and the substitution are the subject of [the string is the chart](the-string-is-the-chart-two-stereographic-charts-the-spinor-pair-and-the-locus-that-does-not-move_simplified.html).

## The Accounting

| Statement | Status | Where it comes from |
| --- | --- | --- |
| $\tilde\Pi_{\mathrm{id},\pm}$ are idempotent and null | Derived | $\vec u_{\mathrm r}^{2}=-1$ |
| $i\tilde\Pi_{\mathrm{id},\pm}$ has four-vector $\tfrac12(1,\mp\vec u_{\mathrm r})$ | Derived | $Q_t=i q'_t$ |
| The frame legs are the two rays | Derived | comparison of four-vectors |
| A congruence is a direction field | Definition | the map into $S^{2}$ |
| The second chart is a half-turn | Checked | the formula at $G'=1/G$ |

## The Last Line

The corpus has been carrying one datum in two languages and a sign without a reason. The datum is the declared direction; the two languages are its projectors and its rays; the sign is the choice of projector.
