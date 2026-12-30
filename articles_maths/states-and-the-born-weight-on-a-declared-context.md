# __States and the Born Weight on a Declared Context__

## Introduction

A state of $\mathbb{B}$ and a declared axis give two numbers. This article defines them, proves that they are the coordinates of the state in the Peirce basis, proves that the states lying in the declared context itself form a segment, and proves that the map from the state to its two numbers forgets the transverse component of the Bloch vector.

**Question.** What does a declared axis read off a state, what are the objects that read it, and what does the reading lose?

**Answer.** The weight of the member $\varsigma$ is $p_\varsigma=\tau(\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\tilde\rho)=\tfrac12(1+\varsigma\,\vec u_{\mathrm r}\cdot\vec s)$; the two weights sum to one and lie in $[0,1]$; the states whose Bloch vector is parallel to the axis form the segment $p\tilde\Pi_{\mathrm{id},++}+(1-p)\tilde\Pi_{\mathrm{id},--}$, $p\in[0,1]$; and the map $\vec s\mapsto\vec u_{\mathrm r}\cdot\vec s$ forgets the component of $\vec s$ in the transverse plane.

## The Weight

**Definition.** For a state $\tilde\rho$ and a declared axis $\vec u_{\mathrm r}$, the **weight** of the member $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ is
$$
p_\varsigma:=p_{\varsigma\varsigma}:=\tau\bigl(\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\tilde\rho\bigr)=\tfrac12\bigl(1+\varsigma\,\vec u_{\mathrm r}\cdot\vec s\bigr),\qquad \varsigma\in\{+,-\}.
$$

**Theorem (the weights in terms of the Bloch vector).** With $\tilde\rho=\tfrac12(e_t+i\vec s)$ and $S=i\vec u_{\mathrm r}$,
$$
p_+=\tfrac12\bigl(1+\vec u_{\mathrm r}\cdot\vec s\bigr),\qquad p_-=\tfrac12\bigl(1-\vec u_{\mathrm r}\cdot\vec s\bigr),
$$
and $p_++p_-=1$, $0\le p_\pm\le1$.
*Proof.* Expand the product: $(e_t+i\vec u_{\mathrm r})(e_t+i\vec s)=e_t+i\vec s+i\vec u_{\mathrm r}-\vec u_{\mathrm r}\vec s$, and $\mathrm{Sc}(\vec u_{\mathrm r}\vec s)=-\vec u_{\mathrm r}\cdot\vec s$ by the scalar part of a vector product. Hence $\mathrm{Sc}\bigl(\tfrac12(e_t+S)\tilde\rho\bigr)=\tfrac14(1+\vec u_{\mathrm r}\cdot\vec s)$ and $\tau=2\,\mathrm{Sc}$ gives the first display; the second is the same with $S$ replaced by $-S$. The sum is one by direct addition; the bounds are $|\vec u_{\mathrm r}\cdot\vec s|\le|\vec s|\le1$, which is the Bloch ball of [The Biquaternion Algebra and Its Involution](the-biquaternion-algebra-and-its-involution-conventions-for-the-reduced-theory.html).

**Theorem (the weights are the Peirce coordinates of the state).** For a state $\tilde\rho$,
$$
\tilde\rho=p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--}
+\bigl(\text{an element of }A_{+-}\bigr)+\bigl(\text{an element of }A_{-+}\bigr),
$$
and the two coefficients of the diagonal terms are exactly the weights.
*Proof.* Expand $\tilde\rho$ in the four corners by [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html); the diagonal pieces lie in the lines $\mathbb{C}\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$, so $\tilde\rho=\alpha_+\tilde\Pi_{\mathrm{id},++}+\alpha_-\tilde\Pi_{\mathrm{id},--}+\tilde\rho_{+-}+\tilde\rho_{-+}$. Multiply by $\tilde\Pi_{\mathrm{id},++}$ on both sides: $\tilde\Pi_{\mathrm{id},++}\tilde\rho\tilde\Pi_{\mathrm{id},++}=\alpha_+\tilde\Pi_{\mathrm{id},++}$ because the mixed pieces are killed by the projector on one side. Take $\tau$: $\tau(\tilde\Pi_{\mathrm{id},++}\tilde\rho)=\alpha_+\tau(\tilde\Pi_{\mathrm{id},++})=\alpha_+$, using the cyclicity of the trace and $\tau(\tilde\Pi_{\mathrm{id},++})=1$.

