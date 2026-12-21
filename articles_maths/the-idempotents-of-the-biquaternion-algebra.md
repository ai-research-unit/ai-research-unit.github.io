# __The Idempotents of the Biquaternion Algebra__

## Introduction

This article classifies the **idempotents** of the biquaternion algebra $\mathbb{B}$: the elements $\tilde Q_{\mathrm{id}}$ satisfying

$$
\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}},\qquad \tilde Q_{\mathrm{id}}\notin\{0,e_t\},
$$

for the multiplication $\tilde Q_1\tilde Q_2$ of *The Plain Bilinear Product*.

The exclusion is part of the definition. The two scalar solutions $0$ and $e_t$ satisfy $p^2=p$, but they are the endpoints of the ordinary-ring vocabulary: $0$ is nilpotent and $e_t$ is unipotent, and neither is an idempotent in the biquaternion terminology. Throughout the article an **idempotent** is a non-trivial solution of $p^2=p$, and the excluded scalars are named explicitly whenever they arise.

**The results.** The idempotents of $\mathbb{B}$ fall into two families:

- the **Hermitian idempotents** $\tfrac12(e_t\pm i\vec u)$ over the real vectors $\vec u$ with $\vec u^2=-e_t$, a two-real-parameter family lying in the Hermitian subspace;
- the **non-Hermitian idempotents** $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$ with $\vec\zeta\neq0$ and the two real conditions

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-1,\qquad (\vec\zeta,\vec\zeta')=0,
$$

a four-real-parameter family lying in none of the four four-dimensional subspaces.

Every idempotent is a zero divisor and is primitive; a non-trivial idempotent and its complement $e_t-\tilde Q_{\mathrm{id}}$ form a complete orthogonal pair; and the idempotents are in bijection with the non-trivial roots of $+1$ through the halving map $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$, with inverse $H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t$.

**The companion articles.** The roots of $+1$ from which the idempotents are built are classified in *The Square Roots of One in the Biquaternion Algebra*; the roots of $-1$ are *The Square Roots of Minus One in the Biquaternion Algebra*; the roots of $0$ and the nilpotent cone are *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*. The general fibre of the squaring map is *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*. The potency reading of the idempotents — the scaled idempotent stratum $\Sigma_{01}$ — is *Potency and Fibre Type in the Biquaternion Algebra*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_x\vec e_y=\vec e_z$, $\vec e_k^2=-e_t$, and $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The quaternionic conjugation is ${}^{\natural}$, the complex conjugation is the bar, the star is the composite $\bar{\cdot}\circ{}^{\natural}$, the norm is $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$, and the vector square is $B^2=Q_x^2+Q_y^2+Q_z^2$. An idempotent is written $\tilde Q_{\mathrm{id}}$ and the two members of a complete pair $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$, in the notation of *Special Element and Peirce Conventions*.

The equations name a product, so the idempotents are relative to it. The general definition, with the orthogonal, complete and primitive families, the Hermitian idempotent and the Peirce decomposition, is in *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*. The other three general products carry idempotents of their own, treated in *Square Roots of One and the Idempotents of the General Plain Sesqualgebra*, *Square Roots of One and the Idempotents of the General Quaternionic Algebra* and *Square Roots of One and the Idempotents of the General Quaternionic Sesqualgebra*.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction.

## Overview of the Idempotents

**The idempotents of $\mathbb{B}$ are exactly the Hermitian idempotents $\tfrac12(e_t\pm i\vec u)$ and the non-Hermitian idempotents $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$; the standard pair is orthogonal, complete and primitive, and every idempotent is the image of exactly one non-trivial root of $+1$ under the halving map.**

The **idempotents** of $\mathbb{B}$ are the elements satisfying $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ and $\tilde Q_{\mathrm{id}}\notin\{0,e_t\}$, the square being the one of the general plain bilinear product. They correspond to projectors under multiplication, and in $\mathbb{B}$ they do two jobs at once: they classify the non-pure zero divisors, every one of which is a complex multiple of an idempotent; and they are in bijection with the non-trivial roots of $+1$ through the halving map, each non-trivial root carrying a complete orthogonal pair, so their classification is the classification of those roots. The definition and the families are the general ones of *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*, read here in the general plain bilinear product.

### The Definition

**Definition.** An element $\tilde Q_{\mathrm{id}}$ of $\mathbb{B}$ is an **idempotent of the biquaternion algebra** when

$$
\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}},\qquad \tilde Q_{\mathrm{id}}\notin\{0,e_t\} .
$$

