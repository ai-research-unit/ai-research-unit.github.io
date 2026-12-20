# __The Endomorphisms of $\mathbb{C}^{3}$__

## Introduction

This article treats the complex-linear operators on the complex three-dimensional space: their identification with the matrix algebra $\mathsf{M}_3(\mathbb{C})$, its dimensions, its centre and its simplicity, the group of invertibles and the projective group, the real-linear operators and their splitting into a complex-linear and an antilinear part, and the two centralisers cut out by the complex structure.

The space and the element are *The Complex Three-Dimensional Space*; the operator $J$ and the linear–antilinear criterion are *The Complex Structure $J$ on $\mathbb{C}^{3}$*. The matrix theory of size three belongs to the $M_3(\mathbb{C})$ category and is cited where it is used; the general theory of endomorphism algebras is *Endomorphisms of a Linear Space*. The antilinear maps are *The Antilinear Maps on $\mathbb{C}^{3}$*.

**The two facts that organise the article are the dimension count and the commutant.** The complex-linear endomorphisms have complex dimension $9$ and real dimension $18$; the real-linear endomorphisms have real dimension $36$; the operators that commute with $J$ are exactly the complex-linear ones, and the operators that commute with all of them are the complex scalars.

## The Algebra of Endomorphisms

**The complex-linear endomorphisms of $\mathbb{C}^{3}$ form the algebra $\mathsf{M}_3(\mathbb{C})$, of dimension $9$ over $\mathbb{C}$ and $18$ over $\mathbb{R}$.**

**Definition.** The **endomorphism algebra** is
$$
\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})=\{T:\mathbb{C}^{3}\to\mathbb{C}^{3}:T\text{ complex-linear}\},
$$
with the sum, the scalar multiplication and the composition of maps.

**Theorem (the matrix algebra).** After the choice of the complex basis $e_x,e_y,e_z$, the map $T\mapsto M(T)$ sending an operator to its matrix is an isomorphism of $\mathbb{C}$-algebras
$$
\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})\cong\mathsf{M}_3(\mathbb{C}).
$$
The algebra has dimension $3^2=9$ over $\mathbb{C}$ and $18$ over $\mathbb{R}$.

*Proof.* The matrix of $T$ has entries $M_{jk}$ defined by $T(e_k)=\sum_j M_{jk}e_j$. The map is bijective by the correspondence between linear maps and matrices, it preserves the sum and the scalar product entrywise, and $M(ST)=M(S)M(T)$ by the rule of matrix multiplication. The dimension is the number of entries, $9$ over $\mathbb{C}$.

**Definition.** The **matrix units** are $E_{jk}$, the matrix with $1$ in the entry $(j,k)$ and $0$ elsewhere. They satisfy
$$
E_{jk}E_{mn}=\delta_{km}E_{jn},\qquad \sum_{j,k}M_{jk}E_{jk}=M.
$$

**Proposition (the centre and the simplicity).** The centre of $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})$ is the line of scalar operators $\mathbb{C}I$, of real dimension $2$, and the algebra is simple: its only two-sided ideals are $0$ and the whole algebra.

*Proof.* A matrix commuting with every $E_{jk}$ is scalar: commuting with the diagonal units kills the off-diagonal entries, and commuting with $E_{jk}$ makes all diagonal entries equal. A nonzero two-sided ideal contains a nonzero matrix $M$, hence contains $E_{jj}ME_{kk}=M_{jk}E_{jk}$ for some pair with $M_{jk}\neq0$, hence contains every $E_{mn}$ by multiplying by units on the left and on the right, hence is the whole algebra.

**Proposition (trace, determinant and Cayley–Hamilton).** The trace $\operatorname{tr}T$ and the determinant $\det T$ are defined by the matrix, are independent of the basis, and satisfy
$$
\operatorname{tr}(ST)=\operatorname{tr}(TS),\qquad \det(ST)=\det S\,\det T.
$$
Every $T$ satisfies the Cayley–Hamilton identity
$$
T^3-c_1T^2+c_2T-c_3I=0,
$$
where $c_1=\operatorname{tr}T$, $c_2=\tfrac12\bigl((\operatorname{tr}T)^2-\operatorname{tr}(T^2)\bigr)$ and $c_3=\det T$ are the elementary symmetric functions of the eigenvalues.

*Proof.* The trace and the determinant are invariant under conjugation, hence independent of the basis; multiplicativity and cyclicity are the matrix identities. The characteristic polynomial is $\lambda^3-c_1\lambda^2+c_2\lambda-c_3$, whose coefficients are the elementary symmetric functions of the roots, and Cayley–Hamilton is the identity of that polynomial at $\lambda=T$ (*The Matrix Algebra $M_3(\mathbb{C})$*).

**Remark (the spectrum).** Over $\mathbb{C}$ every operator has three eigenvalues counted with multiplicity, the roots of the characteristic polynomial. An operator is diagonalisable exactly when its minimal polynomial has simple roots; otherwise it has a Jordan block of size at least two.

**Definition.** The **rank** of $T$ is the dimension of its image; the **nullity** is the dimension of its kernel. The rank–nullity identity is
$$
\operatorname{rank}T+\operatorname{nullity}T=3.
$$

## The General Linear Group and the Projective Group

**The invertible operators form the open dense group $\mathrm{GL}_3(\mathbb{C})$ of real dimension $18$; the scalar operators act trivially on the projective plane, and the quotient $\mathrm{PGL}_3(\mathbb{C})$ acts faithfully there.**

