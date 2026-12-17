# __Bipartite Entanglement: Schmidt Decomposition, Reduced States and the Cut Bound (simplified)__

----> <a href="../articles_physics/bipartite-entanglement-schmidt-decomposition-and-reduced-states.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every unit vector of a finite-dimensional tensor product $H_A\otimes H_B$ has a Schmidt decomposition $\sum_i s_i\,u_i\otimes v_i$ with orthonormal families and nonnegative coefficients whose squares sum to one; its Schmidt rank separates product vectors from entangled vectors, determines the spectra of both reduced operators, and gives the cut bound $S(\rho_A)=S(\rho_B)\le\log\min(d_A,d_B)$.

## Symbols

- $H_A,H_B$: complex Hilbert spaces of dimensions $d_A,d_B$; $H_A\otimes H_B$ their tensor product.
- $\rho=\lvert\psi\rangle\langle\psi\rvert$: the pure state of a unit vector $\psi\in H_A\otimes H_B$.
- $\operatorname{tr}_B$: partial trace over $H_B$; $\rho_A=\operatorname{tr}_B(\rho)$ and $\rho_B=\operatorname{tr}_A(\rho)$ are the reduced operators.
- $s_i$: Schmidt coefficients; $r$: Schmidt rank (number of nonzero $s_i$).
- $S(\rho)=-\operatorname{tr}(\rho\log\rho)$: von Neumann entropy, with $0\log0=0$ and natural logarithm.

## The Load-Bearing Ideas

### 1. Partial trace and reduced operators

The partial trace over $H_B$ is the unique linear map $\operatorname{tr}_B:L(H_A\otimes H_B)\to L(H_A)$ satisfying

$$
\operatorname{tr}\bigl(\operatorname{tr}_B(X)\,A\bigr)=\operatorname{tr}\bigl(X\,(A\otimes I_{H_B})\bigr)
\qquad\text{for every }A\in L(H_A).
$$

On product operators $\operatorname{tr}_B(X_A\otimes X_B)=(\operatorname{tr}X_B)X_A$, and on matrix units $\operatorname{tr}_B(E_{ij}\otimes F_{kl})=\operatorname{tr}(F_{kl})E_{ij}$. The reduced operators $\rho_A,\rho_B$ are density operators. For $d_A=d_B=2$ one has the factor $\operatorname{tr}_B(I_{H_A}\otimes I_{H_B})=d_B I_{H_A}$, which is the source of the $d$ factors in the Bell-state calculations.

### 2. The Schmidt decomposition

Every unit vector $\psi\in H_A\otimes H_B$ can be written

$$
\psi=\sum_{i=1}^r s_i\,u_i\otimes v_i,
$$

with orthonormal families $u_1,\dots,u_r\in H_A$ and $v_1,\dots,v_r\in H_B$, positive $s_i$, and $\sum_i s_i^2=1$. The integer $r$ satisfies $1\le r\le\min(d_A,d_B)$ and is the rank of every coefficient matrix of $\psi$ in product bases. The numbers $s_i$ are unique up to order; they are the square roots of the eigenvalues of both $\rho_A$ and $\rho_B$, with $u_i$ and $v_i$ corresponding orthonormal eigenfamilies.

### 3. Reduced spectra and the cut bound

Substituting the Schmidt form gives

$$
\rho_A=\sum_{i=1}^r s_i^2\lvert u_i\rangle\langle u_i\rvert,
\qquad
\rho_B=\sum_{i=1}^r s_i^2\lvert v_i\rangle\langle v_i\rvert.
$$

Thus $\rho_A$ and $\rho_B$ have the same nonzero spectrum $\{s_i^2\}$, the same rank $r$, and the same entropy

$$
S(\rho_A)=S(\rho_B)=-\sum_{i=1}^r s_i^2\log s_i^2\le\log r\le\log\min(d_A,d_B).
$$

Equality in the first inequality holds exactly when all $s_i^2=1/r$, that is, for the maximally entangled case with $r=d_A$ after restricting to the support. The pure-state cut bound is therefore $S(\rho_A)=S(\rho_B)\le\log\min(d_A,d_B)$.

### 4. Product vectors, separability and entanglement

A unit vector has Schmidt rank $1$ if and only if it is a product vector $\psi=u\otimes v$. Equivalently, one reduced operator is a rank-one projection if and only if the other is, and equivalently $\operatorname{tr}(\rho_A^2)=1$ (then also $\operatorname{tr}(\rho_B^2)=1$).