The two scalar solutions $0$ and $e_t$ satisfy the equation, but they are excluded from the potency idempotent class: $0$ is nilpotent and $e_t$ is unipotent, so neither is an idempotent. The equation names a product, and the notion is relative to it: throughout this article the product is the general plain bilinear product, the multiplication of the algebra, and another product is named where it is meant. The idempotents of the other three general products are not these; each is the subject of its own article, and the four sets are compared in *Square Roots of One and the Idempotents in the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*.

Two idempotents $\tilde Q_{\mathrm{id}},\tilde Q_{\mathrm{id}}'$ are **orthogonal** when $\tilde Q_{\mathrm{id}}\tilde Q_{\mathrm{id}}'=\tilde Q_{\mathrm{id}}'\tilde Q_{\mathrm{id}}=0$; a family is **pairwise orthogonal** when its members are pairwise orthogonal, and **complete** when in addition their sum is $e_t$.

Idempotents encode direct summands of the algebra: an idempotent $\tilde Q_{\mathrm{id}}$ and its complement $e_t-\tilde Q_{\mathrm{id}}$ split the underlying complex vector space,

$$
\mathbb{B}=\mathbb{B}\tilde Q_{\mathrm{id}}\oplus\mathbb{B}(e_t-\tilde Q_{\mathrm{id}}),\qquad \mathbb{B}=\tilde Q_{\mathrm{id}}\mathbb{B}\oplus(e_t-\tilde Q_{\mathrm{id}})\mathbb{B},
$$

and every such decomposition arises from an idempotent. A **primitive** idempotent is one that is not a sum of two nonzero orthogonal idempotents. The general statements, with the orthogonal, complete and primitive families, the Hermitian idempotent and the Peirce decomposition, are *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*.

### The Two Idempotents of a Root

**A non-trivial root $\tilde{Ζ}$ of $+1$ carries the two idempotents $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ and $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})=e_t-\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$; they are complete and orthogonal, and their difference is the root.**

**Theorem (the two idempotents of a root).** For a non-trivial root $\tilde{Ζ}$ of $+1$, the elements

$$
\boxed{\;
\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ}),\qquad \tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})
\;}
$$

are idempotent, complete and orthogonal; the identities are collected in the table.

| Identity | Value |
|---|---|
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})^{2}$ | $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$ |
| $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})^{2}$ | $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ |
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ | $0$ |
| $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$ | $0$ |
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})+\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ | $e_t$ |
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})-\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ | $\tilde{Ζ}$ |

**Proof.** The idempotence is the computation

$$
\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})^2=\tfrac14(e_t+\tilde{Ζ})^2=\tfrac14(e_t+2\tilde{Ζ}+\tilde{Ζ}^2)=\tfrac14(2e_t+2\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}),
$$

and the same computation with $\tilde{Ζ}$ replaced by $-\tilde{Ζ}$ gives the second identity. The sum is $\tfrac12(e_t+\tilde{Ζ})+\tfrac12(e_t-\tilde{Ζ})=e_t$. The product is

$$
\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac14(e_t+\tilde{Ζ})(e_t-\tilde{Ζ})=\tfrac14(e_t-\tilde{Ζ}^2)=0,
$$

and equally in the other order. The difference is $\tfrac12(e_t+\tilde{Ζ})-\tfrac12(e_t-\tilde{Ζ})=\tilde{Ζ}$.

The pair is written with the two signs rather than with two numbers, as §*The Idempotent Convention* of *Special Element and Peirce Conventions* provides for a complete pair: the subscript $+$ names the member attached to $+1$, the subscript $-$ the member attached to $-1$.

The trivial roots give the trivial pairs: the pair of $+e_t$ is $(e_t,0)$ and the pair of $-e_t$ is $(0,e_t)$. Every root therefore carries exactly two solutions of the idempotent equation; the two trivial roots produce the excluded scalars $0$ and $e_t$, while every non-trivial root produces a pair of potency idempotents. The next section computes what the two do together.

### The Arithmetic of the Pair

**The pair of a root is complete, $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t$; the root is its difference, $\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}=\tilde{Ζ}$; the pair is orthogonal, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$; and multiplication by the root is the sign change of the pair, $+1$ on $\tilde\Pi_{\mathrm{id},++}$ and $-1$ on $\tilde\Pi_{\mathrm{id},--}$.**

Throughout this section $\tilde{Ζ}$ is a non-trivial root of $+1$ and $\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$, $\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ its two idempotents, as in §*The Two Idempotents of a Root*.

**Addition.** The pair is **complete**: the two idempotents sum to the unit,

$$
\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t+\tilde{Ζ})+\tfrac12(e_t-\tilde{Ζ})=e_t .
$$

**Subtraction.** The two idempotents differ by the root,

$$
\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t+\tilde{Ζ})-\tfrac12(e_t-\tilde{Ζ})=\tilde{Ζ},
$$

