# __The Endomorphisms of $\mathbb{C}^4$__

## Introduction

This article treats the complex-linear operators on the complex four-dimensional space: their identification with the matrix algebra $\mathsf{M}_4(\mathbb{C})$, its dimensions, its centre and its simplicity, the group of invertibles and the projective group, the real-linear operators and their splitting into a complex-linear and an antilinear part, and the two centralisers cut out by the complex structure.

The space and the element are *The Complex Four-Dimensional Space*; the operator $J$ and the linear–antilinear criterion are *The Complex Structure $J$*. The matrix theory of size four is the subject of the $M_4(\mathbb{C})$ category and is cited where it is used; the general theory of endomorphism algebras is *Endomorphisms of a Linear Space*. The antilinear maps are treated in their own article, *The Antilinear Maps on $\mathbb{C}^4$*.

**The two facts that organise the article are the dimension count and the commutant.** The complex-linear endomorphisms have complex dimension $16$ and real dimension $32$; the real-linear endomorphisms have real dimension $64$; the operators that commute with $J$ are exactly the complex-linear ones, and the operators that commute with all of them are the complex scalars.

## The Algebra of Endomorphisms

**The complex-linear endomorphisms of $\mathbb{C}^4$ form the algebra $\mathsf{M}_4(\mathbb{C})$, of dimension $16$ over $\mathbb{C}$ and $32$ over $\mathbb{R}$; the composition is the product and the identity is the unit.**

**Definition.** The **endomorphism algebra** is
$$
\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)=\{T:\mathbb{C}^4\to\mathbb{C}^4:T\text{ complex-linear}\},
$$
with the sum, the scalar multiplication and the composition of maps.

**Theorem (the matrix algebra).** After the choice of the complex basis $e_t,\vec e_x,\vec e_y,\vec e_z$, the map $T\mapsto M(T)$ sending an operator to its matrix is an isomorphism of $\mathbb{C}$-algebras
$$
\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\cong\mathsf{M}_4(\mathbb{C}).
$$
The algebra has dimension $4^2=16$ over $\mathbb{C}$ and $32$ over $\mathbb{R}$.

*Proof.* The matrix of $T$ has entries $M_{\mu\nu}$ defined by $T(e_\nu)=\sum_\mu M_{\mu\nu}e_\mu$, with $\mu,\nu\in\{t,x,y,z\}$. The map is bijective by the correspondence between linear maps and matrices, it preserves the sum and the scalar product entrywise, and $M(ST)=M(S)M(T)$ by the rule of the product of matrices. The dimension is the number of entries, $16$ over $\mathbb{C}$.

**Definition.** The **matrix units** are $E_{\mu\nu}$, the matrix with $1$ in the entry $(\mu,\nu)$ and $0$ elsewhere. They satisfy
$$
E_{\mu\nu}E_{\rho\sigma}=\delta_{\nu\rho}E_{\mu\sigma},\qquad \sum_{\mu,\nu}M_{\mu\nu}E_{\mu\nu}=M.
$$

**Proposition (the centre and the simplicity).** The centre of $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ is the line of scalar operators $\mathbb{C}I$, of real dimension $2$, and the algebra is simple: its only two-sided ideals are $0$ and the whole algebra.

*Proof.* A matrix commuting with every $E_{\mu\nu}$ is scalar: commuting with the diagonal units kills the off-diagonal entries, and commuting with $E_{\mu\nu}$ makes all diagonal entries equal. A nonzero two-sided ideal contains a nonzero matrix $M$, hence contains $E_{\mu\mu}ME_{\nu\nu}=M_{\mu\nu}E_{\mu\nu}$ for some pair with $M_{\mu\nu}\neq0$, hence contains every $E_{\rho\sigma}$ by multiplying by units on the left and on the right, hence is the whole algebra.

**Proposition (trace, determinant and Cayley–Hamilton).** The trace $\operatorname{tr}T$ and the determinant $\det T$ are defined by the matrix, are independent of the basis, and satisfy
$$
\operatorname{tr}(ST)=\operatorname{tr}(TS),\qquad \det(ST)=\det S\,\det T.
$$
Every $T$ satisfies the Cayley–Hamilton identity
$$
T^4-c_1T^3+c_2T^2-c_3T+c_4I=0,
$$
where $c_1=\operatorname{tr}T$, $c_2=\tfrac12\bigl((\operatorname{tr}T)^2-\operatorname{tr}(T^2)\bigr)$, $c_3=\tfrac13\bigl(\operatorname{tr}(T^3)-3\operatorname{tr}T\,\operatorname{tr}(T^2)+2(\operatorname{tr}T)^3\bigr)$ and $c_4=\det T$ are the elementary symmetric functions of the eigenvalues.