A unit vector is entangled if its Schmidt rank is at least $2$, and separable if it is a product vector. More generally a density operator $\rho$ on $H_A\otimes H_B$ is separable if it is a finite convex combination of product density operators,

$$
\rho=\sum_k p_k\,\sigma_k\otimes\tau_k,\qquad p_k>0,\quad\sum_k p_k=1,
$$

with density operators $\sigma_k$ on $H_A$ and $\tau_k$ on $H_B$; it is entangled if it is not separable. For a pure state $\rho=\lvert\psi\rangle\langle\psi\rvert$, separability is equivalent to being a product density operator, hence to Schmidt rank $1$.

### 5. The two-qubit case and concurrence

For $d_A=d_B=2$ with orthonormal bases $\{e_0,e_1\}$ and $\{f_0,f_1\}$, the four Bell vectors

$$
\Phi^{\pm}=\frac{e_0\otimes f_0\pm e_1\otimes f_1}{\sqrt2},
\qquad
\Psi^{\pm}=\frac{e_0\otimes f_1\pm e_1\otimes f_0}{\sqrt2}
$$

are orthonormal and have $\rho_A=\rho_B=I_2/2$, $S(\rho_A)=\log2$, $\operatorname{tr}(\rho_A^2)=1/2$, and Schmidt coefficients $s_1=s_2=1/\sqrt2$.

For a unit vector in $\mathbb C^2\otimes\mathbb C^2$ with Schmidt coefficients $s_1\ge s_2\ge0$, $s_1^2+s_2^2=1$, the concurrence is

$$
C(\psi)=2s_1s_2=2\sqrt{\det\rho_A}.
$$

It vanishes exactly on product vectors, equals $1$ exactly when $s_1=s_2=1/\sqrt2$, and satisfies $C(\psi)^2=4\det\rho_A=2(1-\operatorname{tr}\rho_A^2)$. In a general dimension there is no single scalar with these properties; the full invariant is the Schmidt list.

### 6. Mixed-state entropy inequalities

For every density operator $\rho$ on $H_A\otimes H_B$,

$$
S(\rho)\le S(\rho_A)+S(\rho_B),
\qquad
\bigl\lvert S(\rho_A)-S(\rho_B)\bigr\rvert\le S(\rho),
$$

with equality in the first inequality if and only if $\rho=\rho_A\otimes\rho_B$. The first is subadditivity (Klein's inequality with $\sigma=\rho_A\otimes\rho_B$); the second is the Araki–Lieb triangle inequality, obtained by purifying $\rho$ and applying subadditivity to $H_A\otimes H_C$. No physical interpretation is used: the objects are vectors, operators, traces and ranks.

## Five-Sentence Summary

1. Every unit vector of $H_A\otimes H_B$ has a Schmidt decomposition $\sum_i s_i u_i\otimes v_i$ with $1\le r\le\min(d_A,d_B)$ and $\sum s_i^2=1$, and the $s_i$ are the square roots of the eigenvalues of both reduced operators.
2. Product vectors are exactly the Schmidt-rank-one vectors, and pure states are separable exactly when they are product vectors.
3. A bipartite pure state satisfies $S(\rho_A)=S(\rho_B)\le\log\min(d_A,d_B)$, with equality exactly for the maximally entangled vector of the smaller dimension.
4. In dimension $2+2$ the concurrence $C=2s_1s_2=2\sqrt{\det\rho_A}$ vanishes exactly on product vectors and equals $1$ exactly on the maximally entangled vectors.
5. For a mixed state, entropy satisfies subadditivity $S(\rho)\le S(\rho_A)+S(\rho_B)$ and the triangle inequality $\lvert S(\rho_A)-S(\rho_B)\rvert\le S(\rho)$.

## One-Sentence Version

The Schmidt list of a bipartite pure state gives its reduced spectra, its entanglement rank, its cut-bound entropy and, in dimension $2+2$, its concurrence.

## What This Simplification Omits

- The background paragraph naming *Biquaternion Registers: Tensor Products, Partial Trace and Entanglement* and *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners*; the detailed proofs of existence and matrix form of the partial trace, of the Schmidt theorem by singular-value decomposition, and of the mixed-state propositions; the relation-with-other-articles section; and the summary of notation and further reading. Kept: the definitions, all displayed formulas, the Bell-state values, the concurrence identities, the equality conditions and the qualifications that the statements are linear algebra with no physical interpretation.
