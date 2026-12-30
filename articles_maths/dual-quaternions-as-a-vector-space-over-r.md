# __Dual Quaternions as a Vector Space over $\mathbb{R}$__

## Introduction

The dual quaternion algebra is an eight-dimensional real vector space. This article fixes its coordinates, its filtration, its quotient and the linear maps defined by the units, and leaves the algebra structure to the companion articles.

## Coordinates and Filtration

**Definition.** In the basis $(1,e_1,e_2,e_3,\varepsilon,\varepsilon e_1,\varepsilon e_2,\varepsilon e_3)$ a dual quaternion is
$$
q=\sum_{k=0}^{3}a_k e_k+\varepsilon\sum_{k=0}^{3}b_k e_k,
\qquad a_k,b_k\in\mathbb{R},\quad e_0=1.
$$
The eight real numbers $(a_0,a_1,a_2,a_3,b_0,b_1,b_2,b_3)$ are its **real coordinates**.

**Proposition (the filtration).** The subspaces
$$
0\subset\varepsilon\mathbb{H}\subset\mathbb{C}_{\mathrm{dln}}\mathbb{H}
$$
form a two-step filtration with $\varepsilon\mathbb{H}$ of dimension four and quotient $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}\cong\mathbb{H}$ of dimension four. The filtration is not a grading: $\varepsilon\mathbb{H}$ is an ideal and its product with itself is zero, while the quotient is the division algebra $\mathbb{H}$.

*Proof.* The dimensions are those of the bases; the quotient is the map $q_0+\varepsilon q_1\mapsto q_0$ of *Dual-Quaternion Space*. The product of two elements of $\varepsilon\mathbb{H}$ is zero because $\varepsilon^2=0$.

**Proposition (the real and dual coordinates).** The projection $\pi:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to\mathbb{H}$, $\pi(q)=q_0$, is $\mathbb{R}$-linear and surjective with kernel $\varepsilon\mathbb{H}$. There is no $\mathbb{R}$-linear section that is an algebra homomorphism from $\mathbb{H}$ to the dual part; the section $q_0\mapsto q_0$ is a section as vector spaces and identifies $\mathbb{H}$ with the primary part.

*Proof.* The map is linear and surjective; the identification of the primary part with $\mathbb{H}$ is the inclusion. An algebra homomorphism into $\varepsilon\mathbb{H}$ would send $1$ to an element of square zero, impossible unless it is zero, so no such section exists.

## Linear Maps of the Units

**Definition.** Left multiplication by $e_k$ and by $\varepsilon e_k$ are $\mathbb{R}$-linear maps of the eight-dimensional space. In the basis above,
$$
L_{e_k}=\begin{pmatrix}L^{(4)}_{e_k}&0\\0&L^{(4)}_{e_k}\end{pmatrix},
\qquad
L_{\varepsilon e_k}=\begin{pmatrix}0&0\\L^{(4)}_{e_k}&0\end{pmatrix},
$$
where $L^{(4)}_{e_k}$ is the left multiplication of the quaternion algebra in the basis $(1,e_1,e_2,e_3)$, and the blocks are $4\times4$.

*Proof.* The product formula $e_k(q_0+\varepsilon q_1)=e_kq_0+\varepsilon e_kq_1$ gives the first matrix; $(\varepsilon e_k)(q_0+\varepsilon q_1)=\varepsilon e_kq_0$ gives the second, whose lower-left block is $L^{(4)}_{e_k}$ and whose other blocks vanish.

**Corollary.** The left regular representation of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ on itself is the algebra of matrices of the form
$$
\begin{pmatrix}A&0\\B&A\end{pmatrix},
\qquad A,B\in L(\mathbb{H})\subset M_4(\mathbb{R}),
$$
where $L(\mathbb{H})$ is the four-dimensional left-regular algebra of the quaternions.

## Summary

The dual quaternion algebra is $\mathbb{R}^8$ with the basis of the quaternion units and their $\varepsilon$ multiples, the filtration $0\subset\varepsilon\mathbb{H}\subset\mathbb{C}_{\mathrm{dln}}\mathbb{H}$, and the quotient $\mathbb{H}$. The left multiplications by the units are block matrices with the quaternion left-regular $4\times4$ block repeated on the diagonal and a single lower-left block for the $\varepsilon$ generator.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $e_0=1,e_1,e_2,e_3$ | Quaternion basis |
| $a_k,b_k$ | Real and dual coordinates |
| $\varepsilon\mathbb{H}$ | Dual part, dimension $4$ |
| $L^{(4)}_{e_k}$ | Left multiplication on $\mathbb{H}$ |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