so that the root is read on the pair as $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$, equivalently $\tilde{Ζ}=2\tilde\Pi_{\mathrm{id},++} - e_t$. Each idempotent is the complement of the other, and replacing the root by $-\tilde{Ζ}$ interchanges them,

$$
\tilde\Pi_{\mathrm{id},++}(-\tilde{Ζ})=\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ}),\qquad \tilde\Pi_{\mathrm{id},--}(-\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}).
$$

**Multiplication.** The pair is **orthogonal**,

$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tfrac14(e_t+\tilde{Ζ})(e_t-\tilde{Ζ})=\tfrac14(e_t-\tilde{Ζ}^2)=0,
$$

and equally $\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$. The four products of the pair are collected in the multiplication table.

| $\cdot$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},++}$ | $0$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $0$ | $\tilde\Pi_{\mathrm{id},--}$ |

so the $\mathbb{C}$-span $\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$ is a commutative subalgebra isomorphic to $\mathbb{C}\times\mathbb{C}$, with the componentwise product $(s\tilde\Pi_{\mathrm{id},++} + t\tilde\Pi_{\mathrm{id},--})(s'\tilde\Pi_{\mathrm{id},++} + t'\tilde\Pi_{\mathrm{id},--})=ss'\tilde\Pi_{\mathrm{id},++} + tt'\tilde\Pi_{\mathrm{id},--}$, and the root is the element $(+1,-1)$ of that algebra.

Multiplication by the root is diagonal on the pair. On the left,

$$
\tilde{Ζ}\tilde\Pi_{\mathrm{id},++}=\tfrac12(\tilde{Ζ}+\tilde{Ζ}^2)=\tfrac12(e_t+\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++},\qquad \tilde{Ζ}\tilde\Pi_{\mathrm{id},--}=\tfrac12(\tilde{Ζ}-\tilde{Ζ}^2)=-\tfrac12(e_t-\tilde{Ζ})=-\tilde\Pi_{\mathrm{id},--},
$$

and on the right $\tilde\Pi_{\mathrm{id},++}\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}\tilde{Ζ}=-\tilde\Pi_{\mathrm{id},--}$. Left multiplication by the root therefore acts by $+1$ on the subspace $\tilde\Pi_{\mathrm{id},++}\mathbb{B}$ and by $-1$ on $\tilde\Pi_{\mathrm{id},--}\mathbb{B}$, and right multiplication by the root acts by $+1$ on the subspace $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and by $-1$ on $\mathbb{B}\tilde\Pi_{\mathrm{id},--}$. Since the pair is complete, every element splits on both sides,

$$
\mathbb{B}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\oplus\tilde\Pi_{\mathrm{id},--}\mathbb{B},\qquad \mathbb{B}=\mathbb{B}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{B}\tilde\Pi_{\mathrm{id},--},
$$

and these are exactly the signed-space decompositions of the two multiplications; the operator of left multiplication by the root is an involution, its square being the identity because $\tilde{Ζ}^2=e_t$. The action is collected in the table.

| Multiplication by $\tilde{Ζ}$ | On $\tilde\Pi_{\mathrm{id},++}$ | On $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|
| left | $+1$ | $-1$ |
| right | $+1$ | $-1$ |

### The Standard Idempotents

**The algebra carries the standard orthogonal idempotents $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec e_z)$ and $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z)$, the two idempotents of the root $i\vec e_z$, with $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ and $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t$; each is primitive.** The pair is the standard one because a root is a choice and this is the frame's: at a state's own axis, the particular spatial direction $\vec u_{\mathrm r}$, the pair is $\tfrac12(e_t\pm i\vec u_{\mathrm r})$, and $\vec e_z$ is the worked example. Every statement below is about the pair at the root, so none of it depends on which unit is printed.

Put

$$
\tilde\Pi_{\mathrm{id},++}=\frac{e_t+i\vec e_z}{2},\qquad \tilde\Pi_{\mathrm{id},--}=\frac{e_t-i\vec e_z}{2}.
$$

They are the pair of the root $\tilde{Ζ}=i\vec e_z$, that is $\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}(i\vec e_z)$ and $\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}(i\vec e_z)$ in the notation of §*The Two Idempotents of a Root*, and $i\vec e_z$ is a root of $+1$, since $(i\vec e_z)^2=i^2\vec e_z^2=(-1)(-1)=e_t$. Hence $\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}$ by §*The Two Idempotents of a Root*, and

$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=\frac{e_t-(i\vec e_z)^2}{4}=0,\qquad \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t .
$$

So $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are orthogonal idempotents summing to the unit. They are not central, since $\vec e_x$ anticommutes with $i\vec e_z$ and so does not commute with either. Each is primitive, and these two are the standard idempotents of the algebra. The properties of the pair are collected in the table.

