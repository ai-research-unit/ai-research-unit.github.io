# __The Dual-Quaternion Involutions and Conjugations__

## Introduction

The dual quaternion algebra has three involutions: the quaternion conjugation on the coefficients, the dual conjugation $\varepsilon\mapsto-\varepsilon$, and their product. This article defines them, records their fixed subspaces and states the relation with the involution of the degenerate Clifford algebra.

## The Involutions

**Definition.** For $q=q_0+\varepsilon q_1$:
- the **quaternion conjugation** is $q^{c}=\bar q_0+\varepsilon\bar q_1$, where $\bar q_0,\bar q_1$ are the quaternion conjugates;
- the **dual conjugation** is $q^{\varepsilon}=q_0-\varepsilon q_1$;
- the **combined conjugation** is $q^{\dagger}=\bar q_0-\varepsilon\bar q_1$;
- the **identity** is $\operatorname{id}(q)=q$.

Each is an $\mathbb{R}$-linear involution: $(q^{c})^{c}=q$, $(q^{\varepsilon})^{\varepsilon}=q$, $(q^{\dagger})^{\dagger}=q$.

**Proposition (the group).** The four maps form a group under composition, isomorphic to $\mathbb{Z}_2\times\mathbb{Z}_2$:
$$
q^{\dagger}=q^{c\varepsilon}=q^{\varepsilon c},\qquad
\operatorname{id}=c^2=\varepsilon^2=\dagger^2 .
$$

*Proof.* The two conjugations commute, since $\bar q$ and $\varepsilon$ act on different variables, and each squares to the identity. The products are as displayed.

## Fixed Subspaces

**Proposition.** The fixed $\mathbb{R}$-subspaces are:

| Involution | Fixed subspace | Dimension |
|---|---|---|
| $\operatorname{id}$ | $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ | $8$ |
| $c$ | $\mathbb{R}1\oplus\varepsilon\mathbb{R}1$ | $2$ |
| $\varepsilon$ | $\mathbb{H}$ | $4$ |
| $\dagger$ | $\mathbb{R}1\oplus\varepsilon\mathbb{R}^3$ | $4$ |

*Proof.* The quaternion conjugation fixes the real scalars on each coefficient, so $c$ fixes the dual scalars. The dual conjugation fixes $q_1=0$, namely $\mathbb{H}$. The combined conjugation fixes $q_0=\bar q_0$ and $q_1=-\bar q_1$. The first condition gives $q_0\in\mathbb{R}1$. In the quaternion algebra a vector part satisfies $\bar v=-v$, so $q_1=-\bar q_1$ holds exactly when $q_1\in\mathbb{R}^3$. Hence the fixed subspace is $\{a1+\varepsilon v:a\in\mathbb{R},v\in\mathbb{R}^3\}$, of dimension four.

## The Relation with the Clifford Involution

**Proposition.** Under the identification $\mathbb{C}_{\mathrm{dln}}\mathbb{H}\cong\mathrm{Cl}^0_{3,0,1}$ of *Projective Geometric Algebra and Dual Quaternions*, the quaternion conjugation $c$ is the reversion of the Clifford algebra (and coincides with the Clifford conjugation on the even part), the dual conjugation is the sign reversal of the null generator $e_0\mapsto-e_0$, and the combined conjugation $\dagger$ is their composite.

*Proof.* The even part of $\mathrm{Cl}_{3,0,1}$ is spanned by $1$, the bivectors $e_2e_3,e_3e_1,e_1e_2$, the products $e_0e_1,e_0e_2,e_0e_3$ and the nilpotent volume element $\omega=e_1e_2e_3e_0$; the quaternion units are the Euclidean bivectors and $\varepsilon$ corresponds to $\omega$. Reversion reverses every product, sending each Euclidean bivector to its negative, $e_0e_k\mapsto e_ke_0=-e_0e_k$, and fixing the four-blade $\omega$. On the dual quaternion coordinates this is $\bar q_0+\varepsilon\bar q_1$. The sign reversal $e_0\mapsto-e_0$ fixes the Euclidean bivectors and negates $e_0e_k$ and $\omega$, which is $q_0-\varepsilon q_1$. Their composite is $\bar q_0-\varepsilon\bar q_1$.

## Summary

The dual quaternion algebra has the Klein four group of involutions $\{\operatorname{id},c,\varepsilon,\dagger\}$. The fixed subspaces are the whole algebra, the dual scalars of dimension two, the primary quaternions of dimension four, and the subspace $\{a1+\varepsilon v\}$ of dimension four. Under the Clifford identification, $c$ is reversion, $\varepsilon$ is the sign reversal of the null generator, and $\dagger$ is their composite.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $q^c=\bar q_0+\varepsilon\bar q_1$ | Quaternion conjugation |
| $q^\varepsilon=q_0-\varepsilon q_1$ | Dual conjugation |
| $q^\dagger=\bar q_0-\varepsilon\bar q_1$ | Combined conjugation |
| $\mathrm{Cl}^0_{3,0,1}$ | Even part of the degenerate Clifford algebra |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Leo Dorst, Daniel Fontijne and Stephen Mann, *Geometric Algebra for Computer Science* (Morgan Kaufmann, 2007), for the degenerate Clifford algebra and its even part.