*Proof.* The trace and the determinant of a matrix are invariant under conjugation, hence independent of the basis; the multiplicativity of the determinant and the cyclicity of the trace are the matrix identities. The characteristic polynomial is $\lambda^4-c_1\lambda^3+c_2\lambda^2-c_3\lambda+c_4$, whose coefficients are the elementary symmetric functions of the roots, and Cayley–Hamilton is the identity of that polynomial at $\lambda=T$ (*The Matrix Algebra $M_4(\mathbb{C})$* and *The Elementary Symmetric Functions and $\det(I+tA)$ at $n=4$*).

**Remark (the spectrum).** Over $\mathbb{C}$ every operator has four eigenvalues counted with multiplicity, the roots of the characteristic polynomial. **An operator is diagonalisable exactly when its minimal polynomial has simple roots**, that is when it is semisimple; a non-semisimple operator has a Jordan block of size at least two (*The Minimal Polynomial and the Jordan Form of a $4\times4$ Matrix*).

**Definition.** The **rank** of $T$ is the dimension of its image; the **nullity** is the dimension of its kernel. The rank–nullity identity is
$$
\operatorname{rank}T+\operatorname{nullity}T=4.
$$

## The General Linear Group and the Projective Group

**The invertible operators form the open dense group $\mathrm{GL}_4(\mathbb{C})$ of real dimension $32$; the scalar operators act trivially on the projective space, and the quotient $\mathrm{PGL}_4(\mathbb{C})$ acts faithfully there.**

**Definition.** The **general linear group** is $\mathrm{GL}_4(\mathbb{C})=\{T:\det T\neq0\}$, and the **special linear group** is $\mathrm{SL}_4(\mathbb{C})=\{T:\det T=1\}$.

**Proposition (the dimensions).** The group $\mathrm{GL}_4(\mathbb{C})$ is open and dense in $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ and has real dimension $32$; the subgroup $\mathrm{SL}_4(\mathbb{C})$ is a complex hypersurface of complex dimension $15$ and real dimension $30$.

*Proof.* The complement of $\mathrm{GL}_4$ is the zero set of the determinant, a polynomial equation, hence closed and of empty interior; the group is nonempty and open. The dimension is that of the algebra. The condition $\det T=1$ is one complex equation on the sixteen complex entries, hence a complex hypersurface of complex dimension $15$ and real dimension $30$, and it is a subgroup because the determinant is multiplicative.

**Definition.** The **projective general linear group** is $\mathrm{PGL}_4(\mathbb{C})=\mathrm{GL}_4(\mathbb{C})/\mathbb{C}^{\times}$, the quotient by the scalar matrices; the **projective special linear group** is $\mathrm{PSL}_4(\mathbb{C})=\mathrm{SL}_4(\mathbb{C})/\mu_4$, where $\mu_4$ is the group of fourth roots of unity.

**Proposition ($\mathrm{PGL}_4=\mathrm{PSL}_4$).** Every class in $\mathrm{PGL}_4(\mathbb{C})$ has a representative of determinant $1$, so the natural map $\mathrm{PSL}_4(\mathbb{C})\to\mathrm{PGL}_4(\mathbb{C})$ is an isomorphism; both groups have real dimension $30$.

*Proof.* For $A$ with $d=\det A\neq0$, choose $\lambda$ with $\lambda^4d=1$ and replace $A$ by $\lambda A$; the determinant becomes $1$ and the class in the quotient is unchanged. The kernel of the map is the set of scalars of determinant $1$, that is $\mu_4$, which is exactly the subgroup quotiented out. The dimension is $32-2=30$.

**Proposition (the action on the projective space).** The group $\mathrm{PGL}_4(\mathbb{C})$ acts on the projective space
$$
\mathbb{CP}^3=\bigl(\mathbb{C}^4\setminus\{0\}\bigr)/\mathbb{C}^{\times}
$$
by
$$
[A]\cdot[Q]=[AQ],
$$
the action is faithful and transitive, and the stabiliser of a point has real dimension $24$.