| Property | $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ |
|---|---|
| Orthogonal | $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$ |
| Complete | $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ |
| Central | no |
| Primitive | yes |
| Hermitian idempotent | yes, $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$ |
| Zero divisor | yes, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ |

Left multiplication by $\vec e_z$ and by $\vec e_y$ acts on them as

$$
\vec e_z\tilde\Pi_{\mathrm{id},++}=-i\tilde\Pi_{\mathrm{id},++},\qquad \vec e_z\tilde\Pi_{\mathrm{id},--}=i\tilde\Pi_{\mathrm{id},--},\qquad \vec e_y\tilde\Pi_{\mathrm{id},++}=i\vec e_x\tilde\Pi_{\mathrm{id},++},
$$

the first because $\vec e_z\tilde\Pi_{\mathrm{id},++}=(\vec e_z+i\vec e_z^2)/2=(\vec e_z-i)/2=-i\tilde\Pi_{\mathrm{id},++}$, and similarly for $\tilde\Pi_{\mathrm{id},--}$. The relations reduce the four products $e_\mu\tilde\Pi_{\mathrm{id},++}$ to $\tilde\Pi_{\mathrm{id},++}$ and $\vec e_x\tilde\Pi_{\mathrm{id},++}$, so that $\{\tilde\Pi_{\mathrm{id},++},\vec e_x\tilde\Pi_{\mathrm{id},++}\}$ is a $\mathbb{C}$-basis of the subspace $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$. The two subspaces, their direct-sum decomposition of $\mathbb{B}$, their bases and their structure are *Peirce Decompositions of the Biquaternion Algebra*.

### The Classification of the Idempotents

**Every solution of the idempotent equation of $\mathbb{B}$ is either trivial ($0$ or $e_t$) or of the form $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+\tilde{Ζ})$ with $\tilde{Ζ}$ a non-trivial root of $+1$; in the potency vocabulary $0$ and $e_t$ are excluded, so every potency idempotent is of the second form. There are no others.**

**Theorem (the idempotents).** Every potency idempotent of $\mathbb{B}$ is of the form

$$
\boxed{\;
\tilde Q_{\mathrm{id}}=\tfrac12 e_t+\tfrac12\tilde{Ζ}
\;},
$$

where $\tilde{Ζ}\in\mathbb{B}$ is a non-trivial root of $+1$, that is $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}\neq\pm e_t$. Equivalently, every solution of the idempotent equation is one of the two trivial scalars $0,e_t$ or of this form. There are no other solutions of the idempotent equation in $\mathbb{B}$.

**Proof.** Write $\tilde Q_{\mathrm{id}}=Q_te_t+\vec Q$ with $Q_t\in\mathbb{C}$ and $\vec Q$ pure. Then

$$
\tilde Q_{\mathrm{id}}^2=\bigl(Q_t^2-(\vec Q,\vec Q)\bigr)e_t+2Q_t\vec Q,
$$

and equating this to $\tilde Q_{\mathrm{id}}=Q_te_t+\vec Q$ gives the two equations

$$
Q_t^2-(\vec Q,\vec Q)=Q_t,\qquad 2Q_t\vec Q=\vec Q .
$$

If $\vec Q=0$ then $Q_t^2=Q_t$, so $Q_t=0$ or $Q_t=1$; these two scalar solutions are excluded from the idempotent class. If $\vec Q\neq0$ then the second equation gives $Q_t=1/2$, and substituting into the first gives

$$
(\vec Q,\vec Q)=-\tfrac14 .
$$

Put $\tilde{Ζ}=2\vec Q$. Then $\tilde{Ζ}$ is pure and

$$
(\tilde{Ζ},\tilde{Ζ})=\sum_k(2\Pi_k)^2=4(\vec Q,\vec Q)=-1,
$$

so $\tilde{Ζ}^2=-(\tilde{Ζ},\tilde{Ζ})e_t=e_t$: the element $\tilde{Ζ}$ is a root of $+1$, and $\vec Q=\tilde{Ζ}/2$, whence $\tilde Q_{\mathrm{id}}=\tfrac12 e_t+\tfrac12\tilde{Ζ}$. The other member of the pair is obtained by replacing $\tilde{Ζ}$ by $-\tilde{Ζ}$, which is again a root of $+1$.

The excluded scalar roots $\tilde{Ζ}=\pm e_t$ correspond to $e_t$ and $0$ under $\tfrac12(e_t+\tilde{Ζ})$; they are the unipotent and nilpotent scalars, not idempotents.

### The Correspondence with the Roots of One

**The halving map $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ is a bijection from the non-trivial roots of $+1$ onto the idempotents; the pair map $\tilde{Ζ}\mapsto(\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}),\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ}))$ is a bijection from the non-trivial roots of $+1$ onto the ordered complete orthogonal pairs of idempotents; and the class $\{\tilde{Ζ},-\tilde{Ζ}\}$ gives the same unordered pair.**

