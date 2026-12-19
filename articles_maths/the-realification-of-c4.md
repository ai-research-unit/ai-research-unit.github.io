# __The Realification of $\mathbb{C}^4$__

## Introduction

The realification of $\mathbb{C}^4$ is the real vector space $\mathbb{C}^4_{\mathbb{R}}$ obtained by forgetting the multiplication by $i$ and keeping only the multiplication by real scalars. As a set and as an abelian group it is the same space; as a vector space it is $\mathbb{R}^8$. This article reads the complex four-dimensional space through its realification: it fixes the real basis and the eight real coordinates, states what the complex structure adds, separates the complex-linear from the antilinear operators, computes the real and imaginary parts of the three coordinate forms and prints all the inertias.

The space and the complex coordinates are *The Complex Four-Dimensional Space*; the operator $J$ is *The Complex Structure $J$*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the general theory of the change of scalars is *The Realification and the Effect of the Change of Scalars*. The dimension-two analogue is *The Realification of $\mathbb{C}^2$*; the complex-linear operators are *The Endomorphisms of $\mathbb{C}^4$*.

**The guiding statement is that the realification loses exactly one datum, the operator $J$, and that every complex notion is a real notion plus a condition of compatibility with $J$.** The article makes the statement precise in the four places where it bears: the dimensions, the maps, the forms with their inertias, and the dictionary.

## The Underlying Real Space

**The realification is the same set with the scalar multiplication restricted to $\mathbb{R}$; it is a real vector space of dimension $8$, with real basis $e_\mu,ie_\mu$ and eight real coordinates $q_\mu,q'_\mu$.**

**Definition.** Let $V=\mathbb{C}^4$. The **realification** $V_{\mathbb{R}}$ is the abelian group $(V,+)$ with the scalar multiplication
$$
\mathbb{R}\times V\longrightarrow V,\qquad (a,Q)\longmapsto aQ,
$$
where the right side is the complex product of $Q$ by the real number $a$. The complex multiplication is forgotten as a structure and remembered as the operator $J$.

**Proposition (the dimension doubles).** $\dim_{\mathbb{R}}\mathbb{C}^4_{\mathbb{R}}=2\dim_{\mathbb{C}}\mathbb{C}^4=8$, and the real basis is
$$
e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z.
$$
The real coordinates are the eight numbers $q_\mu,q'_\mu$ in
$$
\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z+q'_t(ie_t)+q'_x(i\vec e_x)+q'_y(i\vec e_y)+q'_z(i\vec e_z),
\qquad Q_\mu=q_\mu+iq'_\mu.
$$

*Proof.* A complex basis $v_1,\dots,v_n$ gives the real basis $v_1,iv_1,\dots,v_n,iv_n$: it spans, since every complex coefficient splits into its real and imaginary parts, and it is independent over $\mathbb{R}$, since a real relation separates into the real and imaginary parts of a complex relation. Hence the real dimension is $2n=8$.

**Proposition (the matrix of $J$).** In the real basis grouped in the pairs $(e_\mu,ie_\mu)$ the matrix of $J$ is block diagonal with four copies of the rotation block
$$
\begin{pmatrix}0&-1\\1&0\end{pmatrix};
$$
in the ordered basis $e_t,e_x,e_y,e_z,ie_t,ie_x,ie_y,ie_z$ the same matrix is the block matrix with the four copies on the cross blocks. The operator $J$ satisfies $J^2=-I$.

*Proof.* $J(e_\mu)=ie_\mu$ and $J(ie_\mu)=i^2e_\mu=-e_\mu$, so on each pair the matrix is the rotation block; the four pairs are independent.

**Remark (the realification is not a section of the complexification).** The passage from a complex space to a real one has no canonical inverse. **A real space of dimension $8$ is not a complex space until an operator $J$ with $J^2=-I$ is chosen.** The real space $\mathbb{R}^8$ carries a whole family of complex structures: the set of such operators is the homogeneous space
$$
\mathrm{GL}_8(\mathbb{R})/\mathrm{GL}_4(\mathbb{C}),
$$
of real dimension $64-32=32$.

*Proof.* The group $\mathrm{GL}_8(\mathbb{R})$ acts on the set of operators $J$ with $J^2=-I$ by $J\mapsto AJA^{-1}$, and the action is transitive: two such operators are both conjugate to the standard one after a choice of a real basis adapted to each. The stabiliser of the standard $J$ is the set of real matrices commuting with $J$, which is $\mathrm{GL}_4(\mathbb{C})$ by the commutation rule of the next section. The dimension is $64-32=32$.