*Proof.* The formula is well defined because the scalar matrices act trivially, and it is an action because the product of matrices corresponds to the composition. The kernel is the scalars, so the action is faithful. The orbit of a point is $\mathbb{CP}^3$ of real dimension $6$, so the stabiliser has dimension $30-6=24$. The action is transitive because any nonzero vector is sent to any other by an invertible matrix. It is sharply transitive on projective frames of five points in general position, since a projectivity is determined by the images of five points in general position; it is not $2$-transitive on all pairs, two points on a projective line being distinguished by the line they span.

**Remark (two actions).** The group $\mathrm{GL}_4(\mathbb{C})$ acts on $\mathbb{C}^4$ and on $\mathbb{CP}^3$; the group $\mathrm{PGL}_4(\mathbb{C})$ acts on $\mathbb{CP}^3$ only, and the scalar matrices are exactly the kernel of the second action. **The two actions are not the same action read twice**: the first is transitive on the nonzero vectors, the second on the complex lines.

## The Real Endomorphisms and the Antilinear Part

**The real-linear endomorphisms form the real algebra $\mathsf{M}_8(\mathbb{R})$ of real dimension $64$, and every one of them splits uniquely into a complex-linear and an antilinear part.**

**Definition.** A map $T:\mathbb{C}^4\to\mathbb{C}^4$ is **antilinear** (also **conjugate-linear**) when it is additive and $T(\lambda Q)=\bar\lambda T(Q)$ for every $\lambda\in\mathbb{C}$. The real vector space of them is written $\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^4,\mathbb{C}^4)$.

**Proposition (the real algebra and the matrix form).** The real endomorphism algebra is
$$
\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)\cong\mathsf{M}_8(\mathbb{R}),
$$
of real dimension $64$, and every real-linear $T$ is uniquely
$$
T(Q)=AQ+B\bar Q,\qquad A,B\in\mathsf{M}_4(\mathbb{C}),
$$
where $\bar Q$ is the coefficientwise conjugate in the basis. The map is complex-linear exactly when $B=0$ and antilinear exactly when $A=0$.

*Proof.* A real-linear map on $\mathbb{R}^8$ is an $8\times8$ real matrix, of real dimension $64$. The expression $AQ+B\bar Q$ is real-linear for every pair $(A,B)$, and the pair has $32+32=64$ real parameters; the evaluation on the complex basis and on its $i$-multiples shows that the map from pairs to real-linear maps is injective, hence an isomorphism. The complex-linear condition is $T(iQ)=iT(Q)$: computing $T(iQ)=iAQ-iB\bar Q$ against $iT(Q)=iAQ+iB\bar Q$ gives $2iB\bar Q=0$ for all $Q$, that is $B=0$. The antilinear condition is $T(iQ)=-iT(Q)$, which gives $2iA Q=0$, that is $A=0$.

**Theorem (the splitting).** Every real-linear $T$ is uniquely
$$
T=T_++T_-,\qquad T_+=\tfrac12(T-JTJ),\qquad T_-=\tfrac12(T+JTJ),
$$
with $T_+$ complex-linear and $T_-$ antilinear. Hence
$$
\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)=\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^4,\mathbb{C}^4),
$$
a direct sum of two real spaces of real dimension $32$ each, each of complex dimension $16$.

*Proof.* The operators $T_+$ and $T_-$ are real-linear and satisfy $T_++T_-=T$. Using $J^2=-I$,
$$
T_+J=\tfrac12(TJ-JTJ^2)=\tfrac12(TJ+JT)=J\tfrac12(T-JTJ)=JT_+,
$$
so $T_+$ commutes with $J$ and is complex-linear; and
$$
T_-J=\tfrac12(TJ+JTJ^2)=\tfrac12(TJ-JT)=-J\tfrac12(T+JTJ)=-JT_-,
$$
so $T_-$ anticommutes with $J$ and is antilinear. If a map is both complex-linear and antilinear, then $T(iQ)=iT(Q)$ and $T(iQ)=-iT(Q)$, so $2iT(Q)=0$ and $T=0$; the decomposition is unique. The dimensions are those of $\mathsf{M}_4(\mathbb{C})$ over $\mathbb{R}$, twice.

