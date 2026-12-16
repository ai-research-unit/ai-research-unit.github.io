# __Mutually Unbiased Bases and the Kochen–Specker Obstruction__

----> <a href="../articles_physics_simplified/mutually-unbiased-bases-and-the-kochen-specker-obstruction_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article is pure finite-dimensional linear algebra. The setting is a complex Hilbert space $H=\mathbb C^d$ with $d\ge 2$, its standard Hermitian inner product and its projection lattice $P(H)$. Two questions about the projections of $H$ are treated: how many orthonormal bases can be pairwise **mutually unbiased**, and whether the projection lattice admits a deterministic $\{0,1\}$-valued probability assignment that is additive on orthogonal decompositions of the identity.

Both questions are algebraic. No physical interpretation of $H$, no measurement postulate and no model of an experiment is used. The first is a bound on families of rank-one projections with constant overlap. The second is a question about states on the projection lattice in the sense of *Effect Algebras and Orthomodular Lattices*, where Gleason's theorem classifies such states for $d\ge 3$. The two questions meet in the fact that a complete set of $d+1$ mutually unbiased bases gives $d+1$ maximal Boolean blocks of the projection lattice, and that the obstruction is a theorem about the whole lattice rather than about any one block.

## Mutually Unbiased Bases

**Definition.** Two orthonormal bases $B=\{e_1,\dots,e_d\}$ and $C=\{f_1,\dots,f_d\}$ of $\mathbb C^d$ are **mutually unbiased** if

$$
\lvert \langle e_i,f_j\rangle\rvert^2=\frac{1}{d}\qquad\text{for all } i,j\in\{1,\dots,d\}.
$$

In terms of the rank-one projections $P_i=\lvert e_i\rangle\langle e_i\rvert$ and $Q_j=\lvert f_j\rangle\langle f_j\rvert$, the condition is

$$
\operatorname{tr}(P_iQ_j)=\frac{1}{d}\qquad\text{for all } i,j.
$$

Two bases of the same family therefore have overlaps that are $\delta_{ij}$ within one basis and $1/d$ between two distinct bases. A family of pairwise mutually unbiased bases is called a **MUB family**; a family of $d+1$ bases is a **complete set**.

**Theorem (the $d+1$ bound).** If $B_1,\dots,B_m$ are pairwise mutually unbiased orthonormal bases of $\mathbb C^d$, then $m\le d+1$.

*Proof.* For each basis $B_b$ and each $i$, write $P_{b,i}=\lvert e_i^{(b)}\rangle\langle e_i^{(b)}\rvert$ and put

$$
A_{b,i}=P_{b,i}-\frac{I}{d}.
$$

Each $A_{b,i}$ is a Hermitian traceless operator, and for fixed $b$ the $d$ operators sum to zero, $\sum_i A_{b,i}=0$. They span a space of dimension $d-1$: if $\sum_i c_iA_{b,i}=0$, then $\sum_i c_iP_{b,i}=\bigl(\sum_i c_i/d\bigr)I$, and comparison of the diagonal matrix entries in the basis $B_b$ gives $c_i=\bigl(\sum_j c_j\bigr)/d$ for every $i$, so all $c_i$ are equal and only the displayed relation remains.

The Hilbert–Schmidt inner product of two traceless Hermitian matrices is $\langle A,B\rangle=\operatorname{tr}(AB)$. For $b\ne c$,

$$
\operatorname{tr}(A_{b,i}A_{c,j})
=\operatorname{tr}(P_{b,i}P_{c,j})-\frac{1}{d}- \frac{1}{d}+\frac{1}{d}
=\frac{1}{d}-\frac{1}{d}=0.
$$

Hence the subspaces $V_b=\operatorname{span}_{\mathbb R}\{A_{b,i}\}_i$ of the real vector space of traceless Hermitian $d\times d$ matrices are pairwise orthogonal with respect to this inner product. That vector space has dimension $d^2-1$. Count dimensions:

$$
m(d-1)=\sum_{b=1}^m\dim V_b\le d^2-1=(d-1)(d+1),
$$

and division by $d-1>0$ gives $m\le d+1$. $\square$

**Example ($d=2$).** In $\mathbb C^2$ the three bases given by the eigenbases of the Pauli matrices $\sigma_x,\sigma_y,\sigma_z$ are pairwise mutually unbiased, and $d+1=3$, so the bound is attained.

**Theorem (existence for prime power $d$).** If $d=p^k$ is a prime power, there exists a complete set of $d+1$ mutually unbiased bases in $\mathbb C^d$.