## Complex-Linear against Antilinear Maps

**A real-linear map of $\mathbb{C}^4$ is complex-linear exactly when it commutes with $J$ and antilinear exactly when it anticommutes, and every real-linear map is the sum of one of each kind.**

**Proposition (the two commutation rules).** A real-linear $T:V\to V$ is complex-linear exactly when $TJ=JT$, and antilinear exactly when $TJ=-JT$.

*Proof.* The complex-linear condition is equivalent to its case $\lambda=i$, which is $T(iQ)=iT(Q)$, that is $TJ=JT$. The antilinear condition is $T(iQ)=-iT(Q)$, that is $TJ=-JT$. The case of a general $\lambda$ follows from the case $\lambda=i$ together with real linearity: $\lambda=a+ib$ gives $T(\lambda Q)=aT(Q)+bT(iQ)=aT(Q)+bJT(Q)$, which is $\lambda T(Q)$ in the first case and $\bar\lambda T(Q)$ in the second.

**Theorem (the splitting of the real endomorphisms).** Every real-linear $T:V\to V$ is uniquely
$$
T=T_++T_-,\qquad T_+=\tfrac12(T-JTJ),\qquad T_-=\tfrac12(T+JTJ),
$$
with $T_+$ complex-linear and $T_-$ antilinear. Hence
$$
\operatorname{End}_{\mathbb{R}}(V)=\operatorname{End}_{\mathbb{C}}(V)\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}(V,V),
$$
the two summands of real dimension $32$ each; the real endomorphism algebra has real dimension $64$.

*Proof.* The operators $T_+$ and $T_-$ are real-linear and satisfy $T_++T_-=T$ and $T_+-T_-=JTJ$. For the commutation, compute
$$
T_+J=\tfrac12(TJ-JTJ^2)=\tfrac12(TJ+JT)=J\tfrac12(T-JTJ)=JT_+,
$$
using $J^2=-I$, so $T_+$ is complex-linear; and
$$
T_-J=\tfrac12(TJ+JTJ^2)=\tfrac12(TJ-JT)=-J\tfrac12(T+JTJ)=-JT_-,
$$
so $T_-$ is antilinear. Uniqueness follows because a map that is both complex-linear and antilinear satisfies $T(iQ)=iT(Q)=-iT(Q)$, hence $T=0$. The dimensions are those of $\mathsf{M}_4(\mathbb{C})$ over $\mathbb{R}$, twice.

**Proposition (the matrix form).** In the complex basis, every real-linear $T$ is
$$
T(Q)=AQ+B\bar Q,\qquad A,B\in\mathsf{M}_4(\mathbb{C}),
$$
where $\bar Q=(\bar Q_t,\bar Q_x,\bar Q_y,\bar Q_z)$. The map is complex-linear exactly when $B=0$ and antilinear exactly when $A=0$.

*Proof.* The expression is real-linear for every pair $(A,B)$, and the two matrices have $32+32=64$ real parameters. Conversely, a real-linear map is determined by its values on the eight real basis vectors, and the pair $(A,B)$ collects the images of the four vectors $e_\mu$ and of the four $ie_\mu$ in the complex basis. The conditions follow from $T(iQ)=iAQ-iB\bar Q$ compared with $iT(Q)=iAQ+iB\bar Q$ and with $-iT(Q)=-iAQ-iB\bar Q$. This is *The Endomorphisms of $\mathbb{C}^4$*.

**Remark (the conjugate space).** The conjugate vector space $\bar V$ has the same abelian group and the scalar multiplication $\lambda\cdot v=\bar\lambda v$. **An antilinear map $V\to V$ is the same thing as a complex-linear map $\bar V\to V$**, and the coefficient conjugation is the identity $V\to\bar V$. The two summands of the splitting are $\operatorname{Hom}_{\mathbb{C}}(V,V)$ and $\operatorname{Hom}_{\mathbb{C}}(\bar V,V)$, each of complex dimension $16$.

## The Realification of the Forms

**Each complex form realifies to two real forms, its real and imaginary parts, and the pair is not arbitrary: the two parts are related by the complex structure, and their inertias are real data that the complex form alone does not display.**

**Definition.** Let $F$ be a complex-bilinear or sesquilinear form on $V$. Its **realification** is the pair of real bilinear forms $\operatorname{Re}F$ and $\operatorname{Im}F$ obtained by restricting to real arguments and taking real and imaginary parts. On the real space the form $H$ is the pair $(\operatorname{Re}H,\operatorname{Im}H)$, and the pair is read with the same formulas.

