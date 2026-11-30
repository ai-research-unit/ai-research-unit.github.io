# __Exercise: The Correlation Function of the Bell States (simplified)__

----> <a href="../articles_physics/exercise-the-correlation-function-of-the-bell-states.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Each of the four Bell states has $E(\vec u_x,\vec u_y)=\vec u_x^{T}T\vec u_y$ with a diagonal $T$ whose entries are $\pm1$ and whose product is $-1$ in every case — equivalently $T_{jj}=-\epsilon_j$ with the sign pattern satisfying $\epsilon_1\epsilon_2\epsilon_3=+1$ — and the biquaternion solution reads the same sign pattern directly off the Bell idempotents.

**Symbols:** $|\Xi_\pm\rangle=\frac{1}{\sqrt2}(\lvert\uparrow\uparrow\rangle\pm\lvert\downarrow\downarrow\rangle)$ and $|\tilde\Xi_\pm\rangle=\frac{1}{\sqrt2}(\lvert\uparrow\downarrow\rangle\pm\lvert\downarrow\uparrow\rangle)$ the Bell states (the tilde distinguishes the second pair); $\vec u_x$, $\vec u_y$ the two measurement directions with components $a_j$, $b_\imath$; $\boldsymbol\sigma_1=\boldsymbol\sigma\otimes I$ and $\boldsymbol\sigma_2=I\otimes\boldsymbol\sigma$; $E$ the spin correlation function; $T$ the $3\times3$ correlation matrix; $\epsilon=(\epsilon_1,\epsilon_2,\epsilon_3)$ a sign pattern; $\tilde\Pi_{\mathrm{id},\epsilon}$ the Bell idempotent; $\tilde H_{\Psi,ab}$ the product observable built from the two directions; $p(\pm,\pm)$ joint outcome probabilities.

## The Load-Bearing Ideas

### 1. The exercise

For the four Bell states and two directions, compute $E(\vec u_x,\vec u_y)=\langle(\vec u_x\cdot\boldsymbol\sigma_1)(\vec u_y\cdot\boldsymbol\sigma_2)\rangle=\sum_{j,\imath}a_jT_{j\imath}b_\imath=\vec u_x^{T}T\vec u_y$ and identify the $3\times3$ matrix $T$ for each state.

### 2. Standard route: expand each projector in Pauli strings and read coefficients

Each Bell state is a rank-one projector, and the four projectors are $\frac14(I\otimes I\pm\sigma_x\otimes\sigma_x\mp\sigma_y\otimes\sigma_y+\sigma_z\otimes\sigma_z)$ and $\frac14(I\otimes I\pm\sigma_x\otimes\sigma_x\pm\sigma_y\otimes\sigma_y-\sigma_z\otimes\sigma_z)$; reading the coefficients gives four diagonal matrices.

| Bell state | $T=\mathrm{diag}(T_{11},T_{22},T_{33})$ | $E(\vec u_x,\vec u_y)$ |
| --- | --- | --- |
| $\lvert\tilde\Xi_-\rangle$ | $\mathrm{diag}(-1,-1,-1)$ | $-\vec u_x\cdot\vec u_y$ |
| $\lvert\Xi^{+}\rangle$ | $\mathrm{diag}(+1,-1,+1)$ | $a_1b_1-a_2b_2+a_3b_3$ |
| $\lvert\Xi^{-}\rangle$ | $\mathrm{diag}(-1,+1,+1)$ | $-a_1b_1+a_2b_2+a_3b_3$ |
| $\lvert\tilde\Xi_+\rangle$ | $\mathrm{diag}(+1,+1,-1)$ | $a_1b_1+a_2b_2-a_3b_3$ |

Every diagonal entry is $\pm1$, and $T_{11}T_{22}T_{33}=-1$ in every case; only the singlet has $T=-I$.

### 3. Biquaternion route: the four idempotents carry the sign pattern

