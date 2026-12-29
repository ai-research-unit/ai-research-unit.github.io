# __The Material Layer Read as a Causal Structure: The Null Cone as the Union of the Layers__

## Introduction

The material sector $\mathbb B_\Phi$ is Minkowski space of signature $(3,1)$ with the norm $N=-q_t^{2}+|\vec w|^{2}$; its null cone is the set $q_t^{2}=|\vec w|^{2}$. Every declared axis selects a layer $\mathcal M_{\vec u_{\mathrm r}}$ whose null set is the pair of light lines through the axis. This article states the relation between the two: the null cone of the sector is the union of the null sets of the layers, one light line-pair per axis, and the causal order of the sector is not a layer object but a cone object.

**Question.** How does the null cone of the material sector decompose over the axes, what does causality look like on a single layer, and what of the causal order is lost in the decomposition?

**Answer.** The future null cone minus the origin is the disjoint union over the axis family $\mathbb{RP}^{2}$ of the two future rays of the layer at that axis, $i\tilde\Pi_{\mathrm{id},\pm\pm}$; each layer carries a 1+1 causal structure of its own — the light lines, the two time-like quarters, the two space-like waists — and the causal order of the sector, the cone order $(q_t>0,\ N\ge0)$, is recovered from the layer only by taking the union over the axes. The layer is a slice; the cone is the family.

## The Null Cone and the Family of Layers

**Conventions.** An element of $\mathbb B_\Phi$ is $iq_te_t+\vec w$ with $q_t\in\mathbb R$, $\vec w\in\mathbb R^{3}$ and $N=-q_t^{2}+|\vec w|^{2}$, of inertia $(3,1)$. The plane $\mathcal M_{\vec u_{\mathrm r}}=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$ is the layer at the declared axis $\vec u_{\mathrm r}$; its future rays are $i\tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12(ie_t\mp\vec u_{\mathrm r})$.

