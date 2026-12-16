# __Operator Correlation Bounds and the Bell Inequality__

----> <a href="../articles_physics_simplified/operator-correlation-bounds-and-the-bell-inequality_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article is an exercise in operator algebra. Let $H_A,H_B$ be complex Hilbert spaces (finite-dimensional or not), let $B(H_A)$ and $B(H_B)$ be the algebras of bounded operators, and let $\omega$ be a state on the algebra of operators on $H_A\otimes H_B$: a linear functional with $\omega(I)=1$ and $\omega(X^*X)\ge0$ for every $X$. For self-adjoint operators $A\in B(H_A)$ and $B\in B(H_B)$, the number $\omega(A\otimes B)$ is the **correlation** of $A$ and $B$ in the state $\omega$.

The CHSH expression is the linear combination

$$
S=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1),
$$

with two self-adjoint operators on each factor. Two bounds are proved: the **commutative bound** $2$, for a correlation functional that factorises through a probability space (equivalently a state on a commutative algebra), and the **operator bound** $2\sqrt2$, for arbitrary self-adjoint unitaries on $H_A$ and $H_B$. The second bound uses only the Hilbert-space involution and the norm identity $\|X^*X\|=\|X\|^2$; it holds in every dimension, finite or infinite. The article then records the operator-algebraic form of the continuous-variable case: bounded functions of canonical position and momentum operators on $L^2(\mathbb R)$, which are unbounded but whose bounded functions satisfy the same hypotheses. No physical interpretation, no model of an experiment and no hidden-variable theory is assumed; the commutative bound is simply the bound for states on a commutative algebra.

## The CHSH Expression and the Commutative Bound

**Definition.** Let $H_A,H_B$ be complex Hilbert spaces and let $A_0,A_1\in B(H_A)$ and $B_0,B_1\in B(H_B)$ be self-adjoint contractions, $\|A_i\|\le1$, $\|B_j\|\le1$. The **CHSH operator** is

$$
S=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1)\in B(H_A\otimes H_B),
$$

and for a state $\omega$ on $B(H_A\otimes H_B)$ the **CHSH value** is $\omega(S)$.

**Theorem (commutative bound).** Suppose the four operators are elements of a commutative unital $C^*$-algebra and let $\omega$ be a state on it. Then

$$
\lvert\omega\bigl(A_0(B_0+B_1)+A_1(B_0-B_1)\bigr)\rvert\le2.
$$

*Proof.* A state on a commutative unital $C^*$-algebra is integration against a probability measure on its character space (the Gelfand representation), so it is enough to prove the pointwise inequality

$$
\lvert a_0(b_0+b_1)+a_1(b_0-b_1)\rvert\le2
$$

for real numbers $a_0,a_1,b_0,b_1\in[-1,1]$. For fixed $b_0,b_1$,

$$
\lvert a_0(b_0+b_1)+a_1(b_0-b_1)\rvert
\le\lvert b_0+b_1\rvert+\lvert b_0-b_1\rvert
=2\max\{\lvert b_0\rvert,\lvert b_1\rvert\}\le2,
$$

using the identity $\lvert x+y\rvert+\lvert x-y\rvert=2\max\{\lvert x\rvert,\lvert y\rvert\}$. Integration preserves the inequality. $\square$

The commutative bound is attained: take $a_0=b_0=1$ and $a_1=b_1=1$, when the expression equals $a_0(b_0+b_1)+a_1(b_0-b_1)=2+0=2$. In the noncommutative setting the bound is not the same, as the next theorem shows.

## The Operator Bound

**Theorem (operator bound, Tsirelson).** Let $A_0,A_1\in B(H_A)$ and $B_0,B_1\in B(H_B)$ be self-adjoint unitaries,

$$
A_i^*=A_i,\quad A_i^2=I_{H_A},\qquad B_j^*=B_j,\quad B_j^2=I_{H_B}.
$$

Then the CHSH operator satisfies

$$
\|S\|\le2\sqrt2,
$$

where $\|S\|$ is the operator norm on $B(H_A\otimes H_B)$. Consequently $\lvert\omega(S)\rvert\le2\sqrt2$ for every state $\omega$.

