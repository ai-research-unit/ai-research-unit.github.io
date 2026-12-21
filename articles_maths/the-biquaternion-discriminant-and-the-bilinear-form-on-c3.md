# __The Biquaternion Discriminant and the Bilinear Form on $\mathbb{C}^{3}$__

## Introduction

The standard symmetric complex-bilinear form on $\mathbb{C}^{3}$,

$$
\mathcal B(Q,R)=\sum_{j=1}^{3}Q_jR_j,
$$

and the discriminant square of a biquaternion,

$$
B^2(\tilde Q)=Q_x^2+Q_y^2+Q_z^2,
$$

are the same quadratic function once the vector part of a biquaternion is identified with a point of $\mathbb{C}^{3}$. This article states that identification, the exact dictionary between the two languages, and its consequences: the discriminant cone is the isotropic cone of $\mathcal B$, and the Radial and Non-Radial sets are its complement and its cone. The space is *The Complex Three-Dimensional Space*; the form and its cone are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$* and *The Isotropic Cone of the Bilinear Form on $\mathbb{C}^{3}$*; the biquaternion definitions are *The Discriminant $B$ of the Biquaternion Algebra*, *Radial Elements in the Biquaternion Algebra* and *Non-Radial Elements in the Biquaternion Algebra*.

**The two letters.** In the $\mathbb{C}^{3}$ category the letter $B$ also names the two-variable form $B(Q,R)=\sum_j Q_jR_j$; in the biquaternion category $B(\tilde Q)$ names the one-variable complex scalar whose square is $Q_x^2+Q_y^2+Q_z^2$. To keep the two apart this article writes $\mathcal B$ for the form on $\mathbb{C}^{3}$ and $B$ for the biquaternion discriminant.

**The statement in one line.** $B^2(\tilde Q)=\mathcal B(\iota(\vec Q),\iota(\vec Q))$, where $\iota$ sends $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ to $(Q_x,Q_y,Q_z)$.

## The Identification of the Vector Subspace with $\mathbb{C}^{3}$

**Definition.** The vector subspace of *The Centre Subspace and the Vector Subspace* is

$$
\mathbb{B}_V=\{Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z:Q_k\in\mathbb{C}\}.
$$

The **coordinate identification** is

$$
\iota:\mathbb{B}_V\to\mathbb{C}^{3},\qquad \vec Q\mapsto(Q_x,Q_y,Q_z).
$$

**Proposition.** $\iota$ is a $\mathbb{C}$-linear isomorphism, and it carries the basis $\vec e_x,\vec e_y,\vec e_z$ to the standard basis $e_x,e_y,e_z$ of $\mathbb{C}^{3}$.

*Proof.* The coefficients $Q_x,Q_y,Q_z$ are unique and depend $\mathbb{C}$-linearly on $\vec Q$; the map sends the three basis vectors to the three standard basis vectors and is invertible. ∎

**The standard bilinear form.** On $\mathbb{C}^{3}$,

$$
\mathcal B(Q,R)=Q_1R_1+Q_2R_2+Q_3R_3,
$$

with Gram matrix $I_3$, symmetric and nondegenerate. It is read in *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*.

## The Discriminant Square as the Diagonal of $\mathcal B$

**Theorem (the dictionary).** For every $\tilde Q=Q_te_t+\vec Q\in\mathbb{B}$,

$$
B^2(\tilde Q)=\mathcal B(\iota(\vec Q),\iota(\vec Q))=Q_x^2+Q_y^2+Q_z^2.
$$

Consequently:

1. $B^2$ depends on the vector part only;
2. $B^2$ is the quadratic form of $\mathcal B$ restricted to the diagonal of $\mathbb{C}^{3}$;
3. $B(\tilde Q)$ is either square root of that value, so only its vanishing and its pair of signs are intrinsic;
4. the characteristic polynomial is $p_{\tilde Q}(X)=X^2-2Q_tX+Q_t^2+B^2$, with eigenvalues $Q_t\pm iB$ and discriminant $-4B^2$.

