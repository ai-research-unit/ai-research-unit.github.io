# __The Dual-Quaternion Product and Its Two Parts__

## Introduction

The product of two dual quaternions is a quaternion product in the primary part and a sum of two quaternion products in the dual part. This article states the formula, the multiplication table, associativity, non-commutativity and the arithmetic count.

## The Formula

**Definition.** For $p=p_0+\varepsilon p_1$ and $q=q_0+\varepsilon q_1$,
$$
pq=p_0q_0+\varepsilon(p_0q_1+p_1q_0).
$$
The **primary part** of $pq$ is $p_0q_0$ and the **dual part** is $p_0q_1+p_1q_0$.

**Proposition (the multiplication table).** In the basis $1,e_1,e_2,e_3,\varepsilon,\varepsilon e_1,\varepsilon e_2,\varepsilon e_3$,
$$
e_ie_j=\begin{cases}-1,&i=j,\\ e_k,&(i,j,k)\text{ cyclic},\\ -e_k,&(i,j,k)\text{ anticyclic},\end{cases}
\qquad
(\varepsilon e_i)(\varepsilon e_j)=0,
$$
and $\varepsilon$ commutes with every basis element.

*Proof.* The quaternion rules give the first display; $\varepsilon^2=0$ gives $(\varepsilon e_i)(\varepsilon e_j)=\varepsilon^2e_ie_j=0$; and $\varepsilon$ is central by construction.

**Proposition (associativity).** The product is associative: $(pq)r=p(qr)$.

*Proof.* The algebra is the quotient of the polynomial ring $\mathbb{H}[\varepsilon]$ by the two-sided ideal $(\varepsilon^2)$, hence associative. Directly, the primary part of both sides is $p_0q_0r_0$ and the dual part is $p_0q_0r_1+p_0q_1r_0+p_1q_0r_0$.

**Proposition (non-commutativity).** The product is not commutative: $e_1e_2=e_3$ while $e_2e_1=-e_3$.

**Proposition (the arithmetic count).** A general dual-quaternion product uses three quaternion products, $3\cdot4=12$ dual multiplications or $48$ real multiplications; the quaternion product has the bilinear reduction to $8$ real multiplications, which gives $24$ real multiplications for the pair. The storage is eight real numbers per element, or four dual numbers.

*Proof.* The primary product is one quaternion product; the dual part is the sum of two quaternion products; each quaternion product is four complex-equivalent real products; the bilinear count is standard.

## The Two Parts

**Proposition.** The map $\pi:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to\mathbb{H}$, $\pi(q)=q_0$, is an algebra homomorphism with kernel $\varepsilon\mathbb{H}$. For $q=\varepsilon q_1$ and $p=p_0+\varepsilon p_1$,
$$
pq=\varepsilon p_0q_1,\qquad qp=\varepsilon q_1p_0.
$$

*Proof.* The primary part of a product is the product of the primary parts; the formula for the products with a pure dual element follows from $\varepsilon^2=0$.

**Corollary (the two-component product rule).** The pair $(q_0,q_1)$ multiplies by
$$
(p_0,p_1)(q_0,q_1)=(p_0q_0,\;p_0q_1+p_1q_0).
$$

## Summary

The dual-quaternion product is $pq=p_0q_0+\varepsilon(p_0q_1+p_1q_0)$; it is associative, non-commutative, and uses three quaternion products. The primary part is a quotient $\mathbb{H}$ and the dual part is an $\mathbb{H}$-bimodule of square zero.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $pq=p_0q_0+\varepsilon(p_0q_1+p_1q_0)$ | The product |
| $p_0,q_0$ | Primary parts |
| $p_1,q_1$ | Dual parts |
| $\varepsilon\mathbb{H}$ | Radical |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- John Conway and Derek Smith, *On Quaternions and Octonions* (A K Peters, 2003).
