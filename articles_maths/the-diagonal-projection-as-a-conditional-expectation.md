# __The Diagonal Projection as a Conditional Expectation__

## Introduction

A chosen Peirce family gives more than a decomposition of the algebra: it gives a canonical map that deletes the off-diagonal corners and keeps the record on the diagonal. For a family $\{P_k\}$ the map is
$$
E_P(a):=\sum_k P_k a P_k,
$$
the **diagonal projection**. This article proves that $E_P$ is a unital, idempotent, trace-preserving completely positive map onto the reduced layer $D_P=\bigoplus_kP_kAP_k$, that it is a conditional expectation in the $D_P$-bimodule sense, and that on states it keeps the weights $\tau(P_k\rho)$ and deletes the coherence between the corners.

**Question.** What does $E_P$ do to an algebra element and to a state, what is its image and kernel, and which quantities does it preserve or decrease?

**Answer.** $E_P$ is the trace-preserving conditional expectation onto the diagonal $D_P$ along the off-diagonal sum $K_P=\bigoplus_{k\ne l}P_kAP_l$. It fixes $D_P$ pointwise, is a $D_P$-bimodule map, has the Kraus form $\sum_k\operatorname{Ad}(P_k)$, and its Kraus rank in the simple case is the number of projections. On a state $\rho$ it sends $\rho$ to $\sum_kP_k\rho P_k$, whose $k$-th weight is $p_k=\tau(P_k\rho)=\tau(P_k\rho P_k)$; the weights are preserved and the off-diagonal part is discarded. The map increases entropy and decreases purity, with equality exactly on the diagonal subalgebra.

## The Map and Its Image

**Definition.** For a complete orthogonal family $\{P_k\}$ in $A$, the **diagonal projection** is the linear map
$$
E_P:A\to A,\qquad E_P(a)=\sum_k P_k a P_k.
$$

**Theorem (the corner form).** $E_P$ is the projection of $A$ onto $D_P$ along $K_P$:
$$
A=D_P\oplus K_P,\qquad
D_P=\bigoplus_kP_kAP_k,\qquad
K_P=\bigoplus_{k\ne l}P_kAP_l,
$$
and $E_P(d+\kappa)=d$ for $d\in D_P$, $\kappa\in K_P$.

*Proof.* By the Peirce decomposition of article 2, every $a$ is uniquely $a=\sum_{k,l}P_kaP_l=d+\kappa$ with $d=\sum_kP_kaP_k\in D_P$ and $\kappa=\sum_{k\ne l}P_kaP_l\in K_P$. The definition gives $E_P(a)=d$, and on $d\in D_P$ each $P_kdP_k=P_kd=d_k$ sums to $d$. ∎

**Proposition (the algebraic properties).** $E_P$ is linear, $*$-preserving, unital and idempotent:
$$
E_P(a^{*})=E_P(a)^{*},\qquad E_P(1)=1,\qquad E_P^{2}=E_P.
$$
It is a $D_P$-bimodule map:
$$
E_P(d_1ad_2)=d_1E_P(a)d_2\qquad(d_1,d_2\in D_P).
$$

*Proof.* Linearity and $*$-preservation are immediate from the definition and $P_k^{*}=P_k$. Unitality is $E_P(1)=\sum_kP_k=1$. Idempotence is $E_P^2=E_P$ by the corner form. For $d_1,d_2\in D_P$, write $d_1=\sum_kd_{1,k}$ with $d_{1,k}\in P_kAP_k$ and similarly $d_2$; then $d_{1,k}$ commutes with $P_k$ and $d_{2,k}$ commutes with $P_k$, so
$$
E_P(d_1ad_2)=\sum_kP_kd_1ad_2P_k=\sum_kd_{1,k}P_kaP_kd_{2,k}=d_1E_P(a)d_2.
$$
∎

**Proposition (complete positivity and trace preservation).** $E_P$ is completely positive with the Kraus representation
$$
E_P(a)=\sum_kP_kaP_k=\sum_kP_kaP_k^{*},
$$
and it preserves the trace:
$$
\tau(E_P(a))=\tau(a).
$$

*Proof.* Each summand $a\mapsto P_kaP_k$ is of the form $a\mapsto K aK^{*}$ with $K=P_k$, hence completely positive; a sum of completely positive maps is completely positive. For the trace, cyclicity of $\tau$ and $P_k^{2}=P_k$ give
$$
\tau(P_kaP_k)=\tau(P_k^{2}a)=\tau(P_ka),
$$
so $\tau(E_P(a))=\sum_k\tau(P_ka)=\tau((\sum_kP_k)a)=\tau(a)$. ∎

