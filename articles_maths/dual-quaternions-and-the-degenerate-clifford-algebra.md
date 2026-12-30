# __Dual Quaternions and the Degenerate Clifford Algebra__

## Introduction

The dual quaternion algebra is the even part of the degenerate Clifford algebra of three dimensions with one null generator. This article states the identification and the dictionary between the blades and the dual-quaternion parts; the projective incidence is in *Projective Geometric Algebra and Dual Quaternions*.

## The Identification

**Theorem.** Let $\mathrm{Cl}_{3,0,1}$ be the Clifford algebra of $\mathbb{R}^3$ with one degenerate generator $e_0$ satisfying $e_0^2=0$ and $e_0$ orthogonal to $e_1,e_2,e_3$. Put $\omega=e_1e_2e_3e_0$. Then its even part is
$$
\mathrm{Cl}^0_{3,0,1}\cong\mathbb{C}_{\mathrm{dln}}\mathbb{H},
\qquad
\omega\longleftrightarrow\varepsilon,\qquad
(e_2e_3,e_3e_1,e_1e_2)\longleftrightarrow(e_1,e_2,e_3),
$$
where the $e_1,e_2,e_3$ on the right are the quaternion units of the category.

*Proof.* The even part is spanned by $1$, the Euclidean bivectors $e_2e_3,e_3e_1,e_1e_2$, the products $e_0e_1,e_0e_2,e_0e_3$ and $\omega$. The bivectors satisfy the quaternion relations. The element $\omega$ has square zero, commutes with the even part, and $\omega(e_2e_3)=e_0e_1$, $\omega(e_3e_1)=e_0e_2$, $\omega(e_1e_2)=e_0e_3$; hence the map is an algebra isomorphism.

**Proposition (the dictionary).** The blades correspond as follows:

| $\mathrm{Cl}^0_{3,0,1}$ | $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ |
|---|---|
| $1$ | $1$ |
| $e_2e_3,\ e_3e_1,\ e_1e_2$ | $e_1,\ e_2,\ e_3$ |
| $e_1e_2e_3e_0$ | $\varepsilon$ |
| $e_0e_1,\ e_0e_2,\ e_0e_3$ | $\varepsilon e_1,\ \varepsilon e_2,\ \varepsilon e_3$ |

*Proof.* The products and squares agree in both bases.

## The Involutions

**Proposition.** Under the identification, the reversion is the quaternion conjugation $c$, the sign reversal of the null generator $e_0\mapsto-e_0$ is the dual conjugation $\varepsilon$, and their composite is the combined conjugation $\dagger$.

*Proof.* Reversion reverses every product and sends each Euclidean bivector to its negative, $e_0e_k$ to $-e_0e_k$, and fixes $\omega=e_1e_2e_3e_0$; on the dual quaternion coordinates it is $\bar q_0+\varepsilon\bar q_1$. The sign reversal $e_0\mapsto-e_0$ fixes the Euclidean bivectors and negates $e_0e_k$ and $\omega$, giving $q_0-\varepsilon q_1$. The composite is $\bar q_0-\varepsilon\bar q_1$, as in *The Dual-Quaternion Involutions and Conjugations*.

## Summary

The even part of $\mathrm{Cl}_{3,0,1}$ is the dual quaternion algebra, with the nilpotent volume element $e_1e_2e_3e_0=\varepsilon$ and the quaternion units identified with the Euclidean bivectors. The blades give the eight basis elements; reversion, the sign reversal of $e_0$, and their composite are the three involutions of the dual quaternion algebra.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathrm{Cl}_{3,0,1}$ | Degenerate Clifford algebra, $e_0^2=0$ |
| $\mathrm{Cl}^0_{3,0,1}$ | Even part |
| $\varepsilon=e_1e_2e_3e_0$ | The nilpotent volume element |
| $e_1,e_2,e_3$ | Quaternion units, identified with $e_2e_3,e_3e_1,e_1e_2$ |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Leo Dorst, Daniel Fontijne and Stephen Mann, *Geometric Algebra for Computer Science* (Morgan Kaufmann, 2007).
