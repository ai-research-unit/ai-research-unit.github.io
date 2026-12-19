# __The Antilinear Maps on $\mathbb{C}^4$__

## Introduction

This article treats the conjugate-linear operators on the complex four-dimensional space: their definition, their dimensions, their identification with the complex-linear operators through the coefficient conjugation, their product rules, their involutions and real structures, and their relation to the dual and to the conjugate dual.

The space and the element are *The Complex Four-Dimensional Space*; the operator $J$ and the criterion $TJ=-JT$ are *The Complex Structure $J$*; the coefficient conjugation $\bar{\cdot}$ and the other three involutions are *The Four Conjugations*. The complex-linear operators are *The Endomorphisms of $\mathbb{C}^4$*; the general theory of semilinear maps is *Semilinear Maps* and *The Conjugate Dual*.

**The organising statements are three.** An antilinear map is a complex-linear map followed by the coefficient conjugation; the antilinear maps form a complex vector space of complex dimension $16$ and real dimension $32$; the sum of the complex-linear and the antilinear spaces is the whole real endomorphism algebra.

## The Space of Antilinear Maps

**An antilinear map is additive and conjugates the scalars; the antilinear maps form a complex vector space of complex dimension $16$ and real dimension $32$.**

**Definition.** A map $T:\mathbb{C}^4\to\mathbb{C}^4$ is **antilinear** (or **conjugate-linear**) when
$$
T(Q_1+Q_2)=T(Q_1)+T(Q_2),\qquad T(\lambda Q)=\bar\lambda\,T(Q)
$$
for all $Q,Q_1,Q_2\in\mathbb{C}^4$ and $\lambda\in\mathbb{C}$.

**Proposition (complex-linearity of the space).** The antilinear maps form a complex vector space under addition and the scalar multiplication $(\lambda T)(Q)=\lambda\,T(Q)$, of complex dimension $16$ and real dimension $32$.

*Proof.* The sum of two antilinear maps is antilinear, and $(\lambda T)(\mu Q)=\lambda T(\mu Q)=\lambda\bar\mu T(Q)=\bar\mu(\lambda T)(Q)$, so $\lambda T$ is antilinear. The space is a complex vector space. Its complex dimension is that of $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$, by the next proposition, hence $16$, and its real dimension is $32$.

**Theorem (the identification through the conjugation).** Let $c(Q)=\bar Q$ be the coefficient conjugation of *The Four Conjugations*. A map $T$ is antilinear if and only if $T=A\circ c$ with $A$ complex-linear, and the correspondence $A\mapsto A\circ c$ is an isomorphism of complex vector spaces
$$
\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\longrightarrow\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^4,\mathbb{C}^4).
$$
The inverse sends $T$ to $T\circ c$, since $c^2=\mathrm{id}$.

*Proof.* If $A$ is complex-linear, then $A(c(\lambda Q))=A(\bar\lambda c(Q))=\bar\lambda A(c(Q))$, so $A\circ c$ is antilinear. Conversely, if $T$ is antilinear, then $A=T\circ c$ is complex-linear, because $A(\lambda Q)=T(\bar\lambda c(Q))=\lambda T(c(Q))=\lambda A(Q)$, and $T=A\circ c$. The map $A\mapsto A\circ c$ is complex-linear in $A$ and bijective by the two formulas.

**Remark (the matrix form).** In the complex basis $e_t,\vec e_x,\vec e_y,\vec e_z$, every antilinear map is
$$
T(Q)=A\bar Q,\qquad A\in\mathsf{M}_4(\mathbb{C}),
$$
where $\bar Q=(\bar Q_t,\bar Q_x,\bar Q_y,\bar Q_z)$ is the coordinatewise conjugate. The matrix of $T$ is $A$, and the map $T\mapsto A$ is the identification above. **The matrix is complex-linear as an array and antilinear as a map**: the conjugation sits in the argument, not in the coefficients.

**Proposition (the commutation rule).** An antilinear map $T$ anticommutes with $J$,
$$
TJ=-JT,
$$
and conversely every real-linear map anticommuting with $J$ is antilinear.

