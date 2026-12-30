# __Dual-Quaternion Space__

## Introduction

The dual quaternion algebra is the quaternion algebra extended by a central square-zero element. It is the carrier of the rigid motions of space: a rotation and a translation are one element, and the group of unit elements is the double cover of $SE(3)$. This article fixes the space and the notation. The algebra is eight-dimensional over $\mathbb{R}$; the products, the norm and the geometry are the subjects of the other articles of the category.

The dual numbers are from *Dual-Numbers Algebra*; the quaternions, their basis and their norm are from *Quaternion Algebra* and *Norm and Invertibility in the Quaternion Algebra*. Nothing owned by those articles is re-derived.

## The Algebra

**Definition.** The **dual numbers** are $\mathbb{C}_{\mathrm{dln}}=\mathbb{R}[\varepsilon]/(\varepsilon^2)$. The **dual quaternion algebra** is
$$
\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}\otimes_{\mathbb{R}}\mathbb{C}_{\mathrm{dln}}=\mathbb{H}[\varepsilon]/(\varepsilon^2),
$$
with $\varepsilon$ central and $\varepsilon^2=0$. The basis is
$$
1,\quad e_1,\quad e_2,\quad e_3,\quad \varepsilon,\quad \varepsilon e_1,\quad \varepsilon e_2,\quad \varepsilon e_3,
$$
where $e_1,e_2,e_3$ are the quaternion units, $e_k^2=-1$ and $e_1e_2=e_3$ cyclically. A general element is
$$
q=q_0+\varepsilon q_1,\qquad q_0,q_1\in\mathbb{H},
$$
and is written in coordinates
$$
q=(q_{0t}+\varepsilon q_{1t})1+(q_{0x}+\varepsilon q_{1x})e_1+(q_{0y}+\varepsilon q_{1y})e_2+(q_{0z}+\varepsilon q_{1z})e_3 .
$$

**Definition.** The **primary part** of $q$ is $q_0$, the **dual part** is $q_1$. The **scalar**, **vector**, **dual-scalar** and **dual-vector** parts are the components of $q_0$ and $q_1$ in the quaternion decomposition $\mathbb{H}=\mathbb{R}1\oplus\mathbb{R}^3$:
$$
q=(a+\varepsilon a')1+(v+\varepsilon v'),\qquad a,a'\in\mathbb{R},\quad v,v'\in\mathbb{R}^3 .
$$

**Proposition (the radical).** The set $\varepsilon\mathbb{H}=\{\varepsilon q_1:q_1\in\mathbb{H}\}$ is a two-sided ideal, has square zero, and is the radical of the algebra. The quotient is
$$
\mathbb{C}_{\mathrm{dln}}\mathbb{H}/(\varepsilon)\cong\mathbb{H}.
$$

*Proof.* The element $\varepsilon$ is central and $\varepsilon^2=0$, so $\varepsilon\mathbb{H}$ is an ideal and $(\varepsilon\mathbb{H})^2=0$. The map $q_0+\varepsilon q_1\mapsto q_0$ is a surjective ring homomorphism with kernel $\varepsilon\mathbb{H}$, hence the quotient is $\mathbb{H}$. The ideal $\varepsilon\mathbb{H}$ is nilpotent, and the quotient $\mathbb{H}$ is simple; every proper ideal meets $\mathbb{H}$ trivially, since $\mathbb{H}$ is a division algebra, hence lies in $\varepsilon\mathbb{H}$. The radical is $\varepsilon\mathbb{H}$.

**Remark.** The algebra is **not** the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, whose central scalar is the complex unit $i$ with $i^2=-1$; it is **not** the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$, which is commutative; it is **not** the quaternion algebra $\mathbb{H}$, which is four-dimensional. The nilpotent $\varepsilon$ is the whole distinction.

## The Subspaces

**Proposition.** The following subsets are $\mathbb{R}$-subspaces of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$:

| Subspace | Description | Dimension |
|---|---|---|
| $\mathbb{H}$ | the primary part, $q_1=0$ | $4$ |
| $\varepsilon\mathbb{H}$ | the dual part, $q_0=0$, the radical | $4$ |
| $\mathbb{R}1\oplus\mathbb{R}\varepsilon$ | the dual scalars | $2$ |
| $\mathbb{R}^3\oplus\varepsilon\mathbb{R}^3$ | the dual vectors | $6$ |

The primary and dual parts give the direct sum $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}\oplus\varepsilon\mathbb{H}$ of vector spaces, and $\varepsilon\mathbb{H}$ is not a direct summand as an algebra.

*Proof.* The direct sum is the decomposition $q=q_0+\varepsilon q_1$; the dimensions are those of the quaternion vector spaces; $\varepsilon\mathbb{H}$ is an ideal and not a subalgebra with identity, so it is not an algebra direct summand.

## Remark on the Convention

The nilpotent generator of the dual numbers is $\varepsilon$, with $\varepsilon^2=0$. The quaternion units are $e_1,e_2,e_3$, with $e_1e_2=e_3$ cyclic. The corpus reserves $i$ for the complex imaginary unit, occurring here only as the scalar imaginary of Fourier kernels, and $\vec u_{\mathrm r}$ for the reduced-biquaternion axis; the quaternion units are not written $i,j,k$. The quaternion conjugation on $\mathbb{H}$ is written $\bar q$, and the inner product is $B(p,q)=\operatorname{Sc}(\bar p q)$; the norm is $\langle q\rangle=q\bar q$.

## Summary

The dual quaternion algebra $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}[\varepsilon]/(\varepsilon^2)$ is the eight-dimensional real algebra with basis the four quaternion units and their $\varepsilon$ multiples. An element is $q=q_0+\varepsilon q_1$ with $q_0,q_1\in\mathbb{H}$, its primary and dual parts. The ideal $\varepsilon\mathbb{H}$ is the radical, has square zero, and has quotient $\mathbb{H}$. The dual quaternion algebra is distinct from $\mathbb{H}$, $\mathbb{B}$ and $\mathbb{B}_{\mathrm{red}}$: it has the central nilpotent $\varepsilon$ and no complex scalar.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{dln}}=\mathbb{R}[\varepsilon]/(\varepsilon^2)$ | Dual numbers, $\varepsilon^2=0$ |
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}[\varepsilon]/(\varepsilon^2)$ | Dual quaternion algebra, real dimension $8$ |
| $q=q_0+\varepsilon q_1$ | Dual quaternion, $q_0,q_1\in\mathbb{H}$ |
| $q_0$, $q_1$ | Primary and dual parts |
| $\varepsilon\mathbb{H}$ | Radical, the dual part |
| $1,e_1,e_2,e_3$ | Quaternion units, $e_k^2=-1$, $e_1e_2=e_3$ cyclic |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995), for the dual quaternion algebra and its Clifford identification.
- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985), and Ladislav Kavan, Steven Collins, Jiří Žára and Carol O'Sullivan, *Dual quaternions for rigid transformation blending* (2006), for the unit conditions and the action.
- John Conway and Derek Smith, *On Quaternions and Octonions* (A K Peters, 2003), for the quaternions and the double covers.
