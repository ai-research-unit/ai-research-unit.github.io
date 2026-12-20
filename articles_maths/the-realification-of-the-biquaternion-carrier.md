# __The Realification of the Biquaternion Carrier__

## Introduction

The realification of the biquaternion carrier is the real vector space $\mathbb{C}^{4}_{\mathbb{R}}\cong\mathbb{R}^{8}$ obtained by forgetting multiplication by $i$ and keeping only multiplication by real scalars. As a set and as an abelian group it is the same carrier; as a vector space it is $\mathbb{R}^{8}$. This article fixes the real basis, the matrix of $J$, the real and imaginary parts of the forms with their inertias, and the dictionary between complex and real statements.

The carrier is *The Complex Four-Dimensional Space of the Biquaternion Carrier*; the operator $J$ is *The Complex Structure $J$ of the Biquaternion Carrier*; the forms are *The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier* and *The Alternating Forms and the Exterior Square of the Biquaternion Carrier*. The fuller C4 treatment is *The Realification of $\mathbb{C}^{4}$*. In compact sums $e_\mu$ denotes $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$.

**No product is used in this article.** The realification retains $J$ as a real-linear operator; the "real and imaginary parts" of $J$ are not taken.

## The Real Space and Its Basis

**Definition.** The **realification** $\mathbb{C}^{4}_{\mathbb{R}}$ is the abelian group $(\mathbb{C}^{4},+)$ with scalar multiplication restricted to $\mathbb{R}$.

**Proposition (dimension and basis).** $\dim_{\mathbb{R}}\mathbb{C}^{4}_{\mathbb{R}}=2\dim_{\mathbb{C}}\mathbb{C}^{4}=8$, with real basis
$$
e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z .
$$
The real coordinates are the eight numbers $q_\mu,q'_\mu$ in
$$
\tilde Q=\sum_\mu\bigl(q_\mu e_\mu+q'_\mu(ie_\mu)\bigr),\qquad Q_\mu=q_\mu+iq'_\mu .
$$
*Proof.* Every complex coefficient splits into real and imaginary parts; a real relation separates into the real and imaginary parts of a complex relation, so the eight real vectors are independent and span.

**The matrix of $J$.** In the paired real basis $(e_\mu,ie_\mu)$ the matrix of $J$ is block diagonal with four copies of the rotation block
$$
\begin{pmatrix}0&-1\\1&0\end{pmatrix},
$$
and $J^{2}=-I$. This is a real matrix; it is not the real or imaginary part of a complex operator.

**The realification and the real form.** The real span $V_{\mathbb{R}}$ of the four basis vectors is a different object: it has real dimension $4$, is totally real, and is the fixed space of coefficient conjugation. The realification $\mathbb{R}^{8}$ is the carrier read over $\mathbb{R}$ with $J$ retained. In symbols:
$$
\mathbb{C}^{4}_{\mathbb{R}}=\mathbb{R}^{8}\neq V_{\mathbb{R}}=\mathbb{R}^{4}.
$$

## Complex-Linear and Antilinear Maps

**Proposition.** A real-linear $T:\mathbb{C}^{4}\to\mathbb{C}^{4}$ is complex-linear exactly when $TJ=JT$, and complex-antilinear exactly when $TJ=-JT$.

**Theorem (the splitting).** Every real-linear $T$ is uniquely
$$
T=T_{+}+T_{-},\qquad
T_{+}=\tfrac12(T-JTJ),\qquad
T_{-}=\tfrac12(T+JTJ),
$$
with $T_{+}$ complex-linear and $T_{-}$ antilinear. Hence
$$
\operatorname{End}_{\mathbb{R}}(\mathbb{C}^{4})
=\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{4})\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^{4},\mathbb{C}^{4}),
$$
each summand of real dimension $32$; the real endomorphism algebra has real dimension $64$. In the complex basis every real-linear $T$ is
$$
T(\tilde Q)=A\tilde Q+B\bar{\tilde Q},\qquad A,B\in\mathsf{M}_4(\mathbb{C}),
$$
with $B=0$ for complex-linear and $A=0$ for antilinear maps.

## The Real and Imaginary Parts of the Forms