*Proof.* $T(JQ)=T(iQ)=\bar i\,T(Q)=-iT(Q)=-J(T(Q))$. Conversely, a real-linear map with $TJ=-JT$ satisfies $T(iQ)=-iT(Q)$, and together with real linearity this gives $T(\lambda Q)=\bar\lambda T(Q)$ for $\lambda=a+ib$. This is the criterion of *The Complex Structure $J$*.

**Remark (what the criterion does not say).** The formula $T=SJ$ with $S$ complex-linear is **not** the form of an antilinear map: $J$ is complex-linear, so $SJ$ is complex-linear. The antilinear maps are $T=A\circ c$, with $c$ the coefficient conjugation, which is antilinear. Equivalently, $T=S\circ J$ with $S$ **antilinear**; that is a tautology.

## Products and Grading

**The product rules depend only on the parity of the two factors; the real endomorphism algebra is the $\mathbb{Z}_2$-graded sum of the even and odd parts.**

**Theorem (the product rules).** For maps of the two kinds:

| first factor | second factor | product |
|---|---|---|
| complex-linear | complex-linear | complex-linear |
| complex-linear | antilinear | antilinear |
| antilinear | complex-linear | antilinear |
| antilinear | antilinear | complex-linear |

*Proof.* The complex-linear times complex-linear case is the definition. For the mixed cases: if $S$ is complex-linear and $T$ antilinear, then $ST(\lambda Q)=S(\bar\lambda T(Q))=\bar\lambda ST(Q)$; similarly $TS(\lambda Q)=T(\lambda S(Q))=\bar\lambda TS(Q)$. If both are antilinear, $ST(\lambda Q)=S(\bar\lambda T(Q))=\lambda ST(Q)$. The four rows are the whole table.

**Proposition (invertibility).** An antilinear map $T=A\circ c$ is invertible exactly when $A$ is invertible; its inverse is $T^{-1}=c\circ A^{-1}$, which is antilinear, and $\det_{\mathbb{C}}A$ (the determinant of the matrix) is nonzero exactly when $T$ is invertible.

*Proof.* $T$ is the composite of $c$ and $A$, both bijections when $A$ is invertible; conversely if $T$ is invertible then $A=T\circ c$ is invertible. The inverse $(A\circ c)^{-1}=c^{-1}\circ A^{-1}=c\circ A^{-1}$ is the composite of a complex-linear and an antilinear map, hence antilinear.

**Remark (the space is not an algebra).** Sums of antilinear maps are antilinear, but the product of two antilinear maps is complex-linear. **The antilinear space is an $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$-bimodule and not a subalgebra** of $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)$.

**Theorem (the splitting).** The real endomorphism algebra splits as
$$
\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)=\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^4,\mathbb{C}^4),
$$
a direct sum of two real spaces of real dimension $32$,
$$
T=T_++T_-,\qquad T_+=\tfrac12(T-JTJ),\qquad T_-=\tfrac12(T+JTJ).
$$

*Proof.* This is the splitting of *The Endomorphisms of $\mathbb{C}^4$* and *The Complex Structure $J$*, read with the commutation rule above.

## Antilinear Involutions and Real Structures

**An antilinear involution is a real structure on the complex space; an antilinear map with square minus the identity is a quaternionic structure. Both are classified up to the action of $\mathrm{GL}_4(\mathbb{C})$.**

**Definition.** An **antilinear involution** is an antilinear map $\sigma$ with $\sigma^2=\mathrm{id}$. Its fixed space $V^{\sigma}=\{Q:\sigma(Q)=Q\}$ is a real form of $V$: a real subspace of real dimension $4$ such that $V=V^{\sigma}\oplus iV^{\sigma}$ as a real space.

**Proposition (the standard real structure).** The coefficient conjugation $c(Q)=\bar Q$ is an antilinear involution whose fixed space is the real span
$$
V_{\mathbb{R}}=\operatorname{span}_{\mathbb{R}}\{e_t,\vec e_x,\vec e_y,\vec e_z\},
$$
of real dimension $4$. Every antilinear involution $\sigma$ has a fixed space of real dimension $4$, and there is a complex basis of $V$ in which $\sigma$ is the coefficient conjugation.