**The reading.** The weight is a number computed from the state by the product of a projector and the state, through the trace. It is an identity of the algebra; no rule of measurement is assumed here, and none is used.

## The State Set of the Declared Context

**Definition.** A state **lies in** the declared context when $\tilde\rho\in\mathbb{A}_{\vec u_{\mathrm r}}$.

**Theorem (the segment).** Let $\tilde\rho$ be a state. Then $\tilde\rho\in\mathbb{A}_{\vec u_{\mathrm r}}$ exactly when $\vec s=s\,\vec u_{\mathrm r}$ for a real $s$ with $|s|\le1$, and the expansion is
$$
\tilde\rho=\tfrac12(e_t+i s\vec u_{\mathrm r})=p\tilde\Pi_{\mathrm{id},++}+(1-p)\tilde\Pi_{\mathrm{id},--},\qquad p=\tfrac12(1+s)\in[0,1],
$$
with $p_+ = p$ and $p_-=1-p$. The states of the context are therefore a closed segment of real dimension one, with the two projectors as its endpoints and the maximally mixed state $\tfrac12 e_t$ at its midpoint.
*Proof.* $\tilde\rho\in\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u_{\mathrm r})$ reads, in the Bloch form $\tfrac12 e_t+\tfrac12 i\vec s$, as $\vec s$ parallel to $\vec u_{\mathrm r}$. The bound $|s|\le1$ is the Bloch ball. The expansion in the idempotents is [The Reduced Biquaternion Algebra](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html) read in the copy, and the coefficients are the weights by the preceding theorem.

**Corollary (the determinant is the product of the weights).** For a state of the context, $\det\tilde\rho=p_+p_-=\tfrac14(1-s^{2})$, vanishing exactly at the two endpoints.
*Proof.* $\det\tfrac12(e_t+s\vec u_{\mathrm r})=\tfrac14(1-s^{2})$ by the determinant of [The Biquaternion Algebra and Its Involution](the-biquaternion-algebra-and-its-involution-conventions-for-the-reduced-theory.html), and $p_+p_-=\tfrac14(1-s^{2})$ by the weights.

**Corollary (the purity).** For every state, $\tau(\tilde\rho^{2})=\tfrac12(1+|\vec s|^{2})$, and the state is pure exactly when $|\vec s|=1$. On the context the purity is $\tfrac12(1+s^{2})=p^{2}+(1-p)^{2}$.
*Proof.* $\tilde\rho^{2}=\tfrac14(e_t+2i\vec s-\vec s^{2})$ with $-\vec s^{2}=|\vec s|^{2}e_t$, so $\mathrm{Sc}\tilde\rho^{2}=\tfrac14(1+|\vec s|^{2})$ and $\tau=2\,\mathrm{Sc}$. On the context $|\vec s|=|s|$ and $p^{2}+(1-p)^{2}=\tfrac12(1+s^{2})$.

## What the Reading Forgets

**Theorem (the fibre of the weight map).** Let two states have Bloch vectors $\vec s,\vec s'$. They have the same weights at the axis exactly when $\vec u_{\mathrm r}\cdot\vec s=\vec u_{\mathrm r}\cdot\vec s'$. The map
$$
\vec s\longmapsto \vec u_{\mathrm r}\cdot\vec s
$$
is linear, its kernel is the plane $\vec u_{\mathrm r}^{\perp}$, and its image on the Bloch ball is the interval $[-1,1]$.
*Proof.* The weights are the two affine functions of the theorem on them; equality of both is equality of the scalar product. The scalar product with a unit vector is a linear functional of rank one with the orthogonal plane as kernel; on the ball its image is the interval by Cauchy–Schwarz and by $\vec s=t\vec u_{\mathrm r}$.

