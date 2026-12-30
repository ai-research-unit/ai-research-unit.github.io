# __Dual-Quaternion Element Representations__

## Introduction

A dual quaternion is an element of an eight-dimensional real algebra and admits several faithful descriptions: as eight real coordinates, as a pair of quaternions, as a dual scalar and a dual vector, and as a polynomial of degree one in $\varepsilon$. This article records them and the transitions between them.

## The Representations

**Definition.** For $q=q_0+\varepsilon q_1$ with $q_0=a+v$, $q_1=b+w$, $a,b\in\mathbb{R}$, $v,w\in\mathbb{R}^3$:

1. **Real coordinates:** $(a,v_x,v_y,v_z,b,w_x,w_y,w_z)\in\mathbb{R}^8$.
2. **Pair of quaternions:** $(q_0,q_1)\in\mathbb{H}\times\mathbb{H}$.
3. **Dual scalar and dual vector:** $q=(a+\varepsilon b)1+(v+\varepsilon w)$.
4. **Polynomial:** $q_0+\varepsilon q_1\in\mathbb{H}[\varepsilon]/(\varepsilon^2)$.

**Proposition.** Each map is a bijection onto its image and all four are $\mathbb{R}$-linear isomorphisms onto $\mathbb{R}^8$ in coordinates.

*Proof.* The quaternion basis gives $q_0$ four real coordinates and $q_1$ four; the scalar-vector decomposition of $\mathbb{H}$ gives the third; the polynomial representation is the definition of the algebra. Linear independence of the eight basis elements gives bijectivity.

**Proposition (the transitions).** The pair and the real coordinates are related by
$$
q=(a,b;v,w),\qquad a=\operatorname{Sc}(q_0),\ b=\operatorname{Sc}(q_1),\ v=\operatorname{Vec}(q_0),\ w=\operatorname{Vec}(q_1).
$$
The dual scalar is $a+\varepsilon b$ and the dual vector is $v+\varepsilon w$.

*Proof.* Direct from the quaternion decomposition $\mathbb{H}=\mathbb{R}1\oplus\mathbb{R}^3$.

## Summary

A dual quaternion is represented as eight real coordinates, a pair of quaternions, a dual scalar and dual vector, or a degree-one polynomial in $\varepsilon$; all four descriptions are $\mathbb{R}$-linear isomorphisms onto $\mathbb{R}^8$ in coordinates.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\operatorname{Sc},\operatorname{Vec}$ | Quaternion scalar and vector parts |
| $q=(a+\varepsilon b)1+(v+\varepsilon w)$ | Dual scalar and vector form |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