**Proposition (the Cauchy–Riemann compatibility).** For a complex-bilinear $F$ and real $Q_1,Q_2$,
$$
\operatorname{Re}F(JQ_1,Q_2)=-\operatorname{Im}F(Q_1,Q_2),\qquad
\operatorname{Im}F(JQ_1,Q_2)=\operatorname{Re}F(Q_1,Q_2),
$$
and the same two identities hold with $J$ in the second slot. For the Hermitian form,
$$
\operatorname{Re}H(JQ_1,Q_2)=-\operatorname{Im}H(Q_1,Q_2),\qquad
\operatorname{Im}H(JQ_1,Q_2)=\operatorname{Re}H(Q_1,Q_2),
$$
and $\operatorname{Re}H(JQ_1,JQ_2)=\operatorname{Re}H(Q_1,Q_2)$, $\operatorname{Im}H(JQ_1,JQ_2)=\operatorname{Im}H(Q_1,Q_2)$.

*Proof.* $F(JQ_1,Q_2)=F(iQ_1,Q_2)=iF(Q_1,Q_2)$; taking real and imaginary parts gives the two identities. The second slot is the same computation. For $H$: $H(JQ_1,Q_2)=iH(Q_1,Q_2)$ and $H(Q_1,JQ_2)=-iH(Q_1,Q_2)$; taking the real and imaginary parts gives the two formulas in the second line, and composing the two gives $H(JQ_1,JQ_2)=i(-i)H(Q_1,Q_2)=H(Q_1,Q_2)$, whose real and imaginary parts are the invariance of both.

**Theorem (the inertias).** On the real space $\mathbb{R}^8$, with $Q_\mu=q_\mu+iq'_\mu$ and $R_\mu=r_\mu+ir'_\mu$:

- $\operatorname{Re}H=\sum_\mu(q_\mu r_\mu+q'_\mu r'_\mu)$ is symmetric and positive definite, of inertia $(8,0)$;
- $\operatorname{Im}H=\sum_\mu(q'_\mu r_\mu-q_\mu r'_\mu)$ is alternating and nondegenerate, of rank $8$;
- $\operatorname{Re}B=\sum_\mu(q_\mu r_\mu-q'_\mu r'_\mu)$ is symmetric and nondegenerate, of inertia $(4,4)$;
- $\operatorname{Im}B=\sum_\mu(q_\mu r'_\mu+q'_\mu r_\mu)$ is symmetric and nondegenerate, of inertia $(4,4)$;
- the Kähler form $\Omega=-\operatorname{Im}H=\sum_\mu dq_\mu\wedge dq'_\mu$ is alternating, nondegenerate and positive on the complex lines.

