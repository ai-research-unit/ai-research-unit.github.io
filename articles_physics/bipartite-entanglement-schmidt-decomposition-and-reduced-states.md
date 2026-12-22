# __Bipartite Entanglement: Schmidt Decomposition, Reduced States and the Cut Bound__

----> <a href="../articles_physics_simplified/bipartite-entanglement-schmidt-decomposition-and-reduced-states_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article is linear algebra on a finite-dimensional tensor product. Let $H_A$ and $H_B$ be complex Hilbert spaces of dimensions $d_A$ and $d_B$, and let $H_A\otimes H_B$ be their tensor product. A **unit vector** $\psi\in H_A\otimes H_B$ defines a **pure state** $\rho=\lvert\psi\rangle\langle\psi\rvert$ on $H_A\otimes H_B$. Nothing in the article is an interpretation: the objects are vectors, operators, traces and ranks.

The central result is the **Schmidt decomposition**: every unit vector of $H_A\otimes H_B$ is a sum $\sum_i s_i\,u_i\otimes v_i$ over orthonormal families in the two factors, with nonnegative coefficients whose squares sum to one. The number of nonzero coefficients is the **Schmidt rank**. It separates product vectors (rank one) from entangled vectors (rank at least two) and gives the spectra of the two reduced operators at once. The **cut bound** $S(\rho_A)=S(\rho_B)\le\log\min(d_A,d_B)$ is then a statement about the length of that list. The biquaternion case $d_A=d_B=2$ is worked in the Part VIII article *Biquaternion Registers: Tensor Products, Partial Trace and Entanglement*; the multi-factor trace convention is *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners*.

## Partial Trace and Reduced Operators

**Definition.** Let $\operatorname{tr}$ be the trace on $L(H_A\otimes H_B)$. For a linear operator $X\in L(H_A\otimes H_B)$, its **partial trace over $H_B$** is the unique operator $\operatorname{tr}_B(X)\in L(H_A)$ such that

$$
\operatorname{tr}\bigl(\operatorname{tr}_B(X)\,A\bigr)=\operatorname{tr}\bigl(X\,(A\otimes I_{H_B})\bigr)
\qquad\text{for every }A\in L(H_A).
$$

Similarly $\operatorname{tr}_A(X)\in L(H_B)$ is characterised by $\operatorname{tr}(\operatorname{tr}_A(X)\,B)=\operatorname{tr}(X\,(I_{H_A}\otimes B))$ for every $B\in L(H_B)$. The operators $\rho_A=\operatorname{tr}_B(\rho)$ and $\rho_B=\operatorname{tr}_A(\rho)$ are the **reduced operators** of $\rho$. They are density operators: $\rho_A\ge0$, $\operatorname{tr}\rho_A=1$, and likewise for $\rho_B$.

**Proposition (existence and matrix form).** The partial trace exists and is unique. On a product operator $X_A\otimes X_B$ it is $\operatorname{tr}_B(X_A\otimes X_B)=(\operatorname{tr}X_B)\,X_A$, and on a matrix unit $E_{ij}\otimes F_{kl}$ it sends $E_{ij}\otimes F_{kl}$ to $\operatorname{tr}(F_{kl})\,E_{ij}$.

*Proof.* Expand operators in an orthonormal product basis $\{e_i\otimes f_j\}$ of $H_A\otimes H_B$. The linear functional $X\mapsto\operatorname{tr}(X(A\otimes I))$ is represented by the matrix with entries $\operatorname{tr}(X\,(E_{ij}\otimes I))$; comparing the two pairings and using the non-degeneracy of the trace pairing $(A,B)\mapsto\operatorname{tr}(AB)$ on $L(H_A)$ gives existence and uniqueness. The product and matrix-unit formulas follow by evaluating the defining identity on a basis. $\square$

