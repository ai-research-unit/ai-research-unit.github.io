# __Mutually Unbiased Bases and the Kochen–Specker Obstruction (simplified)__

----> <a href="../articles_physics/mutually-unbiased-bases-and-the-kochen-specker-obstruction.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In $\mathbb C^d$ there are at most $d+1$ pairwise mutually unbiased orthonormal bases, a complete set of $d+1$ exists when $d$ is a prime power by the Weyl–Heisenberg construction, and the projection lattice $P(\mathbb C^d)$ admits a $\{0,1\}$-valued additive state in dimension $2$ but none in dimension $d\ge3$ (by Gleason's theorem).

## Symbols

- $H=\mathbb C^d$: finite-dimensional complex Hilbert space, $d\ge2$.
- $P(H)$: projection lattice; $P_i=\lvert e_i\rangle\langle e_i\rvert$: rank-one projection.
- $B=\{e_1,\dots,e_d\}$, $C=\{f_1,\dots,f_d\}$: orthonormal bases.
- $v:P(\mathbb C^d)\to\{0,1\}$: sharp state; $\rho$: density matrix; $\operatorname{tr}$: matrix trace.

## The Load-Bearing Ideas

### 1. Mutually unbiased bases and the $d+1$ bound

Two orthonormal bases $B=\{e_1,\dots,e_d\}$ and $C=\{f_1,\dots,f_d\}$ are mutually unbiased if

$$
\lvert\langle e_i,f_j\rangle\rvert^2=\frac1d
\qquad\text{for all }i,j,
$$

equivalently $\operatorname{tr}(P_iQ_j)=1/d$ for the rank-one projections $P_i=\lvert e_i\rangle\langle e_i\rvert$ and $Q_j=\lvert f_j\rangle\langle f_j\rvert$. A pairwise mutually unbiased family of $m$ bases is a MUB family; $d+1$ bases form a complete set.

**Theorem.** If $B_1,\dots,B_m$ are pairwise mutually unbiased, then $m\le d+1$.

For each basis $B_b$ and each $i$, put

$$
A_{b,i}=P_{b,i}-\frac{I}{d}.
$$

Each $A_{b,i}$ is Hermitian traceless, $\sum_i A_{b,i}=0$, and the $d$ operators span a space $V_b$ of dimension $d-1$. For $b\ne c$,

$$
\operatorname{tr}(A_{b,i}A_{c,j})
=\operatorname{tr}(P_{b,i}P_{c,j})-\frac1d-\frac1d+\frac1d
=\frac1d-\frac1d=0.
$$

The real vector space of traceless Hermitian $d\times d$ matrices has dimension $d^2-1$, and the $V_b$ are pairwise orthogonal, so

$$
m(d-1)=\sum_{b=1}^m\dim V_b\le d^2-1=(d-1)(d+1),
$$

hence $m\le d+1$. For $d=2$ the three eigenbases of the Pauli matrices $\sigma_x,\sigma_y,\sigma_z$ attain the bound $d+1=3$.

### 2. Existence for prime powers

If $d=p^k$ is a prime power, there exists a complete set of $d+1$ mutually unbiased bases in $\mathbb C^d$. The construction identifies the standard basis with the additive group of $\mathbb F_d$, uses an additive character $\psi:\mathbb F_d\to\mathbb C^\times$ and the Weyl operators

$$
X_a\lvert b\rangle=\lvert b+a\rangle,\qquad
Z_c\lvert b\rangle=\psi(cb)\lvert b\rangle,\qquad
T_{a,c}=X_aZ_c,
$$

which satisfy $Z_cX_a=\psi(ca)X_aZ_c$ and form an orthogonal basis of $M_d(\mathbb C)$ with $\operatorname{tr}(T_{a,c}^*T_{a',c'})=d\,\delta_{aa'}\delta_{cc'}$ for $(a,c)\ne(a',c')$. The $d+1$ lines of $\mathbb F_d^2$ give $d+1$ commuting families and their common eigenbases are pairwise mutually unbiased, with all cross overlaps equal to $1/d$.

For a composite dimension the exact maximal number is not settled in general. For $d=6$ the bound gives $m\le7$, and both the existence of a complete set of seven bases and the exact maximum are open; for prime powers the construction gives the value $d+1$.

### 3. Sharp states on the projection lattice

A **sharp state** on $P(\mathbb C^d)$ is a function $v:P(\mathbb C^d)\to\{0,1\}$ such that