**Conditional expectation.** A unital idempotent completely positive map onto a $*$-subalgebra that fixes it pointwise, here also a $D_P$-bimodule map, is a **conditional expectation** onto $D_P$; this is the finite-dimensional instance of the conditional expectation of [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html). Thus $E_P$ is the conditional expectation onto the reduced layer attached to the family.

**Kraus rank.** In the simple case $A=M_n(\mathbb C)$ all $P_k$ are nonzero and pairwise orthogonal in the Hilbert–Schmidt inner product, so the Kraus operators $P_k$ are linearly independent and the Choi rank is $m$. In a direct sum of blocks the Kraus operators are the nonzero block components $P_{k,i}$, and the Choi rank is the number of these components.

## The Kernel and the Deleted Part

**The kernel.** By the corner form,
$$
\ker E_P=K_P=\bigoplus_{k\ne l}P_kAP_l.
$$
This is the sum of the off-diagonal corners. It is a $D_P$-bimodule, but it is not a two-sided ideal of $A$ in general: multiplying an element of $P_kAP_l$ by an element of $P_lAP_k$ gives an element of the diagonal corner $P_kAP_k$. The decomposition $A=D_P\oplus K_P$ is therefore a decomposition of $D_P$-bimodules, not a direct-product decomposition of algebras.

**What is kept.** $D_P$ is the fixed part: $E_P(d)=d$ for $d\in D_P$. In the rank-one matrix case $D_P\cong\mathbb C^n$ is the algebra of functions on the $n$ chosen values, and $K_P$ is the space of transitions between values.

**The projection is canonical once the family is chosen.** $E_P$ depends on $\{P_k\}$ and not only on $A$. It is the map singled out by the family; another family gives another conditional expectation.

## The Action on States

**Definition.** For a state $\rho\in\mathcal S(A)$ the **weights of the family** are
$$
p_k:=\tau(P_k\rho)=\tau(P_k\rho P_k),\qquad k=1,\dots,m.
$$
The equality of the two forms is cyclicity of $\tau$ and $P_k^{2}=P_k$.

**Theorem (the weights and the diagonal state).** For a state $\rho$:
1. $p_k\ge0$ and $\sum_k p_k=1$;
2. $E_P(\rho)=\sum_k P_k\rho P_k$ is a state;
3. $\tau(P_kE_P(\rho))=p_k$ for every $k$;
4. if $p_k>0$, the element $\rho_k:=P_k\rho P_k/p_k$ is a state supported in the corner $P_kAP_k$ with $\tau(\rho_k)=1$, and
$$
E_P(\rho)=\sum_{k:\,p_k>0}p_k\,\rho_k .
$$

*Proof.* Positivity of $\tau(P_k\rho P_k)=\tau(\rho^{1/2}P_k\rho^{1/2})$ gives $p_k\ge0$; the sum is $\tau((\sum_kP_k)\rho)=\tau(\rho)=1$. Complete positivity of $E_P$ makes $E_P(\rho)$ positive, and trace preservation gives $\tau(E_P(\rho))=1$, so it is a state. For the weights, $P_kE_P(\rho)P_k=P_k\rho P_k$ and $\tau(P_kE_P(\rho))=\tau(P_kE_P(\rho)P_k)=p_k$. The corner state $\rho_k$ is positive, lies in $P_kAP_k$, and has trace $\tau(P_k\rho P_k)/p_k=1$. The last display is the definition of $E_P(\rho)$. ∎

**The measurement reading.** The family $\{P_k\}$ is a sharp POVM: the $p_k=\tau(\rho P_k)$ are its Born weights, as in [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html). The map $E_P$ is the pinching channel of [Channels](channels-completely-positive-maps-kraus-choi-and-stinespring.html): it is the conditional expectation onto the diagonal subalgebra of the measurement.

**What is deleted.** For $a\in A$ the off-diagonal part $\kappa=a-E_P(a)$ is lost. On a state, the off-diagonal Peirce coordinates are the coherences between the values of the family; $E_P$ sets them to zero. The map is many-to-one: many states have the same weights and there is no inverse from $D_P$ to $A$.

## Entropy and Purity

**Theorem (entropy increases).** For every state $\rho$,
$$
S(E_P(\rho))\ge S(\rho),
$$
where $S$ is the von Neumann entropy of [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). Equivalently, the relative entropy never increases under $E_P$.

