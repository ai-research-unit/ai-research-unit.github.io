# __The Exterior Square and the Symplectic Form on $\mathbb{C}^{2}$__

## Introduction

This article treats the exterior square $\Lambda^{2}\mathbb C^{2}$, the exterior algebra $\Lambda^{\ast}\mathbb C^{2}$, the identification of $\Lambda^{2}\mathbb C^{2}$ with the alternating forms, and the symplectic form $\omega=dQ_{1}\wedge dQ_{2}$ on $\mathbb C^{2}$. It records the one-dimensionality of $\Lambda^{2}$, the determinant as the induced action on $\Lambda^{2}$, the symplectic group and the comparison with $\mathbb C^{3}$. The space is *The Complex Two-Dimensional Space*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$*; the groups are *The Classical Groups of $\mathbb{C}^{2}$*. The general theory is *Exterior Algebra* and *Symplectic Geometry*.

**$\Lambda^{2}\mathbb C^{2}$ is one-dimensional, spanned by $e_{1}\wedge e_{2}$; every linear operator acts on it by its determinant. The symplectic form $\omega(U,V)=U_{1}V_{2}-U_{2}V_{1}$ is the unique alternating $2$-form up to scalar, is preserved by $\mathrm{SL}_{2}(\mathbb C)$, and changes sign under multiplication by $i$.**

## The Exterior Square and the Exterior Algebra

**The exterior square has dimension $1$ and the exterior algebra has dimensions $1,2,1$.**

**Definition.** The **exterior square** is $\Lambda^{2}\mathbb C^{2}=(\mathbb C^{2}\otimes\mathbb C^{2})/\langle v\otimes v\rangle$, spanned by $e_{1}\wedge e_{2}$; the **exterior algebra** is $\Lambda^{\ast}\mathbb C^{2}=\bigoplus_{k=0}^{2}\Lambda^{k}\mathbb C^{2}$, with dimensions $1,2,1$.

**Proposition (basis and determinant).** For $U=U_{1}e_{1}+U_{2}e_{2}$ and $V=V_{1}e_{1}+V_{2}e_{2}$,
$$
U\wedge V=(U_{1}V_{2}-U_{2}V_{1})\,e_{1}\wedge e_{2}.
$$
For $T\in\operatorname{End}_{\mathbb C}(\mathbb C^{2})$, the induced map $\Lambda^{2}T$ is multiplication by $\det T$; hence the determinant is the scalar by which $T$ acts on the top exterior power.

*Proof.* Expand by bilinearity and use $e_{1}\wedge e_{1}=e_{2}\wedge e_{2}=0$ and $e_{2}\wedge e_{1}=-e_{1}\wedge e_{2}$. The induced action satisfies $T(e_{1})\wedge T(e_{2})=(\det T)e_{1}\wedge e_{2}$.

**Proposition (duality).** The evaluation pairing $\Lambda^{2}\mathbb C^{2}\times\Lambda^{2}(\mathbb C^{2})^{\ast}\to\mathbb C$ is nondegenerate; the area form $\omega$ corresponds to $e_{1}\wedge e_{2}$ under the identification $\Lambda^{2}(\mathbb C^{2})^{\ast}\cong\mathbb C\,\omega$.

*Proof.* Both spaces are one-dimensional and $\omega(e_{1},e_{2})=1\neq0$, so the pairing is perfect.

## The Symplectic Form

**The form $\omega$ is nondegenerate and alternating; its stabiliser is the special linear group.**

**Definition.** The **symplectic form** on $\mathbb C^{2}$ is
$$
\omega(U,V)=U_{1}V_{2}-U_{2}V_{1}=U^{\mathsf T}J_{0}V,\qquad J_{0}=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

**Theorem (properties).** $\omega$ is bilinear, alternating ($\omega(U,U)=0$), and nondegenerate. Under $J(Q)=iQ$ it satisfies
$$
\omega(JU,V)=i\,\omega(U,V),\qquad \omega(JU,JV)=-\omega(U,V).
$$
The group of complex-linear maps preserving $\omega$ is
$$
\operatorname{Sp}(\mathbb C^{2})=\{A\in\mathrm{GL}_{2}(\mathbb C):A^{\mathsf T}J_{0}A=J_{0}\}=\mathrm{SL}_{2}(\mathbb C).
$$

*Proof.* Alternation and nondegeneracy follow from the matrix $J_{0}$. The scalar identity gives $\omega(iU,V)=i\omega(U,V)$ and $\omega(iU,iV)=i^{2}\omega(U,V)=-\omega(U,V)$. For the stabiliser, $A^{\mathsf T}J_{0}A=(\det A)J_{0}$, so the condition is $\det A=1$.

## Summary

- $\Lambda^{2}\mathbb C^{2}$ is one-dimensional, spanned by $e_{1}\wedge e_{2}$; $\Lambda^{\ast}\mathbb C^{2}$ has dimensions $1,2,1$, and $\Lambda^{2}T$ is multiplication by $\det T$.
- $\omega(U,V)=U_{1}V_{2}-U_{2}V_{1}$ is the unique alternating $2$-form up to scalar, nondegenerate, with $\omega(JU,V)=i\omega(U,V)$ and $\omega(JU,JV)=-\omega(U,V)$.
- The symplectic group preserving the complex form $\omega$ is $\operatorname{Sp}(\mathbb C^{2})=\mathrm{SL}_{2}(\mathbb C)$.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the carrier.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c2.html), for the alternating forms.
- [The Classical Groups of $\mathbb{C}^{2}$](the-classical-groups-of-c2.html), for $\mathrm{SL}_{2}(\mathbb C)$.
- *Exterior Algebra*, for the general theory.
