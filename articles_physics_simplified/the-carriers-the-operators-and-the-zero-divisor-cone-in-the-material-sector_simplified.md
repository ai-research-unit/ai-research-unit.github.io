# __The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector (simplified)__

----> <a href="../articles_physics/the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The material sector takes the spin-one carrier $\mathfrak{k}=\mathbb{R}^{3}$, whose closure is the anti-Hermitian slice $\mathbb{B}_\Phi$. The congruence $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ preserves the slice for every $\tilde Q$ and preserves $N$ when $N(\tilde Q)=\pm1$. The singular parameters of the congruence are the light cone, and every non-zero lightlike four-momentum is $2ip_0\tilde\Pi_{\mathrm{id},--}(\vec n)$, an imaginary multiple of a pure-state projector.

**Symbols:** $\mathfrak{k}=\mathbb{R}^{3}$ the vector triple; $\mathrm{Sd}_{\tilde Q}$ the congruence; $\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n)$; $\mathcal Z=\{N=0\}$ the cone.

## The Load-Bearing Ideas

### 1. The carrier and its closure

| carrier | dim | spin | action | closure |
| --- | ---: | ---: | --- | --- |
| line $\mathbb{R}e_t$ | 1 | 0 | trivial | centre $\mathbb{C}e_t$ (dim 2) |
| plane $\Sigma(\vec u)$ | 2 | $\tfrac12$ | left multiplication | minimal ideal (dim 4), then $\mathbb{B}$ |
| vector part $\mathfrak{k}$ | 3 | 1 | conjugation | anti-Hermitian slice $\mathbb{B}_\Phi$ (dim 4) |

The material sector takes the last row. On $\mathfrak{k}$, $N(\vec v)=\lvert\vec v\rvert^{2}>0$: the only carrier with definite norm. Its closure is $\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathfrak{k}$; the vector triple alone is not closed under the product because $\vec v^{2}=-\lvert\vec v\rvert^{2}e_t$. The spectrum is $\{+1,-1,0\}$ ($2s+1=3$) with Lie algebra $\mathfrak{u}(2)=\mathfrak{u}(1)\oplus\mathfrak{su}(2)$.

### 2. The operators

One-sided $L_{\tilde Q}(X)=\tilde QX$ does not preserve the slice: $(L_{\tilde Q}X)^{*}=-X\tilde Q^{*}$, which equals $-\tilde QX$ only when $\tilde QX=X\tilde Q^{*}$. Only real central multiples $\alpha e_t$ preserve it. The congruence does preserve it:

$$
(\tilde QX\tilde Q^{*})^{*}=\tilde QX^{*}\tilde Q^{*}=-\tilde QX\tilde Q^{*}.
$$

Two groups act: $N(\tilde Q)=\pm1$ preserves $N$ and the light cone (the $N=1$ component is $\mathrm{SL}(2,\mathbb{C})\to\mathrm{SO}^{+}(3,1)$); $\tilde Q^{*}\tilde Q=e_t$ preserves $H$.

### 3. The singular locus and the cone

$\mathrm{Sd}_{\tilde Q}$ is invertible iff $N(\tilde Q)\ne0$. A non-zero lightlike parameter factorizes as

$$
\tilde Q=ip_0e_t+p_0\vec n=2ip_0\tilde\Pi_{\mathrm{id},--}(\vec n),\qquad \tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n),
$$

with $\tilde\Pi_{\mathrm{id},--}$ a rank-one Hermitian idempotent. Then

$$
\mathrm{Sd}_{\tilde Q}(X)=4p_0^{2}\tilde\Pi_{\mathrm{id},--}X\tilde\Pi_{\mathrm{id},--},
$$

of rank $1$ on $\mathbb{B}_\Phi$: image the real null line $\mathbb{R}(i\tilde\Pi_{\mathrm{id},--})$, kernel dimension $3$. The singular locus of the frame-change family is therefore the light cone.

The zero-divisor cone splits by $Q_t$ into the pure square-zero stratum ($Q_t=0$) and the idempotent-type stratum ($Q_t\ne0$). On the slice $Q_t=ip_0$; the pure stratum meets the slice only at the origin, so the material light cone lies entirely in the idempotent-type part. In the matrix model the cone is the rank-one locus.

## What This Simplification Omits

The source table, the derivation of the carrier roster, the full operator families and the matrix-model verification are in the [full article](../articles_physics/the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html).