**Definition.** Let $F$ be a complex-bilinear or sesquilinear form on the carrier. Its **real and imaginary parts** are the real bilinear forms $\operatorname{Re}F$ and $\operatorname{Im}F$ obtained by restricting to real arguments and taking real and imaginary parts.

**The Cauchy–Riemann identities.** For complex-bilinear $F$ and real $\tilde Q,\tilde R$,
$$
\operatorname{Re}F(J\tilde Q,\tilde R)=-\operatorname{Im}F(\tilde Q,\tilde R),\qquad
\operatorname{Im}F(J\tilde Q,\tilde R)=\operatorname{Re}F(\tilde Q,\tilde R),
$$
and the same signs with $J$ in the second slot because $F(J\tilde Q,\tilde R)=F(\tilde Q,J\tilde R)=iF(\tilde Q,\tilde R)$. For the Hermitian form,
$$
\operatorname{Re}H(J\tilde Q,\tilde R)=-\operatorname{Im}H(\tilde Q,\tilde R),\qquad
\operatorname{Im}H(J\tilde Q,\tilde R)=\operatorname{Re}H(\tilde Q,\tilde R),
$$
while in the second slot the signs are opposite:
$$
\operatorname{Re}H(\tilde Q,J\tilde R)=\operatorname{Im}H(\tilde Q,\tilde R),\qquad
\operatorname{Im}H(\tilde Q,J\tilde R)=-\operatorname{Re}H(\tilde Q,\tilde R),
$$
and $\operatorname{Re}H(J\tilde Q,J\tilde R)=\operatorname{Re}H(\tilde Q,\tilde R)$, $\operatorname{Im}H(J\tilde Q,J\tilde R)=\operatorname{Im}H(\tilde Q,\tilde R)$.

**Theorem (the real forms and inertias).** On $\mathbb{R}^{8}$, with $Q_\mu=q_\mu+iq'_\mu$ and $R_\mu=r_\mu+ir'_\mu$:

- $\operatorname{Re}H=\sum_\mu(q_\mu r_\mu+q'_\mu r'_\mu)$ is symmetric, positive definite, of inertia $(8,0)$;
- $\operatorname{Im}H=\sum_\mu(q'_\mu r_\mu-q_\mu r'_\mu)$ is alternating and nondegenerate of rank $8$; it has no inertia;
- $\operatorname{Re}B_{\mathrm{std}}=\sum_\mu(q_\mu r_\mu-q'_\mu r'_\mu)$ is symmetric and nondegenerate, of inertia $(4,4)$;
- $\operatorname{Im}B_{\mathrm{std}}=\sum_\mu(q_\mu r'_\mu+q'_\mu r_\mu)$ is symmetric and nondegenerate, of inertia $(4,4)$;
- the Kähler form $\Omega=-\operatorname{Im}H=\sum_\mu dq_\mu\wedge dq'_\mu$ is alternating, nondegenerate and positive on the complex lines.

*Proof.* In the real basis the form $\operatorname{Re}H$ is the identity matrix, hence the sum of the eight squares and inertia $(8,0)$. The form $\Omega$ is block diagonal in paired coordinates with four copies of $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, of rank $8$. The forms $\operatorname{Re}B_{\mathrm{std}}$ and $\operatorname{Im}B_{\mathrm{std}}$ have four positive and four negative squares or eigenvalues, hence inertia $(4,4)$.

**No inertia over $\mathbb{C}$.** A complex symmetric bilinear form has no inertia; the four real-valued bilinear forms above give three inertias $(8,0)$, $(4,4)$, $(4,4)$ together with the alternating symplectic form of rank $8$.

**The alternating forms.** For $\alpha\in\Lambda^{2}(\mathbb{C}^{4})^{*}$ with $\alpha=a+ib$ on the real space, the real forms $a=\operatorname{Re}\alpha$ and $b=\operatorname{Im}\alpha$ are alternating $2$-forms on $\mathbb{R}^{8}$ with the same radical as $\alpha$: $\operatorname{rad}a=\operatorname{rad}b=\operatorname{rad}\alpha$. If $\alpha$ is nondegenerate, $a$ and $b$ have rank $8$; if $\alpha$ has complex rank $2$, they have rank at most $4$.