*Proof.* The first equality is the definition of the discriminant square in *The Discriminant $B$ of the Biquaternion Algebra*, and the second is the definition of $\mathcal B$. The remaining statements are those of the discriminant article read through the identification. ∎

**Remark (quadratic, not Hermitian).** $B^2$ is not the Hermitian norm squared of $\iota(\vec Q)$: for $Q=(1,i,0)$ one has $\mathcal B(Q,Q)=1+i^2=0$, whereas $H(Q,Q)=1+\lvert i\rvert^2=2$. The Hermitian form is positive definite; $\mathcal B$ has a nontrivial zero set.

## The Isotropic Cone and the Two Radial Strata

**Theorem (discriminant cone = isotropic cone).** The zero set of the discriminant square on the vector subspace,

$$
\{\vec Q\in\mathbb{B}_V:B^2(\vec Q)=0\},
$$

is carried by $\iota$ to the isotropic cone

$$
\mathcal C=\{Q\in\mathbb{C}^{3}:\mathcal B(Q,Q)=0\}=\{Q_1^2+Q_2^2+Q_3^2=0\}.
$$

On the full algebra, the discriminant cone is

$$
\mathcal S=\{\tilde Q\in\mathbb{B}:B^2(\tilde Q)=0\}=\mathbb{B}_C\oplus\iota^{-1}(\mathcal C).
$$

So $\tilde Q$ is Radial exactly when $\iota(\vec Q)\notin\mathcal C$, and Non-Radial exactly when $\iota(\vec Q)\in\mathcal C$; the scalar part is free.

*Proof.* The first statement is the definition of $\mathcal S$ read through the dictionary. Since $B^2$ depends only on $\vec Q$, the condition on $\tilde Q=Q_te_t+\vec Q$ is the condition on $\vec Q$, and $\mathbb{B}=\mathbb{B}_C\oplus\mathbb{B}_V$. ∎

**The cone.** The set $\mathcal C$ is the irreducible affine quadric cone of complex dimension $2$ and real dimension $4$, with isolated singularity at the origin and projectivisation the smooth conic in $\mathbb{CP}^{2}$ isomorphic to $\mathbb{CP}^{1}$; this is *The Isotropic Cone of the Bilinear Form on $\mathbb{C}^{3}$*. The whole scalar line $\mathbb{B}_C=\mathbb{C} e_t$ lies in the discriminant cone, so every scalar biquaternion is Non-Radial.

**Consequence (radiality is opening the cone).** In $\mathbb{C}^{3}$ the complement $\mathbb{C}^{3}\setminus\mathcal C$ is the Radial set of the vector part; in $\mathbb{B}$ the Radial set is $\mathbb{B}_C\oplus\iota^{-1}(\mathbb{C}^{3}\setminus\mathcal C)$. The Radial/Non-Radial split of *Radial Elements in the Biquaternion Algebra* and *Non-Radial Elements in the Biquaternion Algebra* is therefore the complement/cone split of the quadric defined by $\mathcal B$.

## The Real Picture and the Two Real Slices

**Proposition (real and imaginary parts).** Write $Q=P+iR$ with $P,R\in\mathbb{R}^{3}$. Then

$$
\mathcal B(Q,Q)=\lVert P\rVert^2-\lVert R\rVert^2+2i\,P\cdot R.
$$

Thus $Q$ lies on the isotropic cone if and only if $P$ and $R$ have equal Euclidean length and are orthogonal, that is if and only if $Q=r(u+iv)$ with $r\ge0$ and $u,v$ orthonormal in $\mathbb{R}^{3}$.

*Proof.* Expand $\mathcal B(P+iR,P+iR)=P\cdot P+2i\,P\cdot R-R\cdot R$ using bilinearity of $\mathcal B$. ∎

**The two slices.** In the biquaternion algebra:

- on the anti-Hermitian subspace $\tilde Q=iq'_te_t+\vec q$ with $\vec q\in\mathbb{R}^{3}$, the vector part is $\vec q$, so $B^2=\lVert\vec q\rVert^2\ge0$, vanishing only on the imaginary scalar line;
- on the Hermitian subspace $\tilde Q=q_te_t+i\vec q'$ with $q_t\in\mathbb{R}$ and $\vec q'\in\mathbb{R}^{3}$, the vector part is $i\vec q'$, so $B^2=-\lVert\vec q'\rVert^2\le0$, vanishing only on the real scalar line.

This is the restriction statement of *The Discriminant $B$ of the Biquaternion Algebra* read in the coordinates of $\mathbb{C}^{3}$.

## The Complex Structure $J$ and the Hermitian Form

**Proposition (sign under $J$).** For all $Q,R\in\mathbb{C}^{3}$,

$$
\mathcal B(JQ,JR)=-\mathcal B(Q,R),\qquad H(JQ,JR)=H(Q,R),
$$

where $J(Q)=iQ$ and $H(Q,R)=\sum_j Q_j\overline{R_j}$.

*Proof.* $\mathcal B(iQ,iR)=i^2\mathcal B(Q,R)=-\mathcal B(Q,R)$; for the Hermitian form $H(iQ,iR)=\sum_j(iQ_j)(\overline{iR_j})=\sum_j Q_j\overline{R_j}=H(Q,R)$. ∎

Thus $\mathcal B$ is anti-invariant under the complex structure and $H$ is invariant; this is the sign that reverses $B^2$ between the Hermitian and anti-Hermitian slices.

## Summary

- The vector subspace $\mathbb{B}_V$ is identified with $\mathbb{C}^{3}$ by $\vec Q\mapsto(Q_x,Q_y,Q_z)$, and the biquaternion discriminant square is the diagonal of the standard symmetric bilinear form: $B^2(\tilde Q)=\mathcal B(\iota(\vec Q),\iota(\vec Q))$.
- The discriminant cone is the isotropic cone of $\mathcal B$, of complex dimension $2$ in $\mathbb{C}^{3}$, with projectivisation a smooth conic $\mathbb{CP}^{1}$; the scalar part is free.
- Radial elements are the vector parts off the cone; Non-Radial elements are those on it; every scalar element is Non-Radial.
- On the real and imaginary parts, $\mathcal B(Q,Q)=\lVert P\rVert^2-\lVert R\rVert^2+2i\,P\cdot R$; on the anti-Hermitian slice $B^2\ge0$, on the Hermitian slice $B^2\le0$.
- $\mathcal B$ is anti-invariant under $J$, whereas the Hermitian form $H$ is invariant; the two are different forms.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}_V=\{Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\}$ | the vector subspace of the biquaternion algebra |
| $\iota:\mathbb{B}_V\to\mathbb{C}^{3}$ | the coordinate identification |
| $\mathcal B(Q,R)=\sum_j Q_jR_j$ | the standard symmetric bilinear form on $\mathbb{C}^{3}$ |
| $B^2(\tilde Q)=\mathcal B(\iota(\vec Q),\iota(\vec Q))$ | the discriminant square of a biquaternion |
| $\mathcal C=\{\mathcal B(Q,Q)=0\}$ | the isotropic cone of $\mathcal B$ |
| $\mathcal S=\mathbb{B}_C\oplus\iota^{-1}(\mathcal C)$ | the discriminant cone in the biquaternion algebra |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html)
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c3.html)
- [The Isotropic Cone of the Bilinear Form on $\mathbb{C}^{3}$](the-isotropic-cone-of-the-bilinear-form-on-c3.html)
- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html)
- [Radial Elements in the Biquaternion Algebra](radial-elements-in-the-biquaternion-algebra.html)
- [Non-Radial Elements in the Biquaternion Algebra](non-radial-elements-in-the-biquaternion-algebra.html)
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html)
