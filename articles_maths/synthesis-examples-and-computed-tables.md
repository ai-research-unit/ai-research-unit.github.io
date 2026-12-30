# __Examples and Computed Tables for the Two Sectors__

## Introduction

This article supplies explicit elements in both sectors, their images under the central exchange and the squaring map, their spectra and their form values. The arithmetic is exact; the tables illustrate the eight comparison articles and introduce no new result.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the two sectors | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four forms | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the spectrum | [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html) |
| the squaring map | [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html) |
| the exchange | [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html) |
| the two group actions and orbits | [Similarity, Congruence and the Orbits on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html) |
| the forms and norms compared | [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html) |

## Elements in the Two Sectors

Take the standard basis $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$. The following elements are simple representatives:

| element | sector | coordinates |
|---|---|---|
| $\tilde Q_1=2e_t$ | $\mathbb{B}_\Psi$ | $q_t=2,\ \vec q'=0$ |
| $\tilde Q_2=e_t+i\vec e_x$ | $\mathbb{B}_\Psi$ | $q_t=1,\ \vec q'=(1,0,0)$ |
| $\tilde Q_3=2e_t+i\vec e_z$ | $\mathbb{B}_\Psi$ | $q_t=2,\ \vec q'=(0,0,1)$ |
| $\tilde Q_4=ie_t$ | $\mathbb{B}_\Phi$ | $q'_t=1,\ \vec q=0$ |
| $\tilde Q_5=\vec e_z$ | $\mathbb{B}_\Phi$ | $q'_t=0,\ \vec q=(0,0,1)$ |
| $\tilde Q_6=ie_t+\vec e_z$ | $\mathbb{B}_\Phi$ | $q'_t=1,\ \vec q=(0,0,1)$ |

The elements $\tilde Q_2$ and $\tilde Q_6$ are null for $N$; $\tilde Q_4$ has $N=-1$, $\tilde Q_5$ has $N=1$, $\tilde Q_1$ has $N=4$ and $\tilde Q_3$ has $N=3$.

## Form Values

For the four forms on $\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi$:

| element | $P$ | $N$ | $H$ | $\mathrm{Kr}$ |
|---|---:|---:|---:|---:|
| $\tilde Q_1=2e_t$ | $4$ | $4$ | $4$ | $4$ |
| $\tilde Q_2=e_t+i\vec e_x$ | $2$ | $0$ | $2$ | $0$ |
| $\tilde Q_3=2e_t+i\vec e_z$ | $5$ | $3$ | $5$ | $3$ |
| $\tilde Q_4=ie_t$ | $-1$ | $-1$ | $1$ | $1$ |
| $\tilde Q_5=\vec e_z$ | $-1$ | $1$ | $1$ | $-1$ |
| $\tilde Q_6=ie_t+\vec e_z$ | $-2$ | $0$ | $2$ | $0$ |

These entries check the restriction rules: on $\mathbb{B}_\Psi$, $P=H$ and $N=\mathrm{Kr}$; on $\mathbb{B}_\Phi$, $P=-H$ and $\mathrm{Kr}=-N$.

## Spectra

The characteristic quadratic $\eta^2-2Q_t\eta+N=0$ gives:

| element | $Q_t$ | $B^2$ | roots $\eta_\pm$ |
|---|---:|---:|---|
| $\tilde Q_1=2e_t$ | $2$ | $0$ | $2,2$ |
| $\tilde Q_2=e_t+i\vec e_x$ | $1$ | $-1$ | $0,2$ |
| $\tilde Q_3=2e_t+i\vec e_z$ | $2$ | $-1$ | $1,3$ |
| $\tilde Q_4=ie_t$ | $i$ | $0$ | $i,i$ |
| $\tilde Q_5=\vec e_z$ | $0$ | $1$ | $-i,i$ |
| $\tilde Q_6=ie_t+\vec e_z$ | $i$ | $1$ | $0,2i$ |

The Hermitia null example $\tilde Q_2$ has real roots including $0$, and the material null example $\tilde Q_6$ has purely imaginary roots including $0$.

## The Exchange and the Square

For the six elements:

| element | $J(\tilde Q)=i\tilde Q$ | $\tilde Q^2$ |
|---|---|---|
| $\tilde Q_1=2e_t$ | $2ie_t$ | $4e_t$ |
| $\tilde Q_2=e_t+i\vec e_x$ | $ie_t-\vec e_x$ | $2e_t+2i\vec e_x$ |
| $\tilde Q_3=2e_t+i\vec e_z$ | $2ie_t-\vec e_z$ | $5e_t+4i\vec e_z$ |
| $\tilde Q_4=ie_t$ | $-e_t$ | $-e_t$ |
| $\tilde Q_5=\vec e_z$ | $i\vec e_z$ | $-e_t$ |
| $\tilde Q_6=ie_t+\vec e_z$ | $-e_t+i\vec e_z$ | $-2e_t+2i\vec e_z$ |