*Proof.* The coefficient conjugation fixes exactly the elements with real coefficients. For a general $\sigma$, the identities $\tfrac12(Q+\sigma Q)+\tfrac12(Q-\sigma Q)$ split $Q$ into the fixed part and the anti-fixed part, and $\sigma$ sends $iQ$ to $-i\sigma Q$, so the fixed space is totally real of real dimension $\dim_{\mathbb{R}}V/2=4$. To put $\sigma$ in standard form, choose a real basis of the fixed space; its $i$-multiples are the images under $\sigma$ of minus themselves, so $\sigma$ acts on the complex coordinates by conjugation. In particular every antilinear involution is conjugate to $c$ by an element of $\mathrm{GL}_4(\mathbb{C})$ of determinant one after scaling.

**Definition.** A **quaternionic structure** on $V$ is an antilinear map $j$ with $j^2=-I$.

**Proposition (the standard quaternionic structure).** Let $j$ act on the pair of coefficients $(Q_t,Q_x)$ and on $(Q_y,Q_z)$ by
$$
j(Q_t,Q_x,Q_y,Q_z)=(-\bar Q_x,\bar Q_t,-\bar Q_z,\bar Q_y).
$$
Then $j$ is antilinear and $j^2=-I$, and the space $\mathbb{C}^4$ with $j$ is a two-dimensional right vector space over the quaternions. Every quaternionic structure is conjugate to this one.

*Proof.* The map is additive and conjugates scalars; applying it twice gives $(-Q_t,-Q_x,-Q_y,-Q_z)$. The quaternion multiplication by $i,j,k$ is read from the two complex pairs: $j$ is multiplication on the right by the quaternion unit $j$ on $\mathbb{H}^2$, and the commutation relations of the quaternion units give $j^2=-1$. Conversely, if $j^2=-I$, choose a nonzero vector $v$ and consider the real span of $v$ and $jv$; on it $j$ is a complex structure, and the quaternion relations give the decomposition into two such pairs.

**Remark (the classification).** Up to $\mathrm{GL}_4(\mathbb{C})$, the antilinear maps with square $+\mathrm{id}$ form one class, of fixed space of real dimension $4$; the maps with square $-\mathrm{id}$ form one class, with no fixed vector. **There is no third class** in complex dimension four: an antilinear map $T$ satisfies $T^2=\mathrm{id}$ or $T^2=-\mathrm{id}$ after scaling by a positive real number in the second case, and the real dimension of the space fixes the two cases.

**Remark (real forms).** A real form of $\mathbb{C}^4$ is the fixed space of an antilinear involution; a quaternionic structure gives $\mathbb{C}^4$ the structure of a two-dimensional quaternionic space. The two are the two real forms of the complex space in the sense of the classification of real structures; the quaternionic structure is not a real form, its fixed space being the origin. The distinction is the one recorded in *The Complex Structure $J$* and *The Four Conjugations*.

## The Conjugate Dual and the Sesquilinear Pairing

**A sesquilinear form linear in the first slot and conjugate-linear in the second is the same thing as a map of $V$ into the conjugate dual.**

**Definition.** The **conjugate vector space** $\bar V$ is the abelian group $V$ with the scalar multiplication $\lambda\cdot Q=\bar\lambda Q$. The **conjugate dual** is $\bar V^{*}=\operatorname{Hom}_{\mathbb{C}}(\bar V,\mathbb{C})$, the space of antilinear functionals on $V$.

**Proposition (the identifications).** The spaces $\operatorname{Hom}_{\bar{\mathbb{C}}}(V,V)$, $\operatorname{Hom}_{\mathbb{C}}(\bar V,V)$ and $\operatorname{Hom}_{\mathbb{C}}(V,\bar V)$ are canonically isomorphic, each of complex dimension $16$; the spaces $\bar V^{*}$ and $V^{*}$ each have complex dimension $4$.

*Proof.* A complex-linear map $\bar V\to V$ is the same as an antilinear map $V\to V$ by the definition of the scalar multiplication on $\bar V$; a complex-linear map $V\to\bar V$ is the composite of an antilinear map with the identity $c:V\to\bar V$, which is conjugate-linear. The dimensions follow from $\dim_{\mathbb{C}}\operatorname{End}_{\mathbb{C}}(V)=16$ and $\dim_{\mathbb{C}}V^{*}=\dim_{\mathbb{C}}\bar V=4$.