**Example ($d_A=d_B=2$).** For $X=\lvert e_i\rangle\langle e_j\rvert\otimes\lvert f_k\rangle\langle f_l\rvert$ one has $\operatorname{tr}_B(X)=\delta_{kl}\,\lvert e_i\rangle\langle e_j\rvert$. In particular the identity $\operatorname{tr}_B(I_{H_A}\otimes I_{H_B})=d_B\,I_{H_A}$ contains the factor $d_B$, which is the source of the $d$ factors in the Bell-state calculations below.

## The Schmidt Decomposition

**Theorem (Schmidt).** Let $\psi\in H_A\otimes H_B$ have $\lVert\psi\rVert=1$. Then there exist orthonormal families $u_1,\dots,u_r\in H_A$ and $v_1,\dots,v_r\in H_B$ and positive numbers $s_1,\dots,s_r$ with $\sum_{i=1}^r s_i^2=1$ such that

$$
\psi=\sum_{i=1}^r s_i\,u_i\otimes v_i .
$$

The integer $r$ satisfies $1\le r\le\min(d_A,d_B)$ and is the rank of every coefficient matrix of $\psi$ in product bases. The numbers $s_i$ (the **Schmidt coefficients**) are unique up to order and are the square roots of the eigenvalues of $\rho_A$ and of $\rho_B$; the vectors $u_i$ are a corresponding orthonormal eigenfamily of $\rho_A$, and $v_i$ of $\rho_B$.

*Proof.* Choose orthonormal bases $\{a_p\}$ of $H_A$ and $\{b_q\}$ of $H_B$, and write $\psi=\sum_{p,q}M_{pq}\,a_p\otimes b_q$ with $M\in M_{d_A\times d_B}(\mathbb C)$. By the singular-value decomposition there are unitary matrices $U,V$ and a diagonal rectangular matrix $\Sigma$ with positive diagonal entries $s_1,\dots,s_r$ such that $M=U\Sigma V^{*}$. The columns of $U$ give $u_i$ and the columns of $V$ give $v_i$, and $r$ is the number of nonzero singular values, hence the rank of $M$. The unique-up-to-order statement is the uniqueness of singular values. $\square$

**Corollary (reduced spectra and entropy).** For $\psi=\sum_{i=1}^r s_i u_i\otimes v_i$,

$$
\rho_A=\sum_{i=1}^r s_i^2\,\lvert u_i\rangle\langle u_i\rvert,
\qquad
\rho_B=\sum_{i=1}^r s_i^2\,\lvert v_i\rangle\langle v_i\rvert.
$$

Hence $\rho_A$ and $\rho_B$ have the same nonzero spectrum $\{s_i^2\}$, the same rank $r$, and the same **von Neumann entropy**

$$
S(\rho_A)=S(\rho_B)=-\sum_{i=1}^r s_i^2\log s_i^2\le\log r\le\log\min(d_A,d_B),
$$

where $S(X)=-\operatorname{tr}(X\log X)$ with $0\log0=0$ and the logarithm is natural. Equality in the first inequality holds exactly when all $s_i^2=1/r$, that is, when $\rho_A=I_{H_A}/d_A$ and $r=d_A$ (after restricting to the support), the **maximally entangled** case.

*Proof.* Substituting the Schmidt form in $\rho=\lvert\psi\rangle\langle\psi\rvert$ and tracing the second factor gives $\rho_A=\sum_{i,j}s_is_j\langle v_j\vert v_i\rangle\,\lvert u_i\rangle\langle u_j\rvert=\sum_i s_i^2\lvert u_i\rangle\langle u_i\rvert$, and similarly for $\rho_B$. The remaining assertions are the spectral theorem and the concavity of the logarithm on the probability vector $(s_i^2)$. $\square$

**Proposition (product vectors).** A unit vector $\psi\in H_A\otimes H_B$ has Schmidt rank $1$ if and only if $\psi=u\otimes v$ for unit vectors $u\in H_A$, $v\in H_B$. Equivalently, $\rho_A$ is a rank-one projection if and only if $\rho_B$ is a rank-one projection; equivalently $\operatorname{tr}(\rho_A^2)=1$ (and then $\operatorname{tr}(\rho_B^2)=1$).