The square of each $\tilde Q_j\in\mathbb{B}_\Phi$ ($j=4,5,6$) lies in $\mathbb{B}_\Psi$, and the exchange $J$ sends each $\tilde Q_j\in\mathbb{B}_\Psi$ ($j=1,2,3$) to $\mathbb{B}_\Phi$.

## Orbits

Under the unit-norm congruence group on $\mathbb{B}_\Phi$:

- $\tilde Q_4=ie_t$ has $N=-1$ and $q'_t>0$; its orbit is the sheet $q'_t>0$ of $q'_t{}^2-\lvert\vec q\rvert^2=1$.
- $\tilde Q_5=\vec e_z$ has $N=1$; its orbit is the spacelike hyperboloid $\lvert\vec q\rvert^2-q'_t{}^2=1$.
- $\tilde Q_6=ie_t+\vec e_z$ has $N=0$ and $q'_t>0$; its orbit is the punctured sheet $q'_t=\lvert\vec q\rvert>0$.

Under the $*$-unitary group on $\mathbb{B}_\Psi$:

- $\tilde Q_1=2e_t$ is fixed.
- $\tilde Q_2$ has $q_t=1$ and $\lvert\vec q'\rvert=1$; its orbit is the sphere $\{q_t=1,\lvert\vec q'\rvert=1\}$.
- $\tilde Q_3$ has $q_t=2$ and $\lvert\vec q'\rvert=1$; its orbit is the sphere $\{q_t=2,\lvert\vec q'\rvert=1\}$.

## A Congruence Check

Let $\tilde Q=\tfrac54 e_t+\tfrac34 i\vec e_x$. Then $N(\tilde Q)=\tfrac{25}{16}-\tfrac{9}{16}=1$, while $\tilde Q^{*}=\tilde Q$ and $\tilde Q^{*}\tilde Q=\tilde Q^2=\tfrac{17}{8}e_t+\tfrac{15}{8}i\vec e_x\ne e_t$; thus $\mathrm{Sd}_{\tilde Q}$ preserves $N$ and $\tilde Q$ is not unitary. Unitarity is the condition $\tilde U^{*}\tilde U=e_t$, separate from any norm level set. For the non-central unitary element $\tilde U=\vec e_z$ (so $\tilde U^{*}\tilde U=e_t$; here $N(\tilde U)=H(\tilde U)=1$), we have $\tilde U^{*}=-\vec e_z$ and $\tilde U\tilde U^{*}=-\vec e_z^2=e_t$, and $\mathrm{Ad}_{\tilde U}(\tilde Q)=\vec e_z \tilde Q(-\vec e_z)$ preserves $2\,\mathrm{Sc}$ and $N$. The central phase $\tilde U_\theta=\exp(i\theta)e_t$ is also unitary, since $\tilde U_\theta^{*}\tilde U_\theta=e_t$; it has $H(\tilde U_\theta)=1$ and $N(\tilde U_\theta)=e^{2i\theta}$, and acts trivially on every element because it is central.

## Limits

The tables are algebraic computations in the biquaternion basis. They use no physical interpretation, no state, no entropy and no dynamical law.

## Summary

The six representative elements show the four restriction rules, the two types of spectrum, the exchange $J$, the squaring map and the orbits under the two actions; the congruence check distinguishes the two actions. The form table confirms $P=H$, $N=\mathrm{Kr}$ on $\mathbb{B}_\Psi$ and $P=-H$, $\mathrm{Kr}=-N$ on $\mathbb{B}_\Phi$; the spectral table shows real roots on $\mathbb{B}_\Psi$ and imaginary roots on $\mathbb{B}_\Phi$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tilde Q_1,\tilde Q_2,\tilde Q_3$ | representatives in $\mathbb{B}_\Psi$ |
| $\tilde Q_4,\tilde Q_5,\tilde Q_6$ | representatives in $\mathbb{B}_\Phi$ |
| $J$ | $\tilde Q\mapsto i\tilde Q$ |
| $\mathrm{Sd}_{\tilde Q},\mathrm{Ad}_{\tilde U}$ | congruence and $*$-unitary similarity |

## Further Reading

- [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html). The restriction table used above.
- [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html). The exchange computations.
- [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html). The squaring map and its image.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html). The spectral formula used above.
- [Examples and Computed Tables for the Two Sectors](examples-and-computed-tables-for-the-two-sectors.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