**Proposition (the product rule).** The product of two complex-linear maps is complex-linear, the product of a complex-linear and an antilinear map is antilinear in either order, and the product of two antilinear maps is complex-linear.

*Proof.* For antilinear $S,T$ and $\lambda\in\mathbb{C}$,
$$
ST(\lambda Q)=S(\bar\lambda T(Q))=\overline{\bar\lambda}\,S(T(Q))=\lambda\,ST(Q).
$$
The other two cases are the same computation with one or with no conjugation.

**Remark (a graded algebra).** The decomposition is a $\mathbb{Z}_2$-grading of the real algebra, with even part $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ and odd part $\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^4,\mathbb{C}^4)$. **The odd part is not a subalgebra; it is a bimodule over the even part**, and its square lies in the even part.

**Remark (the conjugate space).** The conjugate vector space $\bar V$ has the same abelian group and the scalar multiplication $\lambda\cdot v=\bar\lambda v$. **An antilinear map $V\to V$ is the same thing as a complex-linear map $\bar V\to V$**, and the coefficient conjugation $Q\mapsto\bar Q$ is the identity $V\to\bar V$.

## The Centraliser of $J$ and the Double Centraliser

**The operators commuting with the complex structure are exactly the complex-linear ones; the operators commuting with all of them are exactly the complex scalars.**

**Theorem (the centraliser of $J$).** In $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)$,
$$
\{T:TJ=JT\}=\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4),
$$
of real dimension $32$. In $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$, the operator $J$ is complex-linear, and the centraliser of $J$ in that algebra is the whole algebra $\mathsf{M}_4(\mathbb{C})$.

*Proof.* The condition $TJ=JT$ is the condition of complex linearity, by *The Complex Structure $J$*. The dimensions are those of $\mathsf{M}_4(\mathbb{C})$ over $\mathbb{R}$ and over $\mathbb{C}$.

**Theorem (the double centraliser).** The operators in $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)$ commuting with every complex-linear operator are the maps $Q\mapsto\alpha Q$ with $\alpha\in\mathbb{C}$, that is
$$
\{T\in\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4):TS=ST\text{ for all }S\in\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\}
=\{aI+bJ:a,b\in\mathbb{R}\}\cong\mathbb{C},
$$
of real dimension $2$. The centraliser of this line is $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ again.

*Proof.* Let $T$ commute with every $S$. Since $J$ is complex-linear, $T$ commutes with $J$, hence $T$ is complex-linear. A complex-linear operator commuting with every complex-linear operator is scalar: testing against the matrix units gives the same computation as for the centre. Hence $T=aI+bJ$, that is multiplication by the complex number $a+ib$. Conversely such a map commutes with every complex-linear map. The second statement is the same computation applied to the line: a map commuting with $aI+bJ$ for all $a,b$ commutes with $J$, hence is complex-linear.

**Remark (a single operator).** The centraliser in $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ of one operator $A$ always contains the algebra $\mathbb{C}[A]$ of polynomials in $A$, of complex dimension equal to the degree of the minimal polynomial of $A$, hence at least $1$. **It equals $\mathbb{C}[A]$ exactly when $A$ is non-derogatory**, that is when its minimal polynomial has degree $4$; for the scalar operator $A=\lambda I$ the centraliser is the whole algebra of complex dimension $16$.

**Remark (the two centralisers are not the same).** The centraliser of $J$ in the real algebra is the complex algebra of dimension $32$ over $\mathbb{R}$; the centraliser of that algebra is the line of complex scalars of dimension $2$. **The passage from an operator to the operators commuting with it thus loses and then recovers the algebra**: the bicommutant of $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ in $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)$ is $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$, the finite-dimensional case of the double centraliser theorem.

## The Relation to the Biquaternion Algebra

**The algebra $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ is the matrix algebra of size four, the tensor square of the biquaternion algebra over $\mathbb{C}$; the space $\mathbb{C}^4$ is the tensor square of the defining module of the biquaternion algebra.**

