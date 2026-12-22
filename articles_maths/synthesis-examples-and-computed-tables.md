# __Examples and Computed Tables for the Two Sectors__

## Introduction

This article supplies explicit elements in both sectors, their images under the central exchange and the squaring map, their spectra and their form values. The arithmetic is exact; the tables illustrate the six comparison articles and introduce no new result.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the two sectors | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four forms | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the spectrum | [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html) |
| the squaring map | [The Squaring Map and the Level Sets of $N$ in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html) |
| the exchange | [The Sector Exchange by the Central $i$](synthesis-the-sector-exchange-by-the-central-i.html) |
| the two group actions and orbits | [Similarity and Congruence on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html) |
| the forms and norms compared | [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html) |

## Elements in the Two Sectors

Take the standard basis $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$. The following elements are simple representatives:

| element | sector | coordinates |
|---|---|---|
| $Q_1=2e_t$ | $\mathbb{B}_\Psi$ | $t=2,\ \vec s=0$ |
| $Q_2=e_t+i\vec e_x$ | $\mathbb{B}_\Psi$ | $t=1,\ \vec s=(1,0,0)$ |
| $Q_3=2e_t+i\vec e_z$ | $\mathbb{B}_\Psi$ | $t=2,\ \vec s=(0,0,1)$ |
| $X_1=ie_t$ | $\mathbb{B}_\Phi$ | $p_0=1,\ \vec p=0$ |
| $X_2=\vec e_z$ | $\mathbb{B}_\Phi$ | $p_0=0,\ \vec p=(0,0,1)$ |
| $X_3=ie_t+\vec e_z$ | $\mathbb{B}_\Phi$ | $p_0=1,\ \vec p=(0,0,1)$ |

The elements $Q_2$ and $X_3$ are null for $N$; $X_1$ has $N=-1$, $X_2$ has $N=1$, $Q_1$ has $N=4$ and $Q_3$ has $N=3$.

## Form Values

For the four forms on $\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi$:

| element | $P$ | $N$ | $H$ | $\mathrm{Kr}$ |
|---|---:|---:|---:|---:|
| $Q_1=2e_t$ | $4$ | $4$ | $4$ | $4$ |
| $Q_2=e_t+i\vec e_x$ | $2$ | $0$ | $2$ | $0$ |
| $Q_3=2e_t+i\vec e_z$ | $5$ | $3$ | $5$ | $3$ |
| $X_1=ie_t$ | $-1$ | $-1$ | $1$ | $1$ |
| $X_2=\vec e_z$ | $-1$ | $1$ | $1$ | $-1$ |
| $X_3=ie_t+\vec e_z$ | $-2$ | $0$ | $2$ | $0$ |

These entries check the restriction rules: on $\mathbb{B}_\Psi$, $P=H$ and $N=\mathrm{Kr}$; on $\mathbb{B}_\Phi$, $P=-H$ and $\mathrm{Kr}=-N$.

## Spectra

The characteristic quadratic $\eta^2-2Q_t\eta+N=0$ gives:

| element | $Q_t$ | $B^2$ | roots $\eta_\pm$ |
|---|---:|---:|---|
| $Q_1=2e_t$ | $2$ | $0$ | $2,2$ |
| $Q_2=e_t+i\vec e_x$ | $1$ | $-1$ | $0,2$ |
| $Q_3=2e_t+i\vec e_z$ | $2$ | $-1$ | $1,3$ |
| $X_1=ie_t$ | $i$ | $0$ | $i,i$ |
| $X_2=\vec e_z$ | $0$ | $1$ | $-i,i$ |
| $X_3=ie_t+\vec e_z$ | $i$ | $1$ | $0,2i$ |

The Hermitian null example $Q_2$ has real roots including $0$, and the material null example $X_3$ has purely imaginary roots including $0$.

## The Exchange and the Square

For the six elements:

| element | $J(X)=iX$ | $X^2$ |
|---|---|---|
| $Q_1=2e_t$ | $2ie_t$ | $4e_t$ |
| $Q_2=e_t+i\vec e_x$ | $ie_t-\vec e_x$ | $2e_t+2i\vec e_x$ |
| $Q_3=2e_t+i\vec e_z$ | $2ie_t-\vec e_z$ | $5e_t+4i\vec e_z$ |
| $X_1=ie_t$ | $-e_t$ | $-e_t$ |
| $X_2=\vec e_z$ | $i\vec e_z$ | $-e_t$ |
| $X_3=ie_t+\vec e_z$ | $-e_t+i\vec e_z$ | $-2e_t+2i\vec e_z$ |

The square of each $X_j\in\mathbb{B}_\Phi$ lies in $\mathbb{B}_\Psi$, and the exchange $J$ sends each $Q_j$ to $\mathbb{B}_\Phi$.

## Orbits

Under the unit-norm congruence group on $\mathbb{B}_\Phi$:

- $X_1=ie_t$ has $N=-1$ and $p_0>0$; its orbit is the sheet $p_0>0$ of $p_0^2-\lvert\vec p\rvert^2=1$.
- $X_2=\vec e_z$ has $N=1$; its orbit is the spacelike hyperboloid $\lvert\vec p\rvert^2-p_0^2=1$.
- $X_3=ie_t+\vec e_z$ has $N=0$ and $p_0>0$; its orbit is the punctured sheet $p_0=\lvert\vec p\rvert>0$.

Under the $*$-unitary group on $\mathbb{B}_\Psi$:

- $Q_1=2e_t$ is fixed.
- $Q_2$ has $t=1$ and $\lvert\vec s\rvert=1$; its orbit is the sphere $\{t=1,\lvert\vec s\rvert=1\}$.
- $Q_3$ has $t=2$ and $\lvert\vec s\rvert=1$; its orbit is the sphere $\{t=2,\lvert\vec s\rvert=1\}$.

## A Congruence Check

Let $Q=\tfrac54 e_t+\tfrac34 i\vec e_x$. Then $N(Q)=\tfrac{25}{16}-\tfrac{9}{16}=1$, while $Q^{*}=Q$ and $Q^{*}Q=Q^2=\tfrac{17}{8}e_t+\tfrac{15}{8}i\vec e_x\ne e_t$; thus $\mathrm{Sd}_Q$ preserves $N$ and $Q$ is not unitary. Unitarity is the condition $W^{*}W=e_t$, separate from any norm level set. For the non-central unitary element $W=\vec e_z$ (so $W^{*}W=e_t$; here $N(W)=H(W)=1$), we have $W^{*}=-\vec e_z$ and $WW^{*}=-\vec e_z^2=e_t$, and $\mathrm{Ad}_W(X)=\vec e_z X(-\vec e_z)$ preserves $2\,\mathrm{Sc}$ and $N$. The central phase $W_\theta=\exp(i\theta)e_t$ is also unitary, since $W_\theta^{*}W_\theta=e_t$; it has $H(W_\theta)=1$ and $N(W_\theta)=e^{2i\theta}$, and acts trivially on every element because it is central.

## Limits

The tables are algebraic computations in the biquaternion basis. They use no physical interpretation, no state, no entropy and no dynamical law.

## Summary

The six representative elements show the four restriction rules, the two types of spectrum, the exchange $J$, the squaring map and the orbits under the two actions; the congruence check distinguishes the two actions. The form table confirms $P=H$, $N=\mathrm{Kr}$ on $\mathbb{B}_\Psi$ and $P=-H$, $\mathrm{Kr}=-N$ on $\mathbb{B}_\Phi$; the spectral table shows real roots on $\mathbb{B}_\Psi$ and imaginary roots on $\mathbb{B}_\Phi$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Q_1,Q_2,Q_3$ | representatives in $\mathbb{B}_\Psi$ |
| $X_1,X_2,X_3$ | representatives in $\mathbb{B}_\Phi$ |
| $J$ | $X\mapsto iX$ |
| $\mathrm{Sd}_Q,\mathrm{Ad}_W$ | congruence and $*$-unitary similarity |

## Further Reading

- [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html). The restriction table used above.
- [The Sector Exchange by the Central $i$](synthesis-the-sector-exchange-by-the-central-i.html). The exchange computations.
- [The Null Cones, the Idempotents and the Squaring Map](synthesis-the-null-cones-idempotents-and-the-squaring-map.html). The squaring map and its image.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html). The spectral formula used above.