*Proof.* Put $C=B_0+B_1$ and $D=B_0-B_1$. Since $B_0B_1+B_1B_0$ cancels in the squares and $B_j^2=I$,

$$
C^2+D^2=2(B_0^2+B_1^2)=4I_{H_B},
$$

and

$$
CD=B_1B_0-B_0B_1=-[B_0,B_1],\qquad DC=[B_0,B_1].
$$

Using $A_i^2=I_{H_A}$ and $A_i=A_i^*$,

$$
S^2=I_{H_A}\otimes(C^2+D^2)-[A_0,A_1]\otimes[B_0,B_1]
=4I_{H_A}\otimes I_{H_B}-[A_0,A_1]\otimes[B_0,B_1].
$$

The commutator of two self-adjoint contractions has norm at most $2$: $\|[A_0,A_1]\|\le\|A_0A_1\|+\|A_1A_0\|\le2$, and similarly $\|[B_0,B_1]\|\le2$. The norm on a tensor product of operator algebras is the spatial (minimal) norm and satisfies $\|X\otimes Y\|=\|X\|\|Y\|$. Therefore

$$
\|S^2\|\le4+\|[A_0,A_1]\|\,\|[B_0,B_1]\|\le4+2\cdot2=8.
$$

Since $S$ is self-adjoint, $\|S\|^2=\|S^*S\|=\|S^2\|\le8$, hence $\|S\|\le2\sqrt2$. For a state $\omega$ on a unital $C^*$-algebra, $\lvert\omega(X)\rvert\le\|X\|$, so $\lvert\omega(S)\rvert\le2\sqrt2$. $\square$

**Corollary (self-adjoint contractions).** In finite dimension the same bound $\|S\|\le2\sqrt2$ holds when $A_i,B_j$ are merely self-adjoint contractions ($\|A_i\|\le1$, $\|B_j\|\le1$).

*Proof.* For fixed $A_1,B_0,B_1$, the function $A_0\mapsto\|S(A_0)\|$ is convex on the compact convex set of self-adjoint contractions on $H_A$, and its maximum is attained at an extreme point, which is a self-adjoint unitary. Applying the same extreme-point argument to $A_1,B_0,B_1$ in turn reduces the maximum to the unitary case covered by the theorem. $\square$

**Theorem (attainment of $2\sqrt2$).** Let $H_A=H_B=\mathbb C^2$ and let $\Phi=(\lvert00\rangle+\lvert11\rangle)/\sqrt2$. With the Pauli matrices

$$
A_0=\sigma_z,\qquad A_1=\sigma_x,\qquad
B_0=\frac{\sigma_z+\sigma_x}{\sqrt2},\qquad
B_1=\frac{\sigma_z-\sigma_x}{\sqrt2},
$$

the operators are self-adjoint unitaries and the state $\omega(X)=\langle\Phi,X\Phi\rangle$ satisfies

$$
\omega(S)=2\sqrt2.
$$

*Proof.* For real symmetric $2\times2$ matrices $A,B$, $\langle\Phi,A\otimes B\Phi\rangle=\frac12\operatorname{tr}(AB)$. Since $A_0,A_1,B_0,B_1$ are real symmetric,

$$
\langle A_0\otimes B_0\rangle=\frac12\operatorname{tr}\!\left(\frac{I+\sigma_z\sigma_x}{\sqrt2}\right)=\frac{1}{\sqrt2},
\qquad
\langle A_0\otimes B_1\rangle=\frac12\operatorname{tr}\!\left(\frac{I-\sigma_z\sigma_x}{\sqrt2}\right)=\frac{1}{\sqrt2},
$$

and, using $\operatorname{tr}(\sigma_x\sigma_z)=0$,

$$
\langle A_1\otimes B_0\rangle=\frac{1}{\sqrt2},\qquad
\langle A_1\otimes B_1\rangle=-\frac{1}{\sqrt2}.
$$

Therefore

$$
\omega(S)=\langle A_0\otimes B_0\rangle+\langle A_0\otimes B_1\rangle
+\langle A_1\otimes B_0\rangle-\langle A_1\otimes B_1\rangle
=\frac4{\sqrt2}=2\sqrt2.
$$

$\square$

## Continuous-Variable Operators