**Definition.** The **general linear group** is $\mathrm{GL}_3(\mathbb{C})=\{T:\det T\neq0\}$, and the **special linear group** is $\mathrm{SL}_3(\mathbb{C})=\{T:\det T=1\}$.

**Proposition (the dimensions).** The group $\mathrm{GL}_3(\mathbb{C})$ is open and dense in $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})$ and has real dimension $18$; the subgroup $\mathrm{SL}_3(\mathbb{C})$ is a complex hypersurface of complex dimension $8$ and real dimension $16$.

*Proof.* The complement of $\mathrm{GL}_3$ is the zero set of the determinant, a polynomial equation, hence closed and of empty interior; the group is nonempty and open. The condition $\det T=1$ is one complex equation on the nine complex entries, hence a complex hypersurface of complex dimension $8$ and real dimension $16$, and it is a subgroup because the determinant is multiplicative.

**Definition.** The **projective general linear group** is $\mathrm{PGL}_3(\mathbb{C})=\mathrm{GL}_3(\mathbb{C})/\mathbb{C}^{\times}$, the quotient by the scalar matrices; the **projective special linear group** is $\mathrm{PSL}_3(\mathbb{C})=\mathrm{SL}_3(\mathbb{C})/\mu_3$, where $\mu_3$ is the group of cube roots of unity.

**Proposition ($\mathrm{PGL}_3=\mathrm{PSL}_3$).** Every class in $\mathrm{PGL}_3(\mathbb{C})$ has a representative of determinant $1$, so the natural map $\mathrm{PSL}_3(\mathbb{C})\to\mathrm{PGL}_3(\mathbb{C})$ is an isomorphism; both groups have real dimension $16$.

*Proof.* For $A$ with $d=\det A\neq0$, choose $\lambda$ with $\lambda^3d=1$ and replace $A$ by $\lambda A$; the determinant becomes $1$ and the class is unchanged. The kernel is the set of scalars of determinant $1$, that is $\mu_3$. The dimension is $18-2=16$.

**Proposition (the action on the projective plane).** The group $\mathrm{PGL}_3(\mathbb{C})$ acts on
$$
\mathbb{CP}^{2}=\bigl(\mathbb{C}^{3}\setminus\{0\}\bigr)/\mathbb{C}^{\times}
$$
by $[A]\cdot[Q]=[AQ]$, and the action is faithful and transitive on lines.

*Proof.* Scalars act trivially, and a matrix acting trivially on all lines is scalar, so the action of the quotient is faithful. It is transitive on lines because any two nonzero vectors are related by an invertible linear map.

## The Real-Linear Operators

**The real-linear operators form $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^{3})\cong\mathsf{M}_6(\mathbb{R})$, of real dimension $36$, and split into the complex-linear and antilinear parts of real dimensions $18$ and $18$.**

**Theorem (the centraliser and the double centraliser).** For a real-linear operator $T$, the following are equivalent: $T$ is complex-linear; $TJ=JT$; $T$ lies in $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})$. The double centraliser of $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})$ in $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^{3})$ is $\mathbb{C}I$.

*Proof.* The equivalence is the commutation criterion of *The Complex Structure $J$ on $\mathbb{C}^{3}$*. An operator commuting with every complex-linear operator commutes with every $E_{jk}$ and is scalar by the centre computation above.

**Proposition (the splitting).** Every real-linear $T$ is uniquely $T=T_++T_-$ with $T_+=\tfrac12(T-JTJ)$ complex-linear and $T_-=\tfrac12(T+JTJ)$ antilinear; in matrix form $T(Q)=AQ+B\overline{Q}$ with $A,B\in\mathsf{M}_3(\mathbb{C})$.

*Proof.* This is the splitting of *The Realification of $\mathbb{C}^{3}$*, read on the operator algebra.

## Summary

- $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})\cong\mathsf{M}_3(\mathbb{C})$ has complex dimension $9$ and real dimension $18$; its centre is $\mathbb{C}I$ and it is simple.
- $\mathrm{GL}_3(\mathbb{C})$ has real dimension $18$, $\mathrm{SL}_3(\mathbb{C})$ has real dimension $16$, and $\mathrm{PGL}_3(\mathbb{C})\cong\mathrm{PSL}_3(\mathbb{C})$ has real dimension $16$.
- $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^{3})\cong\mathsf{M}_6(\mathbb{R})$ has real dimension $36$ and splits as $\operatorname{End}_{\mathbb{C}}\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}$ of dimensions $18+18$.
- The operators commuting with $J$ are the complex-linear ones; the double centraliser is $\mathbb{C}I$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})\cong\mathsf{M}_3(\mathbb{C})$ | the complex-linear operators |
| $E_{jk}$ | the matrix units |
| $\mathrm{GL}_3(\mathbb{C}),\mathrm{SL}_3(\mathbb{C}),\mathrm{PGL}_3(\mathbb{C})$ | the invertible, determinant-one and projective groups |
| $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^{3})\cong\mathsf{M}_6(\mathbb{R})$ | the real-linear operators |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Complex Structure $J$ on $\mathbb{C}^{3}$](the-complex-structure-j-on-c3.html), for the commutation criterion.
- [The Antilinear Maps on $\mathbb{C}^{3}$](the-antilinear-maps-on-c3.html), for the antilinear operators.
- [The Matrix Algebra $M_3(\mathbb{C})$](the-matrix-algebra-m3c.html), for the matrix theory of size three.