**Theorem (a sesquilinear form is a map to the conjugate dual).** Let $S:V\times V\to\mathbb{C}$ be linear in the first slot and conjugate-linear in the second. The map
$$
\Phi_S:V\longrightarrow V^{*},\qquad \Phi_S(Q)(R)=S(R,Q)
$$
is conjugate-linear, and $S\mapsto\Phi_S$ is a bijection between the sesquilinear forms on $V$ and the antilinear maps $V\to V^{*}$. Equivalently, it is a bijection with $\operatorname{Hom}_{\mathbb{C}}(\bar V,V^{*})$.

*Proof.* For fixed $R$, the map $R\mapsto S(R,Q)$ is linear, so $\Phi_S(Q)\in V^{*}$; in $Q$, $\Phi_S(\lambda Q)(R)=S(R,\lambda Q)=\bar\lambda S(R,Q)$, so $\Phi_S$ is conjugate-linear. Conversely, a conjugate-linear $\Phi:V\to V^{*}$ produces the form $S(R,Q)=\Phi(Q)(R)$, which is linear in $R$ and conjugate-linear in $Q$. The two constructions are inverse.

**Remark (nondegeneracy and the adjoint).** The form $S$ is nondegenerate exactly when $\Phi_S$ is bijective. With the standard Hermitian form $H$, the map $\Phi_H$ is a conjugate-linear isomorphism $V\to V^{*}$, and the adjoint of a complex-linear operator is defined through it: $H(AQ,R)=H(Q,A^{\dagger}R)$, that is $A^{\dagger}=\Phi_H^{-1}\circ A^{*}\circ\Phi_H$, where $A^{*}$ is the dual map. The two adjoints of an operator, the dual transpose and the Hermitian adjoint, are read from the same diagram.

**Remark (the alternating and bilinear cases).** A complex bilinear form $B(Q,R)$ gives a complex-linear map $\Phi_B:V\to V^{*}$, $Q\mapsto B(Q,\cdot)$, and a nondegenerate alternating form gives a symplectic isomorphism $V\to V^{*}$, whose inverse is its negative after the transpose. The three identifications $V\cong V^{*}$ are *The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing*.

## Summary

- An antilinear map is additive and conjugates the scalars; the antilinear maps form a complex vector space of complex dimension $16$ and real dimension $32$.
- $T$ is antilinear if and only if $T=A\circ c$ with $A$ complex-linear and $c$ the coefficient conjugation, and if and only if $TJ=-JT$.
- The product rules depend only on the parity: antilinear times antilinear is complex-linear, and the mixed products are antilinear; the antilinear space is an $\operatorname{End}_{\mathbb{C}}$-bimodule and not a subalgebra.
- An antilinear involution is a real structure of fixed real dimension $4$, conjugate to the coefficient conjugation; the antilinear maps with square $-I$ are quaternionic structures, conjugate to multiplication by the quaternion unit $j$ on $\mathbb{H}^2$.
- A sesquilinear form is an antilinear map $V\to V^{*}$, and the standard Hermitian form is a conjugate-linear isomorphism $V\to V^{*}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^4,\mathbb{C}^4)$ | the antilinear maps |
| $c(Q)=\bar Q$ | the coefficient conjugation |
| $T=A\circ c$ | the form of an antilinear map |
| $TJ=-JT$ | the criterion for antilinearity |
| $\bar V$ | the conjugate space, scalar multiplication $\lambda\cdot Q=\bar\lambda Q$ |
| $\bar V^{*}$ | the conjugate dual, antilinear functionals on $V$ |
| $\sigma$ | an antilinear involution, real structure |
| $j$ | a quaternionic structure, $j^2=-I$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Complex Structure $J$](the-complex-structure-j.html), for $J$ and the commutation criterion.
- [The Four Conjugations](the-four-conjugations.html), for the coefficient conjugation and the Klein four-group.
- [The Endomorphisms of $\mathbb{C}^4$](the-endomorphisms-of-c4.html), for the splitting of the real algebra.
- [The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing](the-dual-of-c4-and-the-sesquilinear-pairing.html), for the dual and the conjugate dual.