The operator bound used no finite-dimensional assumption. It applies to bounded self-adjoint unitaries on any Hilbert space, including $H=L^2(\mathbb R^2)$, the Hilbert space of square-integrable functions of two real variables. On this space the position and momentum operators $Q_k,P_k$ ($k=1,2$) are defined on the Schwartz space by

$$
(Q_kf)(x)=x_kf(x),\qquad (P_kf)(x)=-i\frac{\partial f}{\partial x_k},
$$

and satisfy the canonical commutation relation $[Q_k,P_\ell]=i\delta_{k\ell}I$ on their common domain. These operators are unbounded, so the hypothesis of the theorem does not apply to them directly. It applies to every bounded function of them: for a bounded Borel function $f:\mathbb R\to[-1,1]$, the spectral theorem gives a self-adjoint contraction $f(Q_k)$ or $f(P_k)$, and if $\lvert f\rvert=1$ almost everywhere with respect to the spectral measure, it is a self-adjoint unitary. The sign function $\operatorname{sgn}$, or the spectral projections of a quadrant, provide such unitaries.

Thus the **continuous-variable dichotomic CHSH expression** is the same operator $S$ built from bounded self-adjoint unitaries $A_0,A_1$ in the algebra generated by the two-mode canonical pair on $H=L^2(\mathbb R^2)$ and $B_0,B_1$ in another copy of it, evaluated in a state on the tensor product. The bound $2\sqrt2$ is an upper bound for dichotomic observables (two outcomes); it is not a bound for arbitrary many-outcome continuous-variable Bell functionals, whose classical and operator bounds depend on the observables chosen. Its operator norm is at most $2\sqrt2$ by the theorem above, and its commutative bound is $2$ by the commutative theorem. Whether a given state violates $2$ is a computation of four correlations; the state space of the continuous-variable model is the space of states on the Weyl algebra generated by the canonical pair, and the operator-algebraic bound on $S$ is independent of the choice of state and of the dimension of the Hilbert space.

**Remark (dimension independence).** The proof of the operator bound uses only the algebraic identities $A_i^2=B_j^2=I$, the $C^*$-identity and the tensor-product norm. It therefore holds for finite-dimensional matrices, for bounded operators on separable Hilbert spaces and for the bounded functions of the canonical pair on $L^2(\mathbb R^2)$. The continuous-variable case is not a different inequality; it is the same inequality with an infinite-dimensional Hilbert space and bounded functions used in place of the unbounded quadratures.

## Summary

For self-adjoint unitaries $A_0,A_1$ on $H_A$ and $B_0,B_1$ on $H_B$, the CHSH operator $S=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1)$ satisfies $\|S\|\le2\sqrt2$; in a commutative algebra the corresponding expression is bounded by $2$. The bound $2\sqrt2$ is attained by the Pauli matrices and the two-qubit vector $\Phi$, and the identical proof applies to bounded functions of the continuous-variable canonical operators on $L^2(\mathbb R^2)$. All statements are operator-algebraic and hold without any physical interpretation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $H_A,H_B$ | Complex Hilbert spaces |
| $B(H)$ | Bounded operators on $H$ |
| $\omega$ | State (positive normalised linear functional) |
| $A_0,A_1,B_0,B_1$ | Self-adjoint unitaries/contractions |
| $S$ | CHSH operator |
| $\sigma_x,\sigma_y,\sigma_z$ | Pauli matrices |
| $Q_k,P_k$ | Position and momentum operators on $L^2(\mathbb R^2)$ |

## Further Reading

- Boris S. Tsirelson, "Quantum generalisations of Bell's inequality", *Letters in Mathematical Physics* **4** (1980), 93–100, for the operator bound $2\sqrt2$.
- John S. Bell, "On the Einstein Podolsky Rosen paradox", *Physics Physique Fizika* **1** (1964), 195–200, for the original inequality.
- [Effect Algebras and Orthomodular Lattices](../articles_maths/effect-algebras-and-orthomodular-lattices.html), for the projection-lattice formulation of states and effects.
- [Mutually Unbiased Bases and the Kochen–Specker Obstruction](mutually-unbiased-bases-and-the-kochen-specker-obstruction.html), for the complementary finite-dimensional linear-algebraic obstruction in the projection lattice.