*Proof.* Rank one gives $\psi=s_1u_1\otimes v_1$ in the theorem, and normalization makes $s_1=1$. Conversely a product vector has coefficient matrix of rank one. The reduced operator of a product vector is $u\mapsto\lvert u\rangle\langle u\rvert$, and a density operator has $\operatorname{tr}(X^2)=1$ exactly when it is a rank-one projection because its eigenvalues are nonnegative and sum to one. $\square$

## Entanglement

**Definition.** A unit vector $\psi\in H_A\otimes H_B$ is **entangled** if its Schmidt rank is at least $2$, and **separable** if it is a product vector. More generally a density operator $\rho$ on $H_A\otimes H_B$ is **separable** if it is a finite convex combination of product density operators,

$$
\rho=\sum_{k}p_k\,\sigma_k\otimes\tau_k,\qquad p_k>0,\quad\sum_k p_k=1,
$$

with density operators $\sigma_k$ on $H_A$ and $\tau_k$ on $H_B$; it is **entangled** if it is not separable.

**Proposition (pure-state criterion).** A pure density operator $\rho=\lvert\psi\rangle\langle\psi\rvert$ is separable if and only if it is a product density operator. It is entangled if and only if the Schmidt rank of $\psi$ is at least $2$, equivalently if and only if the reduced operator $\rho_A$ has rank at least $2$.

*Proof.* A product density operator is a convex combination of itself, so a product pure state is separable. If a pure state is a convex combination $\sum_k p_k\sigma_k\otimes\tau_k$, then the support of $\rho$ is contained in the sum of the supports of the product operators; since $\rho$ has rank one, all product operators with $p_k>0$ must have rank one and the same ray, so the state is product. The rank statements are the Schmidt decomposition. $\square$

**Example (two-qubit maximally entangled states).** Let $d_A=d_B=2$ and let $\{e_0,e_1\}$ be an orthonormal basis of $H_A$ and $\{f_0,f_1\}$ of $H_B$. The four **Bell vectors**

$$
\Phi^{\pm}=\frac{e_0\otimes f_0\pm e_1\otimes f_1}{\sqrt2},
\qquad
\Psi^{\pm}=\frac{e_0\otimes f_1\pm e_1\otimes f_0}{\sqrt2}
$$

are orthonormal and satisfy $\rho_A=\rho_B=I_2/2$, $S(\rho_A)=\log2$, and $\operatorname{tr}(\rho_A^2)=1/2$. Every one of them has Schmidt rank $2$ and equal coefficients $s_1=s_2=1/\sqrt2$.

**The concurrence in dimension two.** For a unit vector $\psi\in\mathbb C^2\otimes\mathbb C^2$ with Schmidt coefficients $s_1\ge s_2\ge0$, $s_1^2+s_2^2=1$, the number

$$
C(\psi)=2s_1s_2=2\sqrt{\det\rho_A}
$$

is the **concurrence**. It vanishes exactly for product vectors, equals $1$ exactly for the maximally entangled vectors $s_1=s_2=1/\sqrt2$, and satisfies $C(\psi)^2=4\det\rho_A=2(1-\operatorname{tr}\rho_A^2)$. In a general dimension there is no single scalar with these properties; the full invariant is the Schmidt list.

*Proof.* The reduced operator has eigenvalues $s_1^2,s_2^2$, so $\det\rho_A=s_1^2s_2^2$ and $\operatorname{tr}(\rho_A^2)=s_1^4+s_2^4=1-2s_1^2s_2^2$; the three identities follow, and $C=0$ iff $s_2=0$, while $C=1$ iff $s_1=s_2=1/\sqrt2$ because $2s_1s_2\le s_1^2+s_2^2=1$ with equality exactly at $s_1=s_2$. $\square$

## The Cut Bound

**Theorem (pure-state cut bound).** Let $\psi\in H_A\otimes H_B$ be a unit vector with reduced operators $\rho_A,\rho_B$. Then

$$
S(\rho_A)=S(\rho_B)\le\log\min(d_A,d_B).
$$