## The Dictionary

| complex object | real object |
|---|---|
| the set $\mathbb{C}^{4}$ | the set $\mathbb{R}^{8}$ |
| the complex basis $e_t,\vec e_x,\vec e_y,\vec e_z$ | the real basis $e_\mu,ie_\mu$ |
| $\dim_{\mathbb{C}}=4$ | $\dim_{\mathbb{R}}=8$ |
| a complex subspace $W$ | a real subspace $W$ with $JW=W$ |
| a complex-linear $T$ ($TJ=JT$) | a real-linear map commuting with $J$ |
| an antilinear $T$ ($TJ=-JT$) | a real-linear map anticommuting with $J$ |
| $H$ | $\operatorname{Re}H$ inertia $(8,0)$, $\operatorname{Im}H=-\Omega$ symplectic of rank $8$ |
| $B_{\mathrm{std}}$ | $\operatorname{Re}B_{\mathrm{std}}$ and $\operatorname{Im}B_{\mathrm{std}}$, both inertia $(4,4)$ |

**Trace and determinant of the matrices.** Let $A$ be the matrix of a complex-linear map in the complex basis, and let $A_{\mathrm{r}}$ denote its real matrix in the paired real basis. Then
$$
\operatorname{tr}A_{\mathrm{r}}=2\operatorname{Re}\operatorname{tr}A,
\qquad
\det A_{\mathrm{r}}=\lvert\det A\rvert^2 .
$$
For the real matrix of an antilinear map $T=A\circ\bar{\cdot}$, the determinant is $|\det A|^2$; the real matrix of coefficient conjugation has determinant $(-1)^4=1$.

## Summary

- The realification is $\mathbb{C}^{4}_{\mathbb{R}}\cong\mathbb{R}^{8}$ with real basis $e_\mu,ie_\mu$ and real coordinates $q_\mu,q'_\mu$; $J$ is retained as a real matrix with $J^{2}=-I$.
- A real-linear map is complex-linear iff $TJ=JT$ and antilinear iff $TJ=-JT$; every real-linear map splits uniquely as $T=T_{+}+T_{-}$.
- The real-valued forms are $\operatorname{Re}H$ of inertia $(8,0)$, $\operatorname{Im}H=-\Omega$ alternating of rank $8$, and $\operatorname{Re}B_{\mathrm{std}}$, $\operatorname{Im}B_{\mathrm{std}}$ both of inertia $(4,4)$.
- The realification $\mathbb{R}^{8}$ is distinct from the real form $V_{\mathbb{R}}\cong\mathbb{R}^{4}$ fixed by coefficient conjugation.
- No product is used.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}^{4}_{\mathbb{R}}$ | the realification, $\mathbb{R}^{8}$ |
| $e_\mu,ie_\mu$ | the real basis, with $e_\mu$ shorthand as declared |
| $q_\mu,q'_\mu$ | the eight real coordinates, $Q_\mu=q_\mu+iq'_\mu$ |
| $J$ | the complex structure, multiplication by $i$ |
| $T_{\pm}=\tfrac12(T\mp JTJ)$ | the complex-linear and antilinear parts |
| $\operatorname{Re}H,\operatorname{Im}H$ | the metric and minus the Kähler form $\Omega$ |
| $\operatorname{Re}B_{\mathrm{std}},\operatorname{Im}B_{\mathrm{std}}$ | the two symmetric forms of inertia $(4,4)$ |
| $\Omega=\sum_\mu dq_\mu\wedge dq'_\mu$ | the Kähler form |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space of the Biquaternion Carrier](the-complex-four-dimensional-space-of-the-biquaternion-carrier.html), for the carrier and coordinates.
- [The Complex Structure $J$ of the Biquaternion Carrier](the-complex-structure-j-of-the-biquaternion-carrier.html), for $J$ and the linear–antilinear criterion.
- [The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier](the-standard-hermitian-and-bilinear-forms-on-the-biquaternion-carrier.html), for the complex forms.
- [The Realification of $\mathbb{C}^{4}$](the-realification-of-c4.html), for the fuller C4 treatment.