1. $v(I)=1$;
2. whenever $P_1,\dots,P_r$ are pairwise orthogonal projections with $P_1+\dots+P_r=I$, one has $v(P_1)+\dots+v(P_r)=1$.

For every orthonormal basis, the rank-one projections form an orthogonal decomposition of $I$, so a sharp state selects exactly one vector in each basis.

**Dimension 2.** On $P(\mathbb C^2)$ a sharp state exists. Identifying a ray with its Bloch vector $b(u)\in S^2$ and orthogonal rays with antipodal points, define $f:S^2\to\{0,1\}$ by $f(b)=1$ when $b_3>0$ and $f(b)=0$ when $b_3<0$, extending on the equator by the first nonzero coordinate among $(b_1,b_2)$; then $f(-b)=1-f(b)$, and every orthogonal decomposition of $I$ has at most two nonzero complementary rank-one terms, so additivity holds.

**Dimension at least 3.** For every $d\ge3$, $P(\mathbb C^d)$ has no sharp state. If $v$ were one, Gleason's theorem (proved in *Effect Algebras and Orthomodular Lattices*) would give a density matrix $\rho$ with $v(P)=\operatorname{tr}(\rho P)$ for every projection. If $\rho$ has rank at least two, take two orthonormal eigenvectors $e_1,e_2$ with positive eigenvalues $\lambda_1,\lambda_2$ and let $P$ be the rank-one projection onto $(e_1+e_2)/\sqrt2$; then

$$
\operatorname{tr}(\rho P)=\frac{\lambda_1+\lambda_2}{2}\in(0,1).
$$

If $\rho$ has rank one, $\rho=\lvert\psi\rangle\langle\psi\rvert$, choose a unit vector $\varphi$ orthogonal to $\psi$; the projection onto $(\psi+\varphi)/\sqrt2$ has trace $\frac12$. In either case $v(P)\notin\{0,1\}$, a contradiction.

### 4. Relation between the two statements

A complete set of $d+1$ mutually unbiased bases gives $d+1$ maximal Boolean blocks of $P(\mathbb C^d)$, each a family of $d$ orthogonal rank-one projections summing to $I$. A sharp state would select exactly one projection in each block, and overlaps between different blocks are all $1/d$. The obstruction is stronger and independent of the existence of a complete set: no sharp state exists on the full projection lattice for any $d\ge3$, while the MUB bound $d+1$ bounds the number of orthogonal maximal Boolean blocks.

## Five-Sentence Summary

1. Two orthonormal bases of $\mathbb C^d$ are mutually unbiased when all cross overlaps have squared modulus $1/d$, equivalently $\operatorname{tr}(P_iQ_j)=1/d$.
2. Pairwise mutually unbiased bases satisfy $m\le d+1$, from the dimension count $m(d-1)\le d^2-1$ of pairwise orthogonal subspaces of traceless Hermitian matrices.
3. A complete set of $d+1$ mutually unbiased bases exists when $d$ is a prime power by the Weyl–Heisenberg construction; for $d=6$ the bound is $m\le7$, but existence of seven and the exact maximum are open.
4. A sharp state is a $\{0,1\}$-valued additive assignment on the projection lattice; one exists for $d=2$ and none exists for $d\ge3$, the latter by Gleason's theorem.
5. Both statements are pure finite-dimensional linear algebra requiring no physical interpretation, and the sharp-state obstruction does not depend on the existence of a complete set of mutually unbiased bases.

## One-Sentence Version

The projection lattice of $\mathbb C^d$ has at most $d+1$ mutually unbiased bases, a complete set for prime-power $d$, and a $\{0,1\}$-valued additive state only in dimension $2$ and never for $d\ge3$.

## What This Simplification Omits

- The introductory pointer to *Effect Algebras and Orthomodular Lattices*; the full Weyl–Heisenberg construction with the character trace calculation; the proof that the $d+1$ line eigenbases are mutually unbiased; the Bloch-sphere equator details of the $d=2$ sharp state; the relation-with-other-articles discussion; the summary of notation and further reading. Kept: the definitions and displayed bounds, the $d=2$ Pauli example, the prime-power result, the $d=6$ open case with $m\le7$, the sharp-state axioms, the $d=2$ existence and $d\ge3$ obstruction with the $\frac{\lambda_1+\lambda_2}{2}$ and $\frac12$ checks, and the independence qualification.