**Theorem (the Kronecker factorisation).** As $\mathbb{C}$-algebras,
$$
\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\cong\mathsf{M}_4(\mathbb{C})\cong\mathsf{M}_2(\mathbb{C})\otimes_{\mathbb{C}}\mathsf{M}_2(\mathbb{C})\cong\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B},
$$
where $\mathbb{B}\cong\mathsf{M}_2(\mathbb{C})$ is the biquaternion algebra.

*Proof.* The isomorphism $\mathsf{M}_2(\mathbb{C})\otimes_{\mathbb{C}}\mathsf{M}_2(\mathbb{C})\cong\mathsf{M}_4(\mathbb{C})$ is the Kronecker product: the elementary matrices $E_{ij}\otimes E_{kl}$ map to $E_{2(i-1)+k,\,2(j-1)+l}$, and the sixteen of them form a basis (*The Kronecker Factorisation $M_4(\mathbb{C})\cong M_2(\mathbb{C})\otimes M_2(\mathbb{C})$*). The identification $\mathbb{B}\cong\mathsf{M}_2(\mathbb{C})$ is the matrix model of the biquaternion algebra.

**Remark (the module).** The space $\mathbb{C}^4$ is the tensor product $\mathbb{C}^2\otimes_{\mathbb{C}}\mathbb{C}^2$ of the defining module of each factor, and the action is $(X\otimes Y)(u\otimes v)=Xu\otimes Yv$. **The biquaternion algebra alone has the simple module $\mathbb{C}^2$; the space $\mathbb{C}^4$ is a module for two commuting copies of it**, and its full commutant is the algebra $\mathsf{M}_4(\mathbb{C})$ itself (the finite-dimensional double centraliser theorem for the simple module). The regular representation of $\mathbb{B}$, acting on itself as a four-dimensional complex space, is the same algebra $\mathsf{M}_4(\mathbb{C})$ read on another module.

## Summary

- $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\cong\mathsf{M}_4(\mathbb{C})$ has complex dimension $16$ and real dimension $32$; its centre is $\mathbb{C}I$ and it is simple.
- $\mathrm{GL}_4(\mathbb{C})$ has real dimension $32$, $\mathrm{SL}_4(\mathbb{C})$ has real dimension $30$, and $\mathrm{PGL}_4(\mathbb{C})\cong\mathrm{PSL}_4(\mathbb{C})$ has real dimension $30$ and acts faithfully and transitively on $\mathbb{CP}^3$.
- $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)\cong\mathsf{M}_8(\mathbb{R})$ has real dimension $64$, and splits as $\operatorname{End}_{\mathbb{C}}\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}$, each summand of real dimension $32$.
- Every real-linear operator is $T(Q)=AQ+B\bar Q$; it is complex-linear when $B=0$ and antilinear when $A=0$.
- The centraliser of $J$ in $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)$ is $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$, and the centraliser of that algebra is $\mathbb{R}[J]\cong\mathbb{C}$.
- $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\cong\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}$, and $\mathbb{C}^4$ is the tensor square of the defining module of $\mathbb{B}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ | the complex-linear operators, $\cong\mathsf{M}_4(\mathbb{C})$ |
| $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)$ | the real-linear operators, $\cong\mathsf{M}_8(\mathbb{R})$ |
| $\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^4,\mathbb{C}^4)$ | the antilinear operators |
| $J$ | $J(Q)=iQ$, the complex structure |
| $T_\pm=\tfrac12(T\mp JTJ)$ | the complex-linear and antilinear parts of $T$ |
| $E_{\mu\nu}$ | the matrix units, $\mu,\nu\in\{t,x,y,z\}$ |
| $T(Q)=AQ+B\bar Q$ | the matrix form of a real-linear operator |
| $\mathrm{PGL}_4(\mathbb{C})$ | $\mathrm{GL}_4(\mathbb{C})/\mathbb{C}^{\times}\cong\mathrm{PSL}_4(\mathbb{C})$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space, the basis and the element.
- [The Complex Structure $J$](the-complex-structure-j.html), for the operator $J$ and the linear–antilinear criterion.
- [The Antilinear Maps on $\mathbb{C}^4$](the-antilinear-maps-on-c4.html), for the antilinear maps in detail.
- [The Realification of $\mathbb{C}^4$](the-realification-of-c4.html), for the real basis and the real coordinates.
- [The Matrix Algebra $M_4(\mathbb{C})$](the-matrix-algebra-m4c.html), for the matrix theory of size four.