**Theorem (the halving map).** The map

$$
\boxed{\;
H(\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})
\;}
$$

is a **bijection** from the set of roots of $+1$ other than $\pm e_t$ onto the set of idempotents of $\mathbb{B}$.

**Proof.** *Well defined:* if $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}\neq\pm e_t$, then $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})^2=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$ by §*The Two Idempotents of a Root*, and the image is neither $0$ nor $e_t$ because the preimages of $0$ and $e_t$ are $-e_t$ and $e_t$. *Injective:* $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}')$ gives $\tilde{Ζ}=\tilde{Ζ}'$, since $\tilde{Ζ}=2\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})-e_t$. *Surjective:* the classification theorem says every idempotent is $\tfrac12(e_t+\tilde{Ζ})$ or $\tfrac12(e_t-\tilde{Ζ})$ for some root $\tilde{Ζ}$ of $+1$ other than $\pm e_t$; the first is $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$, and the second is $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(-\tilde{Ζ})$, while $-\tilde{Ζ}$ is again a root of $+1$.

**Theorem (the pair map).** The map

$$
\tilde{Ζ}\longmapsto\bigl(\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}),\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})\bigr)
$$

is a **bijection** from the set of roots of $+1$ other than $\pm e_t$ onto the set of ordered pairs $(\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--})$ of idempotents that are complete and orthogonal, $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t$ and $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$.

**Proof.** *Well defined:* the pair of a root is complete and orthogonal by §*The Arithmetic of the Pair*. *Injective:* the root is recovered from the pair, $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$, so two roots with the same pair are equal. *Surjective:* an ordered complete orthogonal pair $(\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--})$ gives the element $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$, and

$$
\tilde{Ζ}^2=\tilde\Pi_{\mathrm{id},++}^2-\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} - \tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t,
$$

so $\tilde{Ζ}$ is a root of $+1$ and the pair is its pair.

The pair map is a bijection, so the idempotent classification and the root classification are the same classification read through it. The three root families and the idempotents they carry correspond as follows.

| Family | Root $\tilde{Ζ}$ | $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ | $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})$ | Unordered pair |
|---|---|---|---|---|
| Purely imaginary roots | $\pm i\vec u$ | $\tfrac12(e_t\pm i\vec u)$ | $\tfrac12(e_t\mp i\vec u)$ | $\{\tfrac12(e_t+i\vec u),\tfrac12(e_t-i\vec u)\}$ |
| Non-Hermitian roots | $\vec\zeta+i\vec\zeta'$ | $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$ | $\tfrac12(e_t-\vec\zeta-i\vec\zeta')$ | $\{\tfrac12(e_t+\vec\zeta+i\vec\zeta'),\tfrac12(e_t-\vec\zeta-i\vec\zeta')\}$ |

The signs in a row are correlated, and the third and fourth columns are the two members of the ordered pair. The two scalar roots $\pm e_t$ are excluded: their images are $e_t$ and $0$, which are unipotent and nilpotent and not idempotents.

Consequently the **complementary pairs** $\{\tilde Q_{\mathrm{id}},e_t-\tilde Q_{\mathrm{id}}\}$ of idempotents, unordered, are in bijection with the non-trivial roots of $+1$ modulo the sign identification $\tilde{Ζ}\sim-\tilde{Ζ}$, since

$$
\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})=e_t-\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(-\tilde{Ζ}).
$$

The inverse of the halving map is $H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t$, and the root is the difference of its pair, $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$.

### The Families of Idempotents

**The idempotents fall into two families: the Hermitian idempotents and the non-Hermitian idempotents. The scalar solutions $0$ and $e_t$ are excluded from the class.**

The idempotents fall into the two following families; the two scalar solutions $0$ and $e_t$ are not idempotents.

| Family | Form | Real parameters | Size | Position | Fixed by the star? |
|---|---|---|---|---|---|
| Non-trivial Hermitian idempotents | $\tfrac12(e_t\pm i\vec u)$, with $\vec u^2=-e_t$ | two | two-parameter family | $\mathbb{B}_{\Psi}$ | yes |
| Non-Hermitian idempotents | $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$, with $\vec\zeta\neq0$ and the two real conditions | four | four-parameter family | none of the four four-dimensional subspaces | no |