**The reading keeps.** The two weights are the coordinates of the orthogonal projection of $\vec s$ onto the axis; they determine the state's diagonal in the Peirce basis and nothing else. In particular they determine the state's purity on the context but not off it: two states of different purity, one pure and one mixed, have the same weights whenever their projections agree.

**The reading does not keep.** The component of $\vec s$ in the plane orthogonal to the axis, its modulus and its direction, is invisible to the two weights. That component is the off-diagonal part of the state in the Peirce basis, and it is the object the next article's projection deletes.

**Two axes.** For two axes $\vec u_{\mathrm r},\vec v_{\mathrm r}$ the two weight pairs are the two scalar products $\vec u_{\mathrm r}\cdot\vec s$ and $\vec v_{\mathrm r}\cdot\vec s$; they agree in general with no relation to one another because the scalar products with two non-parallel vectors are two independent functionals. The projective content of the pair of axes is the non-commutativity of the two pairs of projectors, stated in [The Diagonal Projection](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html).

## The Weights as Coordinates of the Reduced Layer

Under the isomorphism $\phi$ of [The Centraliser of a Hermitian Root](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html), a state of the context is the reduced element
$$
\phi^{-1}(\tilde\rho)=p_+\Pi_{\mathrm{id},++}+p_-\Pi_{\mathrm{id},--},
$$
that is, an element of $\mathbb{B}_{\mathrm{red}}$ whose two idempotent coordinates are the two weights, $Q_+=p_+$ and $Q_-=p_-$. The state condition is $p_\pm\ge0$ and $p_++p_-=1$: the segment is the intersection of the positive orthant $\mathbb{R}_+^{2}$ in idempotent coordinates with the affine line $Q_++Q_-=1$. This is the state set of the reduced layer as the section uses it; it is not the coordinatewise cone $\mathcal{C}_+$ of [The Reduced Biquaternion Algebra](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html), which is the four-dimensional orthant in the real basis.

## Summary

- The weight is $p_\varsigma=\tau(\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\tilde\rho)=\tfrac12(1+\varsigma\vec u_{\mathrm r}\cdot\vec s)$; $p_++p_-=1$ and $0\le p_\pm\le1$.
- The weights are the diagonal Peirce coordinates of the state: $\tilde\rho=p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--}+$ mixed terms.
- The states inside the declared context are the segment $\tfrac12(e_t+i s\vec u_{\mathrm r})$, $|s|\le1$; the weights are $p=\tfrac12(1+s)$ and $1-p$.
- On the context $\det\tilde\rho=p_+p_-$ and the purity is $p^{2}+(1-p)^{2}$.
- The weight map is the orthogonal projection of the Bloch vector onto the axis; it forgets the transverse component.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec u_{\mathrm r}$ | the declared axis |
| $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ | the projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ |
| $p_\varsigma$ | the weight $\tau(\tilde\Pi_{\mathrm{id},\varsigma\varsigma}\tilde\rho)=\tfrac12(1+\varsigma\vec u_{\mathrm r}\cdot\vec s)$ |
| $\tilde\rho=\tfrac12(e_t+i\vec s)$ | a state, $\vec s$ the Bloch vector |
| $p\tilde\Pi_{\mathrm{id},++}+(1-p)\tilde\Pi_{\mathrm{id},--}$ | the segment of the context |
| $\tau(\tilde\rho^{2})=\tfrac12(1+|\vec s|^{2})$ | the purity |

## Further Reading

- [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html), the same state slice in the general biquaternion theory.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html), for the sector and its strata.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html), where the weight appears as the probability of an effect.
- [The Reduced Biquaternion Algebra: A Commutative Two-Dimensional Layer](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html), for the idempotent coordinates of the copy.
- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