*Proof.* In the real basis $e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z$ the form $\operatorname{Re}H$ is the identity matrix; it is the sum of the eight squares $q_\mu^2+{q'_\mu}^2$, hence of inertia $(8,0)$. The form $\Omega$ is $\sum_\mu dq_\mu\wedge dq'_\mu$; in the paired basis $(e_\mu,ie_\mu)$ its matrix is block diagonal with four copies of $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, of rank $8$. The form $\operatorname{Re}B=\sum_\mu(q_\mu^2-{q'_\mu}^2)$ has four positive and four negative coefficients, inertia $(4,4)$; the form $\operatorname{Im}B=\sum_\mu 2q_\mu q'_\mu$ is block diagonal with four copies of $\begin{pmatrix}0&1\\1&0\end{pmatrix}$, each of eigenvalues $\pm1$, again of inertia $(4,4)$.

**Proposition (the alternating forms).** Let $\alpha\in\Lambda^2(\mathbb{C}^4)^{*}$ and write $\alpha=a+ib$ on the real space, with $a=\operatorname{Re}\alpha$ and $b=\operatorname{Im}\alpha$ real alternating $2$-forms on $\mathbb{R}^8$. The real and imaginary parts vanish on the same real vectors as $\alpha$: $\operatorname{rad}a=\operatorname{rad}b=\operatorname{rad}\alpha$. In particular, if $\alpha$ is nondegenerate then $a$ and $b$ are both nondegenerate of rank $8$; if $\alpha$ has complex rank $2$ then $a$ and $b$ have rank at most $4$.

*Proof.* Suppose $a(v,\cdot)=0$ for a real vector $v$. For every real $w$, using $\alpha(Ju,Jz)=-\alpha(u,z)$ and $J^2=-I$,
$$
\alpha(Jv,w)=\alpha(Jv,J(-Jw))=-\alpha(v,-Jw)=\alpha(v,Jw)=\alpha(v,iw)=i\alpha(v,w)=ia(v,w)-b(v,w),
$$
whose real part is $-b(v,w)$. Hence $a(Jv,w)=-b(v,w)$. Since $Jv$ is a real vector and $a(v,\cdot)=0$ for every real argument, $a(Jv,w)=0$, so $b(v,w)=0$. Therefore $a(v,\cdot)=0$ implies $b(v,\cdot)=0$, so $\alpha(v,\cdot)=0$ on real arguments and by complex bilinearity on all arguments. The converse is immediate, and the same argument with $b$ in place of $a$ shows $\operatorname{rad}a=\operatorname{rad}b=\operatorname{rad}\alpha$. Hence $\alpha$ is nondegenerate exactly when $a$ is (equivalently $b$ is), and in that case both have rank $8$. A complex rank $2$ form has a complex radical of complex dimension $2$, that is a real radical of dimension $4$, so $a$ and $b$ have rank at most $8-4=4$.

**Remark (the real parts are not decomposable when $\alpha$ is).** Even a decomposable complex form can have real and imaginary parts of rank $4$: for $\alpha=dQ_t\wedge dQ_x$ one has $a=dq_t\wedge dq_x-dq'_t\wedge dq'_x$ and $b=dq_t\wedge dq'_x+dq'_t\wedge dq_x$, each of rank $4$. The Pfaffian of $\alpha$ is a complex number, and $\alpha$ is nondegenerate exactly when $\operatorname{Pf}(\alpha)\neq0$.

**Remark (no inertia over $\mathbb{C}$).** The Hermitian form has an inertia, because its diagonal entries are real and the diagonal form has entries $\pm1$; the complex-bilinear and alternating forms have none. **The data printed here are the real data of the realification**: the inertia $(8,0)$ of $\operatorname{Re}H$, the rank $8$ of the symplectic form $\Omega=-\operatorname{Im}H$, and the two inertias $(4,4)$ of $\operatorname{Re}B$ and $\operatorname{Im}B$ are not displayed by the complex forms alone.

**Remark (the Hermitian and the Kähler forms).** The pair $(\operatorname{Re}H,\operatorname{Im}H)$ is the metric and the Kähler form of the flat Hermitian structure; the Kähler form is
$$
\Omega=-\operatorname{Im}H=\sum_\mu dq_\mu\wedge dq'_\mu,
$$
chosen with the sign that makes it positive on the complex lines. **The Kähler form is a real form, not a complex alternating form**; it is the imaginary part of $H$ and belongs to the realification.

## The Dictionary

The complex and the real statements are collected below.

| complex object | real object |
|---|---|
| the set $\mathbb{C}^4$ | the set $\mathbb{R}^8$ |
| addition | addition |
| multiplication by $\lambda\in\mathbb{C}$ | multiplication by $\operatorname{Re}\lambda$ and by $\operatorname{Im}\lambda$ composed with $J$ |
| the complex basis $e_t,\vec e_x,\vec e_y,\vec e_z$ | the real basis $e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z$ |
| $\dim_{\mathbb{C}}=4$ | $\dim_{\mathbb{R}}=8$ |
| a complex subspace $W$ | a real subspace $W$ with $JW=W$ |
| a complex-linear $T$ ($TJ=JT$) | a real-linear map commuting with $J$ |
| an antilinear $T$ ($TJ=-JT$) | a real-linear map anticommuting with $J$ |
| $B$ | $(\operatorname{Re}B,\operatorname{Im}B)$, both inertia $(4,4)$ |
| an alternating $\alpha$ | $(a,b)$, both alternating on $\mathbb{R}^8$ |

More precisely, the entries are:

| complex quantity | real quantity | real data |
|---|---|---|
| $H$ | $\operatorname{Re}H$ | symmetric, inertia $(8,0)$ |
| $H$ | $\operatorname{Im}H=-\Omega$ | alternating, rank $8$ |
| $B$ | $\operatorname{Re}B$ | symmetric, inertia $(4,4)$ |
| $B$ | $\operatorname{Im}B$ | symmetric, inertia $(4,4)$ |
| $\alpha\in\Lambda^2(\mathbb{C}^4)^{*}$ | $a=\operatorname{Re}\alpha$, $b=\operatorname{Im}\alpha$ | alternating, rank $8$ when $\alpha$ is nondegenerate |

**Proposition (the trace and the determinant).** For a complex-linear $A$, the real trace is twice the real part of the complex trace and the real determinant is the square of the modulus of the complex determinant:
$$
\operatorname{tr}_{\mathbb{R}}A=2\operatorname{Re}\operatorname{tr}_{\mathbb{C}}A,
\qquad
\det_{\mathbb{R}}A=\lvert\det_{\mathbb{C}}A\rvert^2.
$$
For an antilinear $T=A\circ c$, with $A$ complex-linear, $\det_{\mathbb{R}}T=\lvert\det_{\mathbb{C}}A\rvert^2$; the coefficient conjugation has real determinant $(-1)^4=1$.

*Proof.* In a complex basis the real matrix of $A$ is block upper triangular with the matrices of multiplication by the entries of $A$ on the diagonal; each block $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ has trace $2a$ and determinant $a^2+b^2$. The sums and products over the diagonal give $2\operatorname{Re}\operatorname{tr}A$ and $\lvert\det A\rvert^2$. The map $c$ fixes the four real basis vectors and negates the four imaginary ones, so its real determinant is $(-1)^4=1$; the formula for $T=Ac$ follows from the multiplicativity of the determinant.

**Remark (the real form).** The real subspace $V_{\mathbb{R}}=\{\sum_\mu q_\mu e_\mu:q_\mu\in\mathbb{R}\}$ has real dimension $4$ and complexification the whole space. The coefficient conjugation has fixed space $V_{\mathbb{R}}$, and the space is the complexification of the real span of the four basis vectors. **The realification $\mathbb{R}^8$ is bigger than the real form $V_{\mathbb{R}}=\mathbb{R}^4$**: the first is the space read over $\mathbb{R}$ with $J$ retained, the second is the fixed space of an antilinear involution. The distinction is *The Complex Structure $J$* and *The Four Conjugations*.

## Summary

- The realification of $\mathbb{C}^4$ is $\mathbb{R}^8$, with real basis $e_\mu,ie_\mu$ and real coordinates $q_\mu,q'_\mu$; the operator $J$ is part of the data, with $J^2=-I$, and in the paired basis it is block diagonal with four rotation blocks.
- A real-linear map is complex-linear exactly when $TJ=JT$ and antilinear exactly when $TJ=-JT$; every real-linear map splits uniquely as $T=T_++T_-$ with $T_\pm=\tfrac12(T\mp JTJ)$.
- $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)$ has real dimension $64$ and splits as $\operatorname{End}_{\mathbb{C}}\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}$; every real-linear map is $T(Q)=AQ+B\bar Q$.
- The real and imaginary parts of the forms have the inertias $\operatorname{Re}H:(8,0)$, $\operatorname{Im}H=-\Omega$ symplectic of rank $8$, $\operatorname{Re}B:(4,4)$, $\operatorname{Im}B:(4,4)$; a nondegenerate complex alternating form has real and imaginary parts alternating of rank $8$.
- The complex structures on $\mathbb{R}^8$ form the set $\mathrm{GL}_8(\mathbb{R})/\mathrm{GL}_4(\mathbb{C})$, of real dimension $32$.
- The realification retains $J$; the real form $V_{\mathbb{R}}\cong\mathbb{R}^4$ is the fixed space of the coefficient conjugation and is a different object.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{C}^4_{\mathbb{R}}$ | the realification, $\mathbb{R}^8$ |
| $e_\mu,ie_\mu$ | the real basis, $\mu\in\{t,x,y,z\}$ |
| $q_\mu,q'_\mu$ | the eight real coordinates, $Q_\mu=q_\mu+iq'_\mu$ |
| $J$ | the complex structure, multiplication by $i$ |
| $T_\pm=\tfrac12(T\mp JTJ)$ | the complex-linear and antilinear parts |
| $\operatorname{Re}H,\operatorname{Im}H$ | the metric and the Kähler form $-\Omega$ |
| $\operatorname{Re}B,\operatorname{Im}B$ | the two symmetric forms of inertia $(4,4)$ |
| $\Omega=\sum_\mu dq_\mu\wedge dq'_\mu$ | the Kähler form |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the real, complex and quaternionic coordinates.
- [The Complex Structure $J$](the-complex-structure-j.html), for $J$ and the linear–antilinear criterion.
- [The Endomorphisms of $\mathbb{C}^4$](the-endomorphisms-of-c4.html), for the splitting of the real algebra.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the complex forms.
- [The Realification of $\mathbb{C}^2$](the-realification-of-c2.html), for the dimension-two analogue.