*Construction and proof sketch.* Let $d=p^k$ be a prime power, identify the standard basis of $\mathbb C^d$ with the additive group of the finite field $\mathbb F_d$, and let $\psi:\mathbb F_d\to\mathbb C^\times$ be the additive character $\psi(x)=\exp\bigl(2\pi i\,\operatorname{Tr}_{\mathbb F_d/\mathbb F_p}(x)/p\bigr)$. For $a,c\in\mathbb F_d$ define

$$
X_a\lvert b\rangle=\lvert b+a\rangle,\qquad Z_c\lvert b\rangle=\psi(cb)\lvert b\rangle,\qquad T_{a,c}=X_aZ_c .
$$

These $d^2$ operators are unitary of order $p$ and satisfy $Z_cX_a=\psi(ca)X_aZ_c$. The $d\times d$ matrices $T_{a,c}$ ($a,c\in\mathbb F_d$) form an orthogonal basis of $M_d(\mathbb C)$ with respect to the trace inner product: $\operatorname{tr}(T_{a,c}^*T_{a',c'})=d\,\delta_{aa'}\delta_{cc'}$ for $a\ne a'$ or $c\ne c'$, while the identity has trace $d$.

For each one-dimensional $\mathbb F_d$-subspace (a line) $L\subset\mathbb F_d^2$, the operators $\{T_{a,c}:(a,c)\in L\}$ commute because $\psi$ of the alternating pairing $ca'-c'a$ vanishes on a line. A common eigenbasis $B_L$ of the $d$ commuting unitaries consists of $d$ simultaneous eigenvectors. If $L\ne L'$, then $L\cap L'=\{0\}$. Expanding the rank-one projectors of the eigenbases in the characters of the two abelian subgroups turns $\operatorname{tr}(P_i^{(L)}P_j^{(L')})$ into a sum of traces $\operatorname{tr}(T_{a,c}T_{a',c'})$ over $(a,c)\in L$ and $(a',c')\in L'$. Every non-identity Weyl operator $T_{a,c}$ has trace zero, and $T_{a,c}T_{a',c'}$ is a scalar only when $(a',c')$ is proportional to $(a,c)$; the two lines meet only in $0$, so the only contributing pair is the identity, with $\operatorname{tr}(I)=d$. Hence $\operatorname{tr}(P_i^{(L)}P_j^{(L')})=d/d^2=1/d$.  There are $(d^2-1)/(d-1)=d+1$ lines in $\mathbb F_d^2$, so the $d+1$ common eigenbases $B_L$ are pairwise mutually unbiased. $\square$

For a composite dimension the exact maximal number is not settled in general. For $d=6$ the bound above gives $m\le 7$, and both the existence of a complete set of seven bases and the exact maximum are open; for prime powers the construction gives the value $d+1$.

## The Kochen–Specker Obstruction

**Definition.** A **sharp state** on the projection lattice $P(\mathbb C^d)$ is a function $v:P(\mathbb C^d)\to\{0,1\}$ such that

1. $v(I)=1$;
2. whenever $P_1,\dots,P_r$ are pairwise orthogonal projections with $P_1+\dots+P_r=I$, one has $v(P_1)+\dots+v(P_r)=1$.

A sharp state is therefore a finitely additive probability measure on $P(\mathbb C^d)$ whose values are only $0$ and $1$, in the sense of the states on effect algebras of *Effect Algebras and Orthomodular Lattices*. For any orthonormal basis $\{e_1,\dots,e_d\}$ of $\mathbb C^d$, the rank-one projections $\lvert e_i\rangle\langle e_i\rvert$ form an orthogonal decomposition of $I$, so a sharp state selects exactly one vector in each basis.

**Proposition ($d=2$: a sharp state exists).** On $P(\mathbb C^2)$ there is a sharp state.

*Proof.* Identify the ray of a unit vector $u\in\mathbb C^2$ with its Bloch vector $b(u)=(b_1,b_2,b_3)\in S^2$; orthogonal rays correspond to antipodal points $b$ and $-b$. Define $f:S^2\to\{0,1\}$ by $f(b)=1$ if $b_3>0$ and $f(b)=0$ if $b_3<0$; on the equator $b_3=0$, put $f(b)=1$ when the first nonzero coordinate among $(b_1,b_2)$ is positive, and $f(b)=0$ otherwise. Then $f(-b)=1-f(b)$ for every $b$. Define $v(\lvert u\rangle\langle u\rvert)=f(b(u))$ for a rank-one projection, $v(0)=0$ and $v(I)=1$. In $\mathbb C^2$ every projection has rank $0$, $1$ or $2$, so this defines $v$ on $P(\mathbb C^2)$. Every orthogonal decomposition of $I$ has at most two nonzero terms, which are complementary rank-one projections with values $f(b(u))$ and $f(-b(u))=1-f(b(u))$, so the additivity condition holds. $\square$

**Theorem (no sharp state for $d\ge 3$).** For every $d\ge 3$, the projection lattice $P(\mathbb C^d)$ has no sharp state.

*Proof.* Suppose $v$ is a sharp state. It is a state on the projection lattice in the sense of effect algebras: it is additive on orthogonal families and $v(I)=1$. By Gleason's theorem for finite-dimensional $H$ of dimension at least $3$ (proved in *Effect Algebras and Orthomodular Lattices*), there is a density matrix $\rho$ on $\mathbb C^d$ such that

$$
v(P)=\operatorname{tr}(\rho P)\qquad\text{for every projection }P.
$$

We show that $\operatorname{tr}(\rho P)$ takes a value strictly between $0$ and $1$ for some rank-one projection $P$, contradicting $v(P)\in\{0,1\}$. If $\rho$ has rank at least two, choose two orthonormal eigenvectors $e_1,e_2$ of $\rho$ with eigenvalues $\lambda_1,\lambda_2>0$, and let $P$ be the rank-one projection onto $(e_1+e_2)/\sqrt2$. Then

$$
\operatorname{tr}(\rho P)=\frac{\lambda_1+\lambda_2}{2}\in(0,1),
$$

because $\lambda_1+\lambda_2\le\operatorname{tr}\rho=1$ and $\lambda_1,\lambda_2>0$. If $\rho$ has rank one, write $\rho=\lvert\psi\rangle\langle\psi\rvert$ and choose a unit vector $\varphi$ orthogonal to $\psi$; the rank-one projection onto $(\psi+\varphi)/\sqrt2$ has $\operatorname{tr}(\rho P)=\frac12$. In either case $v(P)\notin\{0,1\}$, a contradiction. $\square$

**Valuations and the projection lattice.** A sharp state on $P(\mathbb C^d)$ is the algebraic form of a noncontextual deterministic value assignment: each rank-one projection is assigned $0$ or $1$, exactly one element of each orthonormal basis receives $1$, and the assignment is additive on orthogonal decompositions. The theorem says that such an assignment cannot exist in dimension at least $3$, while in dimension $2$ it can. The hypothesis $d\ge3$ in Gleason's theorem is exactly the threshold: the projection lattice of $\mathbb C^2$ is not a lattice of subspaces of dimension at least three and carries the additional sharp states exhibited above.

**Relation with mutually unbiased bases.** A complete set of $d+1$ mutually unbiased bases consists of $d+1$ maximal Boolean blocks of $P(\mathbb C^d)$: each basis is a family of $d$ pairwise orthogonal rank-one projections summing to $I$. A sharp state would have to select exactly one projection in each of these $d+1$ blocks, and the overlaps between different blocks are all $1/d$. The obstruction proved above is stronger and independent of the existence of a complete set: it says that no sharp state exists on the full projection lattice for any $d\ge3$, while the MUB bound $d+1$ is a bound on the number of orthogonal maximal Boolean blocks of that lattice.

## Summary

In $\mathbb C^d$ there are at most $d+1$ pairwise mutually unbiased orthonormal bases, and a complete set of $d+1$ exists when $d$ is a prime power, by the Weyl–Heisenberg construction. The projection lattice $P(\mathbb C^d)$ has a $\{0,1\}$-valued additive state in dimension $2$ and no such state in dimension $d\ge3$; for $d\ge3$ this follows from Gleason's theorem. Both statements are pure finite-dimensional linear algebra and require no physical interpretation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $H=\mathbb C^d$ | Finite-dimensional complex Hilbert space |
| $P(H)$ | Projection lattice |
| $P_i=\lvert e_i\rangle\langle e_i\rvert$ | Rank-one projection |
| $B_1,\dots,B_m$ | Pairwise mutually unbiased bases |
| $\operatorname{tr}$ | Matrix trace |
| $v$ | Sharp state on $P(H)$ |
| $\rho$ | Density matrix (positive trace-one operator) |

## Further Reading

- Andrew M. Gleason, "Measures on the closed subspaces of a Hilbert space", *Journal of Mathematics and Mechanics* **6** (1957), for the classification of states on projection lattices.
- Simon Kochen and Ernst P. Specker, "The problem of hidden variables in quantum mechanics", *Journal of Mathematics and Mechanics* **17** (1967), for the original dimension-three obstruction.
- [Effect Algebras and Orthomodular Lattices](../articles_maths/effect-algebras-and-orthomodular-lattices.html), for the algebraic setting of states on projection lattices and the statement of Gleason's theorem.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](../articles_maths/biquaternion-measurements-povms-effects-and-the-positive-cone.html), for the finite-dimensional biquaternion analogue of the qubit and higher-dimensional measurement statements.
