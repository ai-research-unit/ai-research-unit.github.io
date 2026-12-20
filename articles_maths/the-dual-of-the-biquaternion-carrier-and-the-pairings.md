# __The Dual of the Biquaternion Carrier and the Pairings__

## Introduction

This article fixes the dual of the biquaternion carrier, its dual basis, the natural pairing, and the two identifications of the carrier with its dual given by the standard bilinear form and the standard Hermitian form. The first identification is complex-linear; the second is complex-antilinear and lands in the conjugate dual. Transpose, adjoint and the conjugate dual are kept distinct.

The carrier is *The Complex Four-Dimensional Space of the Biquaternion Carrier*; the forms are *The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier*. The fuller C4 treatment is *The Dual of $\mathbb{C}^{4}$ and the Sesquilinear Pairing*. In compact sums $e_\mu$ denotes $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$.

**No product is used in this article.**

## The Dual and the Natural Pairing

**Definition.** The **dual** of the carrier is the complex vector space
$$
(\mathbb{C}^{4})^{*}=\operatorname{Hom}_{\mathbb{C}}(\mathbb{C}^{4},\mathbb{C})
$$
of complex-linear functionals $\lambda:\mathbb{C}^{4}\to\mathbb{C}$, of complex dimension $4$.

**The dual basis.** Let $e^\mu$ be the linear functional determined by
$$
e^\mu(e_\nu)=\delta^\mu{}_\nu,
\qquad \mu,\nu\in\{t,x,y,z\}.
$$
The four functionals $e^t,e^x,e^y,e^z$ form a basis of $(\mathbb{C}^{4})^{*}$.

**The natural pairing.** The **natural pairing** is
$$
\langle\lambda,\tilde Q\rangle=\lambda(\tilde Q),
\qquad
\lambda=\sum_\mu \lambda_\mu e^\mu,\quad \tilde Q=\sum_\nu Q_\nu e_\nu,
$$
so $\langle\lambda,\tilde Q\rangle=\sum_\mu \lambda_\mu Q_\mu$. It is $\mathbb{C}$-bilinear and nondegenerate; it pairs the carrier with the dual but does not identify them.

**The dual basis of the real reading.** On the realification, the real dual basis is $e^\mu, (ie)^\mu$ in the paired real coordinates; the real natural pairing is the real part of the complex one.

## The Two Identifications with the Dual

**The bilinear identification (complex-linear).** The standard bilinear form $B_{\mathrm{std}}$ gives the map
$$
\flat_B:\mathbb{C}^{4}\longrightarrow(\mathbb{C}^{4})^{*},
\qquad
\tilde Q\longmapsto B_{\mathrm{std}}(\tilde Q,\cdot).
$$
It is **$\mathbb{C}$-linear**, because $B_{\mathrm{std}}$ is complex-linear in each slot, and bijective because $B_{\mathrm{std}}$ is nondegenerate. Its matrix in the basis $e_\mu$ and dual basis $e^\mu$ is $I_4$. Its inverse sends a functional $\lambda=\sum_\mu\lambda_\mu e^\mu$ to the vector $\tilde Q$ with $Q_\mu=\lambda_\mu$.

**The Hermitian identification (complex-antilinear).** The standard Hermitian form $H$ gives the map
$$
\flat_H:\mathbb{C}^{4}\longrightarrow(\mathbb{C}^{4})^{*},
\qquad
\tilde Q\longmapsto H(\cdot,\tilde Q).
$$
It is **$\mathbb{C}$-antilinear**: $H(\cdot,\lambda\tilde Q)=\bar\lambda H(\cdot,\tilde Q)$. It is bijective and is an identification of the carrier with the dual only after the conjugate dual is admitted.

**The conjugate dual.** The conjugate vector space $\overline{\mathbb{C}^{4}}$ has the same abelian group and scalar multiplication $\lambda\cdot\tilde Q=\bar\lambda\tilde Q$. A complex-antilinear map $\mathbb{C}^{4}\to(\mathbb{C}^{4})^{*}$ is the same thing as a complex-linear map $\overline{\mathbb{C}^{4}}\to(\mathbb{C}^{4})^{*}$. Thus
$$
H:\mathbb{C}^{4}\cong_{\mathbb{R}}\overline{\mathbb{C}^{4}}\longrightarrow(\mathbb{C}^{4})^{*}
$$
is the complex-linear identification from the conjugate carrier to the dual.

**Do not confuse the two.** $B_{\mathrm{std}}$ gives a linear isomorphism $\mathbb{C}^{4}\to(\mathbb{C}^{4})^{*}$; $H$ gives an antilinear identification of $\mathbb{C}^{4}$ with the dual (equivalently a linear identification of the conjugate carrier with the dual). They are different maps and agree only on the real span where the coefficients are real.

