# __The Complex Structure $J$ of the Biquaternion Carrier__

## Introduction

The complex structure of the biquaternion carrier is the operator
$$
J(\tilde Q)=i\tilde Q
$$
given by multiplication by the scalar imaginary. This article defines $J$, computes its matrix on the real basis, states the criterion separating complex-linear from complex-antilinear real maps, and distinguishes the realification $\mathbb{R}^{8}$ from the real form fixed by coefficient conjugation.

The carrier and its element are *The Complex Four-Dimensional Space of the Biquaternion Carrier*; the four involutions are *The Four Conjugations of the Biquaternion Carrier*; the real reading of the forms is *The Realification of the Biquaternion Carrier*. The fuller C4 treatment is *The Complex Structure $J$*. In compact sums $e_\mu$ denotes $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$.

**No product is used in this article.** The operator $J$ is linear and acts on the carrier alone.

## The Operator $J$

**Definition.** For every element $\tilde Q$ of the carrier, $J(\tilde Q)=i\tilde Q$.

**Proposition (properties).** The map $J$ is $\mathbb{C}$-linear and $\mathbb{R}$-linear, satisfies $J^{2}=-I$, and is multiplication by the scalar imaginary $i$.

*Proof.* The map is multiplication by the scalar $i$, so it commutes with every complex scalar: $J(\lambda\tilde Q)=i\lambda\tilde Q=\lambda i\tilde Q=\lambda J(\tilde Q)$. Hence it is $\mathbb{C}$-linear, and in particular $\mathbb{R}$-linear, and $J^{2}(\tilde Q)=i^{2}\tilde Q=-\tilde Q$.

**In complex coordinates.** $J$ multiplies each complex coefficient by $i$:
$$
J(Q_t,Q_x,Q_y,Q_z)=(iQ_t,iQ_x,iQ_y,iQ_z).
$$

**In real coordinates.** Writing $Q_\mu=q_\mu+iq'_\mu$, the operator acts on each pair by
$$
J:(q_\mu,q'_\mu)\longmapsto(-q'_\mu,q_\mu).
$$
In the real basis
$$
e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z
$$
the matrix of $J$ is block diagonal with four copies of the rotation block $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ (after grouping each pair $(e_\mu,ie_\mu)$).

**The complex structure.** An operator with $J^{2}=-I$ is a complex structure on the real space. The carrier carries the one $J$ defined by its scalar imaginary, and the complex scalars are recovered from it: $\lambda=a+ib$ acts as $aI+bJ$.

## Linear and Antilinear Maps

**Definition.** Let $T$ be an $\mathbb{R}$-linear endomorphism of the carrier. It is **$\mathbb{C}$-linear** if $T(\lambda\tilde Q)=\lambda T(\tilde Q)$ for all $\lambda\in\mathbb{C}$ and $\tilde Q$, and **$\mathbb{C}$-antilinear** if $T(\lambda\tilde Q)=\bar\lambda T(\tilde Q)$.

**Theorem (commutation with $J$).** An $\mathbb{R}$-linear $T$ is $\mathbb{C}$-linear if and only if $TJ=JT$, and $\mathbb{C}$-antilinear if and only if $TJ=-JT$.

*Proof.* An $\mathbb{R}$-linear $T$ is $\mathbb{C}$-linear exactly when $T(i\tilde Q)=iT(\tilde Q)$ for every $\tilde Q$, which is $TJ=JT$. It is antilinear exactly when $T(i\tilde Q)=-iT(\tilde Q)$, which is $TJ=-JT$, since the two sides agree on real scalars already.

**The decomposition.** Every real-linear endomorphism splits uniquely as
$$
T=T_{+}+T_{-},\qquad
T_{+}=\tfrac12(T-JTJ),\qquad
T_{-}=\tfrac12(T+JTJ),
$$
with $T_{+}$ complex-linear and $T_{-}$ complex-antilinear. The two summands have real dimensions $32$ each, and the real endomorphism algebra has real dimension $64$.

**The antilinear form.** Every antilinear $T$ is $T=A\circ\bar{\cdot}$ with $A$ complex-linear and $\bar{\cdot}$ the coefficient conjugation. An operator $S\circ J$ with $S$ complex-linear is complex-linear, not antilinear.

## The Real Reading and the Real Form

**The realification.** Read over $\mathbb{R}$, the carrier is $\mathbb{C}^{4}_{\mathbb{R}}\cong\mathbb{R}^{8}$, with the real basis $e_\mu,ie_\mu$ and the eight real coordinates $q_\mu,q'_\mu$. In this reading the complex scalars are not part of the data; the operator $J$ is retained, a real-linear operator with $J^{2}=-I$. Complex-linear maps are the real maps commuting with $J$; complex-antilinear maps are those anticommuting with it.

**The real form.** The real span
$$
V_{\mathbb{R}}=\mathbb{R}e_t\oplus\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z
$$
has real dimension $4$, and its complexification is the carrier. It is the fixed space of the coefficient conjugation $\bar{\cdot}$; it contains no $ie_\mu$ for $e_\mu$ in it. **The realification $\mathbb{R}^{8}$ is bigger than the real form $V_{\mathbb{R}}$**: the first is the carrier read over $\mathbb{R}$ with $J$ retained, the second is the fixed space of an antilinear involution.

## Summary

- $J(\tilde Q)=i\tilde Q$ is $\mathbb{C}$-linear and $\mathbb{R}$-linear, satisfies $J^{2}=-I$, and acts on each pair $(q_\mu,q'_\mu)$ by $(-q'_\mu,q_\mu)$.
- A real-linear map is $\mathbb{C}$-linear if and only if it commutes with $J$, and $\mathbb{C}$-antilinear if and only if it anticommutes with $J$.
- Every real-linear map splits uniquely as $T=T_{+}+T_{-}$ with $T_{\pm}=\tfrac12(T\mp JTJ)$.
- The realification $\mathbb{R}^{8}$ retains $J$; the real form $V_{\mathbb{R}}\cong\mathbb{R}^{4}$ is the fixed space of coefficient conjugation and is distinct from it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $J(\tilde Q)=i\tilde Q$ | the complex structure, multiplication by the scalar imaginary |
| $TJ=JT$ | the condition for an $\mathbb{R}$-linear $T$ to be $\mathbb{C}$-linear |
| $TJ=-JT$ | the condition for an $\mathbb{R}$-linear $T$ to be $\mathbb{C}$-antilinear |
| $T_{\pm}=\tfrac12(T\mp JTJ)$ | the linear and antilinear parts of a real-linear map |
| $\bar{\cdot}$ | the coefficient conjugation |
| $V_{\mathbb{R}}$ | the real form fixed by $\bar{\cdot}$ |

Conventions follow *Algebra and Element Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space of the Biquaternion Carrier](the-complex-four-dimensional-space-of-the-biquaternion-carrier.html), for the carrier and its element.
- [The Four Conjugations of the Biquaternion Carrier](the-four-conjugations-of-the-biquaternion-carrier.html), for the four involutions.
- [The Realification of the Biquaternion Carrier](the-realification-of-the-biquaternion-carrier.html), for the real and imaginary parts of the forms.
- [The Complex Structure $J$](the-complex-structure-j.html), for the fuller C4 treatment.