*Proof.* $E_P$ is a unital channel; the data-processing inequality for a unital channel gives $S(E_P(\rho))\ge S(\rho)$ (the monotonicity statement of [Channels](channels-completely-positive-maps-kraus-choi-and-stinespring.html)). ∎

**Theorem (purity decreases).** For every state $\rho$,
$$
\tau(E_P(\rho)^{2})\le\tau(\rho^{2}),
$$
with equality if and only if $\rho\in D_P$.

*Proof.* Write $\rho=\sum_{k,l}\rho_{kl}$ with $\rho_{kl}=P_k\rho P_l$. Since $\rho^{*}=\rho$, $\rho_{lk}=\rho_{kl}^{*}$. Then
$$
\tau(\rho^{2})=\sum_{k,l}\tau(\rho_{kl}\rho_{lk})
=\sum_k\tau(\rho_{kk}^{2})+\sum_{k\ne l}\tau(\rho_{kl}\rho_{lk}),
$$
while
$$
\tau(E_P(\rho)^{2})=\sum_k\tau(\rho_{kk}^{2}).
$$
For $k\ne l$, $\rho_{kl}\rho_{lk}=\rho_{kl}\rho_{kl}^{*}$, and $\tau(\rho_{kl}\rho_{kl}^{*})\ge0$ because $\tau(aa^{*})>0$ for $a\ne0$ in a finite-dimensional $\mathrm{C}^{*}$-algebra with a faithful positive trace. Hence the difference is a sum of nonnegative terms and is zero exactly when every off-diagonal block $\rho_{kl}$ ($k\ne l$) vanishes, that is, when $\rho\in D_P$. ∎

**The diagonal states are fixed.** If $\rho\in D_P$ then $E_P(\rho)=\rho$; the conditional expectation is the identity on the record layer.

## What This Article Does Not Claim

- It does not claim that $E_P$ is a two-sided ideal projection; its kernel is a bimodule, not an ideal in general.
- It does not claim that the diagonal layer is commutative; commutativity is the rank-one condition of article 2.
- It does not claim that the weights determine a state in $A$; they determine only its diagonal projection.
- It does not claim a physical collapse, a measurement postulate, a time or a dynamics. The map is a conditional expectation of a finite-dimensional algebra.

## Summary

- For a chosen Peirce family $\{P_k\}$, the diagonal projection is $E_P(a)=\sum_kP_kaP_k$.
- $E_P$ is the projection onto $D_P=\bigoplus_kP_kAP_k$ along $K_P=\bigoplus_{k\ne l}P_kAP_l$; it is linear, $*$-preserving, unital, idempotent, completely positive, trace preserving, and a $D_P$-bimodule map.
- $E_P$ is a conditional expectation onto the reduced layer; in the simple case its Kraus rank is the number of projections.
- On a state $\rho$, $E_P(\rho)$ is the state with the same weights $p_k=\tau(P_k\rho)$ and zero off-diagonal corners.
- $E_P$ increases entropy and decreases purity; equality in purity holds exactly on $D_P$.
- The map is canonical only after the family is chosen; another family gives another conditional expectation.

## Summary of Notation

| symbol | meaning |
|---|---|
| $P_k$ | member of the chosen complete orthogonal family |
| $E_P(a)=\sum_kP_kaP_k$ | the diagonal projection, conditional expectation |
| $D_P=\bigoplus_kP_kAP_k$ | the reduced layer, the image of $E_P$ |
| $K_P=\bigoplus_{k\ne l}P_kAP_l$ | the kernel, the off-diagonal part |
| $\rho_{kl}=P_k\rho P_l$ | the Peirce block of a state |
| $p_k=\tau(P_k\rho)$ | the weight of the $k$-th projection |
| $\rho_k=P_k\rho P_k/p_k$ | the state in the corner when $p_k>0$ |
| $S(\rho)$ | the von Neumann entropy |
| $\tau(\rho^{2})$ | the purity |

## Further Reading

- [The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html). The lead of the subcategory.
- [The Peirce Decomposition of a Finite-Dimensional C*-Algebra](the-peirce-decomposition-of-a-finite-dimensional-c-star-algebra.html). The corners and their dimensions.
- [The Normaliser of a Chosen Peirce Family](the-normaliser-of-a-chosen-peirce-family.html). The unitaries that keep the diagonal.
- [The Boolean Algebra of $n$ Commuting Peirce Families](the-boolean-algebra-of-n-commuting-peirce-families.html). The product record.
- [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html). The channel and conditional-expectation framework.
- [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html). The sharp POVM of the family.
- [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html). States, purity and the trace condition.