## Transpose, Adjoint and the Conjugate Dual

**Transpose.** For a complex-linear operator $A:\mathbb{C}^{4}\to\mathbb{C}^{4}$, its **transpose** $A^{\mathsf T}$ is the operator on the dual defined by
$$
(A^{\mathsf T}\lambda)(\tilde Q)=\lambda(A\tilde Q).
$$
In the dual basis, the matrix of $A^{\mathsf T}$ is the transpose of the matrix of $A$.

**Adjoint.** Once $H$ is fixed, the **Hermitian adjoint** $A^{\dagger}$ of $A$ is the unique operator with
$$
H(A\tilde Q,\tilde R)=H(\tilde Q,A^{\dagger}\tilde R).
$$
In the coefficient basis, $A^{\dagger}$ has matrix $\overline{A^{\mathsf T}}$. The adjoint depends on $H$; the transpose does not.

**Conjugate dual.** The conjugate dual $\overline{(\mathbb{C}^{4})^{*}}$ is the space of complex-antilinear functionals; it is where the Hermitian identification naturally lands if one keeps the carrier on the left. The natural pairing extends to the conjugate dual by $\langle\bar\lambda,\tilde Q\rangle=\overline{\lambda(\tilde Q)}$.

**Matrices of sesquilinear forms.** A sesquilinear form $S$ is determined by its Gram matrix $G_{\mu\nu}=S(e_\mu,e_\nu)$; the form is $S(\tilde Q,\tilde R)=Q^{\mathsf T}G\bar R$ (with the convention that the first slot is linear and the second conjugate-linear). The Hermitian forms correspond to Hermitian matrices $G=G^{\dagger}$, a real subspace of real dimension $16$; the complex-bilinear forms correspond to arbitrary complex matrices, of complex dimension $16$. The general theory is *The Sesquilinear Forms on $\mathbb{C}^{4}$*.

## The Dual Basis and the Coordinate Functionals

The coordinate functionals $e^\mu$ are the components of the natural pairing:
$$
Q_\mu=\langle e^\mu,\tilde Q\rangle .
$$
The standard bilinear form expresses the same coordinate as
$$
B_{\mathrm{std}}(e_\mu,\tilde Q)=Q_\mu,
$$
and the Hermitian form expresses the conjugate coordinate as
$$
H(\tilde Q,e_\mu)=Q_\mu,\qquad H(e_\mu,\tilde Q)=\overline{Q_\mu}.
$$
These three formulas are the reason the dual, the bilinear form and the Hermitian form appear together in the operator articles; they are not three different pairings but the natural pairing read through two identifications.

## Summary

- The dual $(\mathbb{C}^{4})^{*}$ has basis $e^t,e^x,e^y,e^z$ dual to $e_t,\vec e_x,\vec e_y,\vec e_z$, and the natural pairing $\langle\lambda,\tilde Q\rangle=\lambda(\tilde Q)$.
- $B_{\mathrm{std}}$ gives a $\mathbb{C}$-linear isomorphism $\mathbb{C}^{4}\to(\mathbb{C}^{4})^{*}$; $H$ gives a $\mathbb{C}$-antilinear identification with the dual, equivalently a linear identification of the conjugate carrier with the dual.
- Transpose is defined by the natural pairing and is independent of $H$; the Hermitian adjoint is defined by $H$ and depends on it.
- The conjugate dual carries the antilinear functionals and is the natural target of the Hermitian identification.
- No product is used.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $(\mathbb{C}^{4})^{*}$ | the complex dual of the carrier |
| $e^\mu$ | the dual basis, $e^\mu(e_\nu)=\delta^\mu{}_\nu$ |
| $\langle\lambda,\tilde Q\rangle$ | the natural pairing |
| $\flat_B$ | the $\mathbb{C}$-linear identification from $B_{\mathrm{std}}$ |
| $\flat_H$ | the $\mathbb{C}$-antilinear identification from $H$ |
| $\overline{\mathbb{C}^{4}}$ | the conjugate carrier |
| $A^{\mathsf T},A^{\dagger}$ | transpose and Hermitian adjoint |

Conventions follow *Algebra and Element Conventions* and *Product and Form Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space of the Biquaternion Carrier](the-complex-four-dimensional-space-of-the-biquaternion-carrier.html), for the carrier and coordinates.
- [The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier](the-standard-hermitian-and-bilinear-forms-on-the-biquaternion-carrier.html), for $H$ and $B_{\mathrm{std}}$.
- [The Dual of $\mathbb{C}^{4}$ and the Sesquilinear Pairing](the-dual-of-c4-and-the-sesquilinear-pairing.html), for the C4 treatment.
- [The Sesquilinear Forms on $\mathbb{C}^{4}$](the-sesquilinear-forms-on-c4.html), for the general sesquilinear forms.