Since $i\vec u$ is Hermitian for a real vector $\vec u$ with $\vec u^2=-e_t$, these are the non-trivial Hermitian idempotents, and they lie in the Hermitian subspace $\mathbb{B}_{\Psi}$. They are the idempotents attached to the Hermitian elements of the algebra. A Hermitian idempotent satisfies $\tilde Q_{\mathrm{id}}^{*}=\tilde Q_{\mathrm{id}}$, and two idempotents are orthogonal when their product vanishes. For the non-Hermitian root the vector part $\tfrac12(\vec\zeta+i\vec\zeta')$ carries both a nonzero real part $\vec\zeta$ and a nonzero imaginary part $\vec\zeta'$, so the idempotent lies in none of the four four-dimensional subspaces $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$. The halving map is a bijection on the non-trivial roots, so the purely imaginary roots give the two-real-parameter family of Hermitian idempotents, and the non-Hermitian roots give the four-real-parameter family of non-Hermitian idempotents. Every idempotent is a zero divisor, as §*Idempotents and the Zero Divisors* shows, so the idempotents lie in the zero-divisor set of *Introduction to the Four Strata of Regularity and Radiality*, §*The Non-Regular Case: the Origin Together with the Zero Divisors*; the excluded scalars $0$ and $e_t$ are outside it, $e_t$ being invertible and $0$ excluded by the zero-divisor convention.

### Idempotents and the Zero Divisors

**Every non-trivial idempotent is a zero divisor, and conversely every non-pure zero divisor is the complex multiple $\tilde Q=2Q_t\tilde Q_{\mathrm{id}}$ of a non-trivial idempotent.**

A non-trivial idempotent is a zero divisor, since

$$
\tilde Q_{\mathrm{id}}(e_t-\tilde Q_{\mathrm{id}})=\tilde Q_{\mathrm{id}}-\tilde Q_{\mathrm{id}}^2=0,
$$

and both factors are nonzero because $\tilde Q_{\mathrm{id}}\notin\{0,e_t\}$. Conversely, every non-pure zero divisor — every zero divisor with $Q_t\neq0$ — is a complex multiple of a non-trivial idempotent,

$$
\tilde Q=2Q_t\tilde Q_{\mathrm{id}},\qquad \tilde Q_{\mathrm{id}}=\frac{\tilde Q}{2Q_t}.
$$

**The two classes meet only at $0$.** If $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ and $\tilde Q_{\mathrm{id}}^2=0$ then $\tilde Q_{\mathrm{id}}=0$, so no idempotent is a nonzero nilpotent.

The two kinds of zero divisor are collected in the table.

| Zero divisor | Form | Relation to the idempotents |
|---|---|---|
| Non-pure | $\tilde Q=2Q_t\tilde Q_{\mathrm{id}}$, $Q_t\neq0$ | a complex multiple of a non-trivial idempotent |
| Pure | separate family | not of this form |

The derivation, from the square relation $\tilde Q^2=2Q_t\tilde Q$ that the non-pure family satisfies, together with the structure of the two families of the zero-divisor set and their distribution among the remarkable subspaces, is *Introduction to the Four Strata of Regularity and Radiality*, §*The Non-Regular Case: the Origin Together with the Zero Divisors*.

**The norm and the spectrum.** A non-trivial idempotent has $Q_t=\tfrac12$ and $B^2=-\tfrac14$, so its norm is $N(\tilde Q_{\mathrm{id}})=\tfrac14-\tfrac14=0$. It is therefore Non-Regular, non-invertible and a point of the null cone. Its spectrum is $\{1,0\}$, with minimal polynomial $X(X-1)$; it is Radial. The non-pure family therefore consists of zero divisors that are Radial, while the pure family has $B^2=0$ and is Non-Radial. The status table for both classes is *Introduction to the Four Strata of Regularity and Radiality*.

### Idempotents and the Involutions

**For the standard pair, the quaternion conjugation and the bar exchange $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$, while the star fixes both.**

The action of the involutions on the idempotents is collected in the table.

| Involution | $0$ | $e_t$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|---|---|
| quaternion $\tilde Q^{\natural}=Q_t-\vec Q$ | $0$ | $e_t$ | $\tilde\Pi_{\mathrm{id},--}$ | $\tilde\Pi_{\mathrm{id},++}$ |
| bar $\bar{\cdot}$ | $0$ | $e_t$ | $\tilde\Pi_{\mathrm{id},--}$ | $\tilde\Pi_{\mathrm{id},++}$ |
| star $\tilde Q^{*}=\overline{Q_t}-\overline{\vec Q}$ | $0$ | $e_t$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},--}$ |

The quaternion conjugation changes the sign of the vector part and fixes the central $i$, so it sends $i\vec e_z$ to $-i\vec e_z$ and exchanges the two idempotents. The bar conjugates the complex coefficient $i$ and fixes $\vec e_z$, so it also exchanges them. The star is the composite $\bar{\cdot}\circ{}^{\natural}$, so it fixes each: $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$. The excluded scalar solutions $0$ and $e_t$ are fixed by all three. The fixed idempotents of the star are the Hermitian idempotents of §*The Families of Idempotents*; the quaternion conjugation and the bar exchange the members of the standard pair without preserving the individual idempotent.