A two-qubit pure state is an idempotent of $\mathbb{B}\otimes\mathbb{B}$, and the four Bell states correspond to $\tilde\Pi_{\mathrm{id},\epsilon}=\frac14(e_t\otimes e_t+\epsilon_1\vec e_x\otimes\vec e_x+\epsilon_2\vec e_y\otimes\vec e_y+\epsilon_3\vec e_z\otimes\vec e_z)$ with $\epsilon_1\epsilon_2\epsilon_3=+1$. The correlation function is the tensor-product Hermitian form, $E=4\mathrm{Sc}(\tilde\Pi_{\mathrm{id},\epsilon}\tilde H_{\Psi,ab}^{*})$, and the sign pattern encodes the matrix: the values are $(+1,+1,+1)\mapsto-\vec u_x\cdot\vec u_y$, $(-1,+1,-1)\mapsto a_1b_1-a_2b_2+a_3b_3$, $(+1,-1,-1)\mapsto-a_1b_1+a_2b_2+a_3b_3$, $(-1,-1,+1)\mapsto a_1b_1+a_2b_2-a_3b_3$ — matching the standard results exactly.

### 4. Limits: parallel measurements and joint probabilities

With $\vec u_x=\vec u_y=\vec u_\imath$ the correlation is the diagonal entry: for the singlet $-1$ along every axis, and for the others the entries along $x,y,z$ are $+1,-1,+1$ for $\lvert\Xi^{+}\rangle$, $-1,+1,+1$ for $\lvert\Xi^{-}\rangle$ and $+1,+1,-1$ for $\lvert\tilde\Xi_+\rangle$; the singlet is the unique Bell state perfectly anti-correlated along any common axis. For any Bell state the joint probabilities are $p(+,+)=p(-,-)=\frac14(1+E)$ and $p(+,-)=p(-,+)=\frac14(1-E)$, because the single-particle expectations vanish in every Bell state; for the singlet this gives $p(+,+)=\frac14(1-\vec u_x\cdot\vec u_y)$.

### 5. What the biquaternion solution illustrates

The four Bell states have a uniform algebraic form, differing only by the sign pattern of the three vector–vector terms; the correlation function is a bilinear pairing of state and observable; the sign pattern is the correlation matrix, read off rather than computed by expanding in Pauli strings; and the singlet is the isotropic case, all signs equal, $T=-I$, rotationally invariant, while the other three break rotational symmetry. The agreement with the standard formulation is not surprising: $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$, so the two are the same mathematics in different notation.

## What the Article Does Not Claim

The exercise is pedagogical: the two presentations are not different physics, and the results agree as they must. No claim is made beyond the transcription: $E=4\mathrm{Sc}(\tilde\Pi_{\mathrm{id},\epsilon}\tilde H_{\Psi,ab}^{*})$ is the tensor-product Hermitian form, and the sign-pattern statement is the algebraic characterization of the Bell basis already recorded in the companion articles.

## Five-Sentence Summary

1. The exercise asks for the correlation matrix $T$ of each Bell state in $E=\vec u_x^TT\vec u_y$.
2. In the standard formulation each Bell projector is expanded in Pauli strings, giving four diagonal $\pm1$ matrices with product $-1$.
3. In the biquaternion formulation the four Bell idempotents carry sign patterns with $\epsilon_1\epsilon_2\epsilon_3=+1$, and the correlation is their Hermitian pairing with the product observable.
4. Parallel measurements give the diagonal entries, with the singlet anti-correlated along every axis.
5. The joint probabilities are $\frac14(1\pm E)$, and the two formulations agree because they are the same mathematics.

## One-Sentence Version

The four Bell states give diagonal correlation matrices $\mathrm{diag}(-\epsilon_1,-\epsilon_2,-\epsilon_3)$ with $\epsilon_1\epsilon_2\epsilon_3=+1$, read in the biquaternion formulation directly off the Bell idempotents' sign patterns.

## What This Simplification Omits

- The step-by-step singlet and companion derivations; the comparison table with the other exercises in the series; the notation table and further reading.

Kept: the claim; the symbol list; the exercise statement; both routes and the four-row result table; the limiting cases with the axis-by-axis entries and the joint probability formulas; the five illustrative points; the agreement statement.