**Theorem (the cone is the union of the layers' null sets).** Let $\mathcal N_\Phi^{+}=\{X\in\mathbb B_\Phi:\ N(X)=0,\ q_t(X)>0\}$ be the future null cone minus the origin. Then
$$
\mathcal N_\Phi^{+}
=\bigcup_{\vec u_{\mathrm r}\in\mathbb{RP}^{2}}
\bigl(\mathcal M_{\vec u_{\mathrm r}}\cap\mathcal N_\Phi^{+}\bigr),
$$
and the union is disjoint over the axes: the two future rays of the layer at $\vec u_{\mathrm r}$ are the pair of rays $a(ie_t\mp\vec u_{\mathrm r})$, $a>0$, and a future null element lies in exactly one layer.
*Proof.* A future null element is $X=|\vec w|\,ie_t+\vec w$ with $\vec w\neq0$, $q_t=|\vec w|$. Set $a=|\vec w|>0$ and $\vec u_{\mathrm r}=-\vec w/|\vec w|$; then $X=a(ie_t-\vec u_{\mathrm r})=2a\,i\tilde\Pi_{\mathrm{id},++}\in\mathcal M_{\vec u_{\mathrm r}}$. Conversely an element of a layer with $N=0$ and $q_t>0$ is $a(ie_t\mp\vec u_{\mathrm r})$, $a>0$, hence $|\vec w|=a$ is null and future. If $X$ lies in two layers, then $\vec u$ and $\vec v$ are both $\pm\vec w/|\vec w|$, so the axes agree; and the two rays of one layer meet only at $0$.

**Corollary (one ray per axis, two signs).** Each projective axis carries exactly two future null rays, $a(ie_t-\vec u_{\mathrm r})$ and $a(ie_t+\vec u_{\mathrm r})$, $a>0$, which are the two future rays of the layer; the cone minus the origin is a two-to-one cover of the projective plane by rays.
*Proof.* The two rays are the two future null elements of the plane in the layer, by the theorem on the null set of the layer; the axis $\vec u_{\mathrm r}$ and $-\vec u_{\mathrm r}$ define the same layer and the same two rays.

## The Causal Structure on One Layer

**Definition.** On $\mathcal M_{\vec u_{\mathrm r}}$ the **causal order** is
$$
X\preceq Y \iff Y-X\in\mathcal M_{\vec u_{\mathrm r}},\quad q_t(Y-X)>0,\quad N(Y-X)\ge0,
$$
the time-like future order of the 1+1 plane $t=a$, $x=b$ with $N=-t^{2}+x^{2}$.

**Proposition (the three regions of the layer).** With $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$: $N>0$ on $|b|>|a|$ (space-like), $N<0$ on $|b|<|a|$ (time-like), $N=0$ on $|b|=|a|$ (light-like), each of the first two in two components, the time-like ones distinguished by the sign of $a$.
*Proof.* $N=-a^{2}+b^{2}$, by the theorem on the two predicates; the sign of $a$ selects time orientation.

**Remark (the order is a cone order and not a linear one).** The time-like future set of the layer is the cone $\{a>0,\ |b|<a\}$; it is convex and pointed, and the induced order is a partial order, as on any Minkowski plane.

## What the Decomposition Loses

- **The causal order of the sector is not the union of the orders of the layers.** The cone order on $\mathbb B_\Phi$ compares any two elements; a layer's order compares only elements of that layer. The union of the layers' orders misses every pair of elements that lie in different layers, and the sector's order is strictly finer than the union.
- **The time-like region of a layer is a two-dimensional slice of the sector's time-like region.** The sector's time-like cone is the set $|q_t|>|\vec w|$, of dimension four; the layer meets it in the two quarters $|a|>|b|$, and the union over the axes of those quarters is the whole sector cone, the imaginary scalar line being the part that lies in every layer.
- **No axis is selected.** The decomposition runs over $\mathbb{RP}^{2}$; the cone does not prefer a direction, and the stabiliser of a direction is the subgroup that fixes the axis, not the cone.
- **No rotation mixes the layers.** The unitary group acts on the axes through the rotations of the sphere and carries the family to itself; the Lorentz action on $\mathbb B_\Phi$ is not a rotation of the axis alone but acts on the four-vector, and its effect on a layer is the pair of maps computed in [The Material Layer Read as a Minkowski Plane](the-material-layer-read-as-a-minkowski-plane-the-interval-the-rays-and-the-group.html).

## What the Layer Adds to the Cone

- **A canonical pair of light rays from one datum.** The projective axis and the pair of null rays are the same datum in two stores; the cone alone carries no distinguished axis, and a layer is a choice of one.
- **A rank-two abelian subalgebra through the chosen ray.** Each layer is the Cartan subalgebra of $\mathbb B_\Phi\cong\mathfrak u(2)$ at the axis; the cone meets the family of Cartan subalgebras in its own null rays ([The Material Layer at a Declared Axis](../articles_maths/the-material-layer-at-a-declared-axis-the-plane-the-two-rays-and-the-cartan-subalgebra.html)).
- **A 1+1 group at the axis.** The induced group of the layer is the orthochronous part of $O(1,1)$ — the boosts and the space reflection — two components, not the four of the full group; the missing time reversal is the content of that reading.

## Summary

- $\mathbb B_\Phi$ is Minkowski space of signature $(3,1)$ with $N=-q_t^{2}+|\vec w|^{2}$; its future null cone minus the origin is the disjoint union over the axis family $\mathbb{RP}^{2}$ of the two future rays of the layer at each axis.
- Each layer carries the 1+1 causal structure of its plane: the two light lines, the time-like quarters, the space-like waists; a future null element lies in exactly one layer.
- The causal order of the sector is a cone order and is strictly finer than the union of the layer orders; the layers are slices, the cone is the family.
- The layer adds to the cone: a canonical pair of rays from one axis, a Cartan subalgebra through the ray, and the orthochronous $O(1,1)$ at the axis.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb B_\Phi$ | the material sector; $iq_te_t+\vec w$, $N=-q_t^{2}+|\vec w|^{2}$ |
| $\mathcal N_\Phi^{+}$ | the future null cone minus the origin, $q_t>0$, $N=0$ |
| $\mathcal M_{\vec u_{\mathrm r}}$ | the layer $\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$; $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ |
| $\tilde\Pi_{\mathrm{id},\pm\pm}$ | the projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$; $i\tilde\Pi_{\mathrm{id},\pm\pm}$ the future rays |
| $\preceq$ | the causal order on a layer |

## Further Reading

- [The Material Layer Read as a Minkowski Plane: The Interval, the Rays and the Group](the-material-layer-read-as-a-minkowski-plane-the-interval-the-rays-and-the-group.html), the 1+1 structure and the induced group of one layer.
- [The Material Layer at a Declared Axis: The Plane, the Two Rays and the Cartan Subalgebra](../articles_maths/the-material-layer-at-a-declared-axis-the-plane-the-two-rays-and-the-cartan-subalgebra.html), the layer and its rays.
- [One Axis in the Two Sectors: The Projectors and the Null Rays](../articles_maths/one-axis-in-the-two-sectors-projectors-and-null-rays.html), the two readings of the axis.
- [The Strata on the Material Layer at a Declared Axis: The Four Cells in the Plane](../articles_maths/the-strata-on-the-material-layer-at-a-declared-axis-the-four-cells-in-the-plane.html), the sign pattern of $N$ in the plane.
- [The Reduced Material Theory on Biquaternions: A Declared Axis and Its Material Layer](../articles_maths/the-reduced-material-theory-on-biquaternions-a-declared-axis-and-its-material-layer.html), the maths section lead.