## The Idempotents in the Six Subspaces

The same computation can be read at the other two central values, and the result is a companion table.

**The roots of $0$** are $0$ and the **nilpotent cone**, by *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*; the nonzero ones are the pure solutions of $(\vec P,\vec P) = 0$, so they lie in the vector subspace and nowhere else. Each of the remarkable subspaces contains $0$, and only the vector subspace contains any other root of $0$.

**The roots of $+1$** are the images $\tilde{Ζ} i$ of the roots of $-1$, the map $\tilde{Ζ} \mapsto \tilde{Ζ} i$ being a bijection. Multiplication by $i$ carries the remarkable subspaces to the remarkable subspaces — it fixes the centre and the vector subspace and interchanges $\mathbb{B}_{H}$ with $\mathbb{B}_{iH}$, and $\mathbb{B}_{\Psi}$ with $\mathbb{B}_{\Phi}$ — so the table for $+1$ is the table for $-1$ transported by that interchange:

| subspace | the roots of $+1$ in it |
|---|---|
| $\mathbb{B}_{C}$ | $\pm 1$ |
| $\mathbb{B}_{V}$ | the images of the pure roots |
| $\mathbb{B}_{H}$ | $\pm 1$ |
| $\mathbb{B}_{iH}$ | the imaginary unit quaternions $i\vec p$ with $(\vec p,\vec p) = 1$ |
| $\mathbb{B}_{\Psi}$ | $\pm 1$ and the imaginary unit quaternions |
| $\mathbb{B}_{\Phi}$ | none |

So of the four four-dimensional subspaces, $\mathbb{B}_{\Phi}$ is the one that carries roots of $-1$ and no root of $+1$, $\mathbb{B}_{\Psi}$ is the one that carries roots of $+1$ and no root of $-1$, and $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$ are exchanged by the multiplication by $i$ that trades the two values. The centre carries the trivial roots of both.

**The idempotents of the algebra.** Every idempotent of $\mathbb{B}$ is of the form

$$
\tilde Q_{\mathrm{id}} = \tfrac{1}{2}\left(e_t + \tilde{Ζ} i\right) , \qquad \tilde{Ζ}^2 = -1 ,
$$

with $\tilde{Ζ}$ a root of minus one; there are no others. The scalars $0$ and $e_t$ also satisfy $p^2=p$ but are excluded, being nilpotent and unipotent. Writing the idempotent as $\tilde Q_{\mathrm{id}} = Q_te_t + \vec q$, with $Q_t$ the scalar part and $\vec q$ the vector part, and using $\vec q^2 = -(\vec q,\vec q)e_t$, the equation $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$ is the pair

$$
Q_t^2 - (\vec q,\vec q) = Q_t , \qquad 2Q_t\vec q = \vec q .
$$

**Theorem (the idempotents of the remarkable subspaces).** The subspaces $\mathbb{B}_{C}$, $\mathbb{B}_{H}$, $\mathbb{B}_{V}$, $\mathbb{B}_{iH}$ and $\mathbb{B}_{\Phi}$ contain no idempotent; the idempotents of $\mathbb{B}_{\Psi}$ are the family of elements $\tfrac{1}{2}(e_t + i\vec q_a)$ with $\vec q_a$ a real vector of $(\vec q_a,\vec q_a) = 1$.

**Proof.** Read the two equations of the display above on each subspace, whose elements are enumerated in the sections. The second equation is the one that does the work: it forces $\vec q = 0$ unless the scalar part is exactly $\tfrac{1}{2}$, and the scalar part is real only on the centre and in the Hermitian subspace. *Centre:* $\vec q = 0$ and $Q_t^2 = Q_t$, so $Q_t \in \{0,1\}$; these two scalar solutions are excluded. *Vector:* $Q_t = 0$, and $2Q_t\vec q = \vec q$ gives $\vec q = 0$ directly. *Quaternion:* $Q_t = h_0$ real and $\vec q$ a real vector; $2h_0\vec q = \vec q$ gives $\vec q = 0$ or $h_0 = \tfrac{1}{2}$, and $h_0 = \tfrac{1}{2}$ in the first equation gives $(\vec q,\vec q) = -\tfrac{1}{4}$, impossible for a real vector, so $\vec q = 0$ and $h_0 \in \{0,1\}$, again excluded scalar solutions. *Anti-quaternion:* $Q_t$ is purely imaginary and $\vec q$ is real; $2Q_t\vec q = \vec q$ forces $\vec q = 0$ since $2Q_t \neq 1$, and the first equation then gives $Q_t^2 = Q_t$ with $Q_t$ purely imaginary, so $Q_t = 0$. *Hermitian:* $Q_t = a_0$ real and $\vec q = i\vec p$ with $\vec p$ real, so $(\vec q,\vec q) = -(\vec p,\vec p)$; the second equation gives $\vec p = 0$ or $a_0 = \tfrac{1}{2}$, and with $\vec p = 0$ the first gives $a_0 \in \{0,1\}$ while with $a_0 = \tfrac{1}{2}$ it gives $(\vec p,\vec p) = \tfrac{1}{4}$; the $a_0\in\{0,1\}$ endpoint is excluded. *Anti-Hermitian:* $Q_t$ is purely imaginary and $\vec q$ is real; the second equation forces $\vec q = 0$, and the first gives $Q_t = 0$.