Equality holds if and only if $\psi$ is maximally entangled with Schmidt rank $\min(d_A,d_B)$ and all its Schmidt coefficients equal to $\min(d_A,d_B)^{-1/2}$.

*Proof.* The equality and the bound are in the corollary to the Schmidt theorem: there are $r\le\min(d_A,d_B)$ nonzero coefficients, and $S(\rho_A)=-\sum_i s_i^2\log s_i^2\le\log r$ by concavity of $\log$ with equality iff all $s_i^2=1/r$; then $\log r\le\log\min(d_A,d_B)$. $\square$

**Proposition (mixed-state subadditivity and the triangle inequality).** For every density operator $\rho$ on $H_A\otimes H_B$,

$$
S(\rho)\le S(\rho_A)+S(\rho_B),
\qquad
\bigl\lvert S(\rho_A)-S(\rho_B)\bigr\rvert\le S(\rho),
$$

with equality in the first inequality if and only if $\rho=\rho_A\otimes\rho_B$.

*Proof.* For subadditivity, apply Klein's inequality $\operatorname{tr}\rho(\log\rho-\log\sigma)\ge0$ with $\sigma=\rho_A\otimes\rho_B$. Since $\log\sigma=\log\rho_A\otimes I+I\otimes\log\rho_B$ and $\operatorname{tr}\rho(\log\rho_A\otimes I)=\operatorname{tr}(\rho_A\log\rho_A)$, the inequality becomes $-S(\rho)+S(\rho_A)+S(\rho_B)\ge0$. Equality in Klein's inequality holds exactly when $\rho=\sigma$ in finite dimension. For the triangle inequality, let $\rho$ on $H_A\otimes H_B$ have a purification $\psi$ on $H_A\otimes H_B\otimes H_C$ with $\dim H_C=\dim H_A\dim H_B$; then $\rho_C$ has the same nonzero spectrum as $\rho$, so $S(\rho_C)=S(\rho)$, and $\rho_{AC}$ has the same nonzero spectrum as $\rho_B$, so $S(\rho_{AC})=S(\rho_B)$. Subadditivity on $H_A\otimes H_C$ gives $S(\rho_{AC})\le S(\rho_A)+S(\rho_C)$, that is, $S(\rho_B)\le S(\rho_A)+S(\rho)$; exchanging $A$ and $B$ gives the other inequality. $\square$

The pure-state identity $S(\rho_A)=S(\rho_B)$ is the sharpest form of the cut bound: the entropy of one side of a bipartite pure state is a function of the Schmidt list alone and does not depend on which side is traced out.

## Relation with the Other Articles

- The general partial trace is *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners*, where the trace is computed as a sum of corners on a $2+2$ decomposition.
- The biquaternion register case is *Biquaternion Registers: Tensor Products, Partial Trace and Entanglement* in Part VIII; the two-factor concurrence and its forms are *The Three Forms on the Square: Nine Pairings, Two Invariants, and the Multi-Factor Concurrence*.
- The entropy inequalities used in the last proposition are *Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound* in Part VIII.
- The measurement side of the same tensor product is *Mutually Unbiased Bases and the Kochen–Specker Obstruction* in this category.

## Summary

- Every unit vector of $H_A\otimes H_B$ has a Schmidt decomposition $\sum_{i=1}^r s_i u_i\otimes v_i$ with $1\le r\le\min(d_A,d_B)$ and $\sum s_i^2=1$; the singular values $s_i$ are the square roots of the eigenvalues of both reduced operators.
- Product vectors are exactly the vectors of Schmidt rank one, and pure states are separable exactly when they are product vectors.
- A bipartite pure state satisfies $S(\rho_A)=S(\rho_B)\le\log\min(d_A,d_B)$, with equality exactly for the maximally entangled state of the smaller dimension.
- In dimension $2+2$ the concurrence $C=2s_1s_2=2\sqrt{\det\rho_A}$ vanishes exactly on product vectors and equals $1$ exactly on the maximally entangled ones.
- For a mixed state the entropy satisfies subadditivity and the Araki–Lieb triangle inequality, as stated in the last proposition.
