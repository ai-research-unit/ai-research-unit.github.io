# __Introduction to the Dual-Quaternion Algebra__

## Introduction

This article states what the dual quaternion algebra is, how it is built from the quaternions and the dual numbers, and where it sits among the quaternion-derived algebras. It is the entry point of the category; the vector-space description is *Dual-Quaternion Space*, and the products are *The Dual-Quaternion Product and Its Two Parts*.

## The Construction

**Definition.** The dual quaternion algebra is the tensor product
$$
\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}\otimes_{\mathbb{R}}\mathbb{C}_{\mathrm{dln}},
$$
where $\mathbb{H}$ is the quaternion algebra and $\mathbb{C}_{\mathrm{dln}}=\mathbb{R}[\varepsilon]/(\varepsilon^2)$ is the dual-number algebra. Equivalently it is the quotient
$$
\mathbb{C}_{\mathrm{dln}}\mathbb{H}\cong\mathbb{H}[\varepsilon]/(\varepsilon^2),
$$
the polynomial ring in one central indeterminate modulo $\varepsilon^2$.

**Proposition (universal property).** Let $A$ be an associative unital $\mathbb{R}$-algebra and let $\varphi:\mathbb{H}\to A$ and $\eta\in A$ be such that $\varphi$ is an algebra homomorphism and $\eta$ is central in $A$ with $\eta^2=0$. Then there is a unique algebra homomorphism $\Phi:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to A$ extending $\varphi$ and sending $\varepsilon\mapsto\eta$.

*Proof.* The map $\sum_k q_k\otimes\varepsilon^k\mapsto\varphi(q_0)+\varphi(q_1)\eta$ is well defined because $\eta^2=0$; additivity and multiplicativity follow from centrality of $\eta$; uniqueness follows because the algebra is spanned by $\mathbb{H}$ and $\varepsilon\mathbb{H}$.

**Corollary.** $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is the universal associative algebra over $\mathbb{H}$ with a central square-zero element, and every $\mathbb{R}$-algebra endomorphism of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ fixes $\varepsilon$ and is determined by its restriction to $\mathbb{H}$.

## The Multiplication

For $p=p_0+\varepsilon p_1$ and $q=q_0+\varepsilon q_1$,
$$
pq=p_0q_0+\varepsilon(p_0q_1+p_1q_0),
$$
since $\varepsilon^2=0$. The product is not commutative: $e_1e_2=e_3$ while $e_2e_1=-e_3$. It is associative because the algebra is a quotient of the polynomial ring in a central indeterminate over the associative algebra $\mathbb{H}$.

**Proposition (the tower of subalgebras).**
$$
\mathbb{R}\subset\mathbb{H}\subset\mathbb{C}_{\mathrm{dln}}\mathbb{H},
\qquad
\mathbb{R}\subset\mathbb{C}_{\mathrm{dln}}\subset\mathbb{C}_{\mathrm{dln}}\mathbb{H},
$$
and the two intermediate subalgebras intersect in $\mathbb{R}$. The algebra is eight-dimensional over $\mathbb{R}$, four-dimensional over $\mathbb{C}_{\mathrm{dln}}$, and has no proper two-sided ideal except $(0)$, $\varepsilon\mathbb{H}$ and the whole algebra.

*Proof.* The intersections and dimensions follow from the bases; the ideals are stated in *The Ideal and the Radical of the Dual-Quaternion Algebra* and proved there.

## The Name

**Remark.** The name is not interchangeable with its neighbours. The quaternion algebra $\mathbb{H}$ is a division algebra of dimension four and carries rotations alone. The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ adjoins the complex unit $i$ with $i^2=-1$; it is simple and isomorphic to $M_2(\mathbb{C})$. The reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ is commutative and has two idempotent lines of zero divisors. The dual quaternion algebra has the central nilpotent $\varepsilon$ with $\varepsilon^2=0$, has the radical $\varepsilon\mathbb{H}$, and has the quotient $\mathbb{H}$. No complex scalar occurs.

## Summary

$\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}\otimes_{\mathbb{R}}\mathbb{C}_{\mathrm{dln}}=\mathbb{H}[\varepsilon]/(\varepsilon^2)$ is the universal quaternion algebra with a central square-zero element, of real dimension eight, with multiplication $pq=p_0q_0+\varepsilon(p_0q_1+p_1q_0)$. It contains $\mathbb{H}$ and $\mathbb{C}_{\mathrm{dln}}$ as subalgebras intersecting in $\mathbb{R}$, has the radical $\varepsilon\mathbb{H}$ and the quotient $\mathbb{H}$, and is distinct from $\mathbb{H}$, $\mathbb{B}$ and $\mathbb{B}_{\mathrm{red}}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{dln}}$ | Dual numbers, unit $\varepsilon$, $\varepsilon^2=0$ |
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ | Dual quaternion algebra |
| $q=q_0+\varepsilon q_1$ | Element, $q_0,q_1\in\mathbb{H}$ |
| $\varepsilon\mathbb{H}$ | Radical |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- John Conway and Derek Smith, *On Quaternions and Octonions* (A K Peters, 2003).