**Corollary.** The idempotents present in the remarkable subspaces are exactly the **Hermitian idempotents** $\tfrac{1}{2}(e_t + i\vec q_a)$, and they all lie in the Hermitian subspace. Each is a zero divisor, since $\tilde Q_{\mathrm{id}}\tilde Q_{\mathrm{id}}^{\natural}=\tfrac{1}{4}(1-(\vec q_a,\vec q_a))e_t=0$; so is its complement, and the two are orthogonal and sum to $e_t$. Every idempotent of the algebra not of this form — every idempotent built on a non-Hermitian root of minus one — lies in none of the remarkable subspaces, its vector part mixing a real and an imaginary direction. So the remarkable subspaces see exactly one nontrivial family of idempotents, in exactly one subspace.


## Summary

The idempotents of $\mathbb{B}$ are the non-trivial solutions of $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$, that is the solutions with $\tilde Q_{\mathrm{id}}\notin\{0,e_t\}$; the scalars $0$ and $e_t$ are excluded, being nilpotent and unipotent.

| Family | Form | Real parameters | Position | Fixed by the star? |
|---|---|---|---|---|
| Hermitian idempotents | $\tfrac12(e_t\pm i\vec u)$, $\vec u$ real with $\vec u^2=-e_t$ | two | $\mathbb{B}_{\Psi}$ | yes |
| Non-Hermitian idempotents | $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$, $\vec\zeta\neq0$, $(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-1$, $(\vec\zeta,\vec\zeta')=0$ | four | none of the four four-dimensional subspaces | no |

- Every idempotent is a zero divisor and is primitive.
- An idempotent $\tilde Q_{\mathrm{id}}$ and its complement $e_t-\tilde Q_{\mathrm{id}}$ form a complete orthogonal pair.
- The halving map $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ is a bijection from the non-trivial roots of $+1$ onto the idempotents, with inverse $H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t$; the pair map $\tilde{Ζ}\mapsto(\tfrac12(e_t+\tilde{Ζ}),\tfrac12(e_t-\tilde{Ζ}))$ is a bijection onto the ordered complete orthogonal pairs.
- Among the remarkable subspaces only $\mathbb{B}_{\Psi}$ contains idempotents, namely the Hermitian family $\tfrac12(e_t+i\vec q_a)$ with $(\vec q_a,\vec q_a)=1$.
- The excluded scalars $0$ and $e_t$ satisfy $p^2=p$ but are nilpotent and unipotent; they are the images of the two trivial roots $\pm e_t$ under the halving map.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | The quaternion basis, $\vec e_x\vec e_y=\vec e_z$ |
| $\tilde Q_{\mathrm{id}}$ | An idempotent: $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$, $\tilde Q_{\mathrm{id}}\notin\{0,e_t\}$ |
| $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ | The two idempotents carried by a non-trivial root of $+1$ |
| $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ | The halving map, with inverse $2\tilde Q_{\mathrm{id}}-e_t$ |
| $\mathbb{B}_{C},\mathbb{B}_{V},\mathbb{B}_{H},\mathbb{B}_{iH},\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$ | The six remarkable subspaces |
| $N=Q_t^2+B^2$, $B^2=Q_x^2+Q_y^2+Q_z^2$ | Quaternionic norm and vector square |

## Further Reading

- [The Square Roots of One and the Idempotents of the Biquaternion Algebra](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the non-trivial roots of $+1$ and the halving map.
- [The Square Roots of a Complex Scalar in the Biquaternion Algebra](the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html), for the roots of $-1$.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the roots of $0$ and the nilpotent cone.
- [The Non-Scalar Fibres of the Squaring Map in the Biquaternion Algebra](the-non-scalar-fibres-of-the-squaring-map-in-the-biquaternion-algebra.html), for the fibre over the scaled idempotent stratum $\Sigma_{01}$, and [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html), for the fibre classification.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the stratum of the scaled idempotents.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce decomposition attached to an idempotent.
