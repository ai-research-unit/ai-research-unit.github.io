# __The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$__

## Introduction

This article fixes the three coordinate form families on the complex four-dimensional space: the standard Hermitian form $H$, the standard symmetric complex-bilinear form $B$, and the space of alternating complex-bilinear forms $\Lambda^2(\mathbb{C}^4)^{*}$. It computes their matrices, their symmetries, their actions under the complex structure $J$, the Hodge star and the $3+3$ splitting of the alternating space, the Pfaffian and the three pairings of the four labels.

The space and the element are *The Complex Four-Dimensional Space*; the operator $J$ is *The Complex Structure $J$*. The general theory of sesquilinear forms, their inertia and the unitary group is *The Sesquilinear Forms on $\mathbb{C}^4$*; the general theory of bilinear and alternating forms is *The Bilinear Form* and *The Exterior Algebra*; the real and imaginary parts and all the inertias are *The Realification of $\mathbb{C}^4$*. The C2 counterpart of this article is *The Three Canonical Forms on $\mathbb{C}^2$*.

**The difference from dimension two is the point of the article.** On $\mathbb{C}^2$ the alternating square is one-dimensional, so there is one alternating form up to scalar. On $\mathbb{C}^4$ the alternating space has complex dimension $6$, and **no single alternating form is canonical**: a nondegenerate one requires a pairing of the four labels. The Hermitian form and the bilinear form are canonical, with the identity matrix on the basis.

## The Three Form Spaces

**The sesquilinear forms have complex dimension $16$, the complex-bilinear forms complex dimension $16$, and the alternating forms complex dimension $6$; the Hermitian forms are a real subspace of the sesquilinear ones of real dimension $16$.**

**Definition.** Let $V=\mathbb{C}^4$ with the basis $e_t,\vec e_x,\vec e_y,\vec e_z$.

- A **sesquilinear form** is linear in the first slot and conjugate-linear in the second; the space is $\operatorname{Sesq}(V)$ of complex dimension $16$.
- A **complex-bilinear form** is complex-linear in each slot; the space is $\operatorname{Bil}(V)$ of complex dimension $16$.
- An **alternating form** is a complex-bilinear form $\omega$ with $\omega(Q,Q)=0$ for all $Q$, equivalently $\omega(R,Q)=-\omega(Q,R)$; the space is $\Lambda^2V^{*}$, of complex dimension $\binom{4}{2}=6$.
- A sesquilinear form is **Hermitian** when $S(Q,R)=\overline{S(R,Q)}$; the Hermitian forms form a real subspace of $\operatorname{Sesq}(V)$ of real dimension $16$.

**Proposition (the dimensions).** The bilinear forms are in bijection with $\mathsf{M}_4(\mathbb{C})$ by $B\mapsto(G_{\mu\nu}=B(e_\mu,e_\nu))$; the alternating forms correspond to the skew-symmetric matrices $G^{\mathsf T}=-G$, of complex dimension $6$; the Hermitian forms correspond to the Hermitian matrices $G=G^{\dagger}$, of real dimension $16$.

*Proof.* The correspondence form–matrix is the one of *The Sesquilinear Forms on $\mathbb{C}^4$* with the conjugation removed in the bilinear case. The skew-symmetric $4\times4$ matrices have six independent complex entries, the entries above the diagonal. The Hermitian matrices have four real diagonal entries and six complex entries above the diagonal, that is $4+12=16$ real parameters.

**Remark (the three families are different objects).** A nonzero sesquilinear form is not complex-bilinear: $S(Q,iR)=\bar i\,S(Q,R)=-iS(Q,R)$ while $iS(Q,R)$ is different, so $S=0$ if the two agree. **The Hermitian form is sesquilinear and not bilinear**, the bilinear form $B$ is not sesquilinear, and the alternating forms are the alternating part of the bilinear forms. The three are read together because they are the three coordinate forms of the category, not because they are the same construction.

## The Standard Hermitian Form

**The standard Hermitian form $H(Q,R)=\sum_\mu Q_\mu\bar R_\mu$ has the identity matrix, is positive definite, and is invariant under $\mathrm{U}(4)$.**

**Definition.** The **standard Hermitian form** is
$$
H(Q,R)=\sum_{\mu}Q_\mu\overline{R_\mu}=Q^{\mathsf T}\bar R,
$$
with Gram matrix $I_4$ in the basis $e_t,\vec e_x,\vec e_y,\vec e_z$.

**Proposition (positivity and the norm).** $H(Q,Q)=\sum_\mu\lvert Q_\mu\rvert^2>0$ for $Q\neq0$, so $H$ is positive definite, of inertia $(8,0)$ on the realification. The **norm** is $\lVert Q\rVert=H(Q,Q)^{1/2}$.

*Proof.* The sum of the squared moduli of the four complex coordinates vanishes only when all four coordinates vanish; the inertia is computed in *The Realification of $\mathbb{C}^4$*.

**Proposition (the action of $J$).** The form $H$ satisfies
$$
H(JQ,R)=i\,H(Q,R),\qquad H(Q,JR)=-i\,H(Q,R),\qquad H(JQ,JR)=H(Q,R).
$$
In particular $J$ is skew-Hermitian for $H$: $H(JQ,R)=-H(Q,JR)$.

*Proof.* $H(JQ,R)=H(iQ,R)=iH(Q,R)$; $H(Q,JR)=H(Q,iR)=\bar iH(Q,R)=-iH(Q,R)$; composing the two, $H(JQ,JR)=i(-i)H(Q,R)=H(Q,R)$.

**Proposition (the isometry group).** The isometries of $H$ are the unitary group $\mathrm{U}(4)=\{U:U^{\dagger}U=I_4\}$, of real dimension $16$; the special unitary group $\mathrm{SU}(4)$ has real dimension $15$.

*Proof.* This is *The Sesquilinear Forms on $\mathbb{C}^4$* and *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$*. The condition $H(UQ,UR)=H(Q,R)$ for all $Q,R$ is $U^{\dagger}U=I_4$.

**Remark (the standard form defines the adjoint).** The form $H$ is the form used to define the adjoint $A^{\dagger}$ of an operator and the orthogonal projections; the details are *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$*. **It is a form and not a product**: it pairs two elements into a scalar, and it does not multiply two elements into an element.

## The Standard Bilinear Form

**The standard bilinear form $B(Q,R)=\sum_\mu Q_\mu R_\mu$ is symmetric and nondegenerate, with identity matrix; its isotropic cone is a smooth quadric in $\mathbb{CP}^3$, and its maximal isotropic subspaces are two-dimensional and split into two families.**

**Definition.** The **standard bilinear form** is
$$
B(Q,R)=\sum_{\mu}Q_\mu R_\mu=Q^{\mathsf T}R,
$$
with Gram matrix $I_4$; it is symmetric and nondegenerate.

**Proposition (the action of $J$).** The form $B$ satisfies
$$
B(JQ,R)=i\,B(Q,R)=B(Q,JR),\qquad B(JQ,JR)=-B(Q,R).
$$
Thus $J$ is $B$-skew-adjoint, and $B$ is anti-invariant under the complex structure.

*Proof.* $B(iQ,R)=iB(Q,R)$; $B(Q,iR)=iB(Q,R)$; and $B(iQ,iR)=i^2B(Q,R)=-B(Q,R)$.

**Proposition (the isometry group).** The isometries of $B$ are the complex orthogonal group
$$
\mathrm{O}(4,\mathbb{C})=\{A\in\mathsf{M}_4(\mathbb{C}):A^{\mathsf T}A=I_4\},
$$
of complex dimension $6$; the special orthogonal group $\mathrm{SO}(4,\mathbb{C})$ is the subgroup of determinant one, also of complex dimension $6$.

*Proof.* The condition $B(AQ,AR)=B(Q,R)$ for all $Q,R$ is $A^{\mathsf T}A=I_4$. The group is the complex orthogonal group, of complex dimension $4\cdot3/2=6$; the determinant on $\mathrm{O}(4,\mathbb{C})$ takes the two values $\pm1$, so $\mathrm{SO}(4,\mathbb{C})$ is an open subgroup of the same dimension.

**Theorem (the isotropic cone).** The **isotropic cone** of $B$ is the set
$$
\mathcal{Q}=\{Q\in\mathbb{C}^4:B(Q,Q)=0\}=\{Q:Q_t^2+Q_x^2+Q_y^2+Q_z^2=0\}.
$$
Its projectivisation in $\mathbb{CP}^3$ is a smooth quadric surface, isomorphic to $\mathbb{CP}^1\times\mathbb{CP}^1$. The maximal $B$-isotropic subspaces have complex dimension $2$, and they form two families, each parametrised by a $\mathbb{CP}^1$; a subspace of one family meets every subspace of the other in one complex line, and two distinct subspaces of the same family meet only at the origin.

*Proof.* The quadratic $B(Q,Q)=\sum Q_\mu^2$ is nondegenerate, so its zero locus in $\mathbb{CP}^3$ is a smooth quadric. The change of coordinates
$$
u_1=Q_t+iQ_x,\quad v_1=Q_t-iQ_x,\quad u_2=Q_y+iQ_z,\quad v_2=Q_y-iQ_z
$$
writes $B=u_1v_1+u_2v_2$; the quadric is the image of $\mathbb{CP}^1\times\mathbb{CP}^1$ under the Segre map $([u_1:u_2],[v_1:v_2])\mapsto[u_1v_1:u_1v_2+u_2v_1:u_2v_2]$, equivalently the zero set of $u_1v_1+u_2v_2=0$. The maximal isotropic subspaces of a nondegenerate symmetric form in dimension $4$ have dimension $2$ (Witt index $2$); the two families are the two rulings of the quadric, and the incidence statement is the incidence of the two rulings.

**Proposition (maximal isotropic subspaces in coordinates).** The two families are
$$
L_{[a:b]}=\{(Q):\,u_1=a s,\ u_2=b s,\ v_1=b t,\ v_2=-a t\ \text{for some }s,t\}
$$
and the family with $u$ and $v$ exchanged; every maximal isotropic subspace belongs to exactly one of the two families.

*Proof.* A two-dimensional subspace on $u_1v_1+u_2v_2=0$ is a line in each of the two factors of $\mathbb{CP}^1\times\mathbb{CP}^1$; the two rulings are the two families of lines of the quadric. The equations are the Plücker description of the two rulings.

**Remark (the real picture).** Over $\mathbb{R}$, the real and imaginary parts $\operatorname{Re}B$ and $\operatorname{Im}B$ are real symmetric forms of inertia $(4,4)$ on $\mathbb{R}^8$; the real zero set of $B$ is not the Euclidean sphere. The four inertias of the forms are computed in *The Realification of $\mathbb{C}^4$*. **Over $\mathbb{C}$ no inertia is printed**, a symmetric complex bilinear form having no inertia.

## The Alternating Forms

**The alternating forms form the six-dimensional space $\Lambda^2(\mathbb{C}^4)^{*}$; an alternating form is a skew-symmetric matrix, its square is a multiple of the volume, $\alpha\wedge\alpha=2\operatorname{Pf}(\alpha)\,\mathrm{vol}$, and the multiplier is twice the Pfaffian.**

**Definition.** The **alternating square** of the dual is
$$
\Lambda^2(\mathbb{C}^4)^{*}=\{\omega\in\operatorname{Bil}(V):\omega(Q,Q)=0\ \forall Q\},
$$
with basis $dQ_\mu\wedge dQ_\nu$ for the six pairs $\mu<\nu$ in $\{t,x,y,z\}$, where $dQ_\mu$ is the coordinate functional. An alternating form is written
$$
\omega=\sum_{\mu<\nu}\omega_{\mu\nu}\,dQ_\mu\wedge dQ_\nu,
$$
with a skew-symmetric matrix $\omega_{\mu\nu}=-\omega_{\nu\mu}$.

**Proposition (the dimension and the matrix).** $\Lambda^2(\mathbb{C}^4)^{*}$ has complex dimension $6$, with the basis
$$
dQ_t\wedge dQ_x,\ dQ_t\wedge dQ_y,\ dQ_t\wedge dQ_z,\ dQ_x\wedge dQ_y,\ dQ_x\wedge dQ_z,\ dQ_y\wedge dQ_z.
$$
The matrix is skew-symmetric, with six independent complex entries.

*Proof.* The alternating bilinear forms on a four-dimensional space correspond to skew-symmetric $4\times4$ matrices; such a matrix is determined by its entries above the diagonal, six complex numbers.

**Definition.** The **volume form** is
$$
\mathrm{vol}=dQ_t\wedge dQ_x\wedge dQ_y\wedge dQ_z\in\Lambda^4(\mathbb{C}^4)^{*},
$$
a basis of the one-dimensional top exterior power.

**Theorem (the square of an alternating form and the Pfaffian).** For every $\omega\in\Lambda^2(\mathbb{C}^4)^{*}$,
$$
\omega\wedge\omega=2\,\operatorname{Pf}(\omega)\,\mathrm{vol},
\qquad
\operatorname{Pf}(\omega)=\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy}.
$$
The Pfaffian is a nondegenerate quadratic form on the six-dimensional space $\Lambda^2(\mathbb{C}^4)^{*}$. A form $\omega$ is nondegenerate exactly when $\operatorname{Pf}(\omega)\neq0$.

*Proof.* Expand $\omega\wedge\omega$ in the basis of $\Lambda^4$; the terms with a repeated index vanish, and each of the three pairings of the four indices contributes twice its product, with the signs of the permutation ordering $(t,x,y,z)$: the coefficients are $2\omega_{tx}\omega_{yz}$, $-2\omega_{ty}\omega_{xz}$, $2\omega_{tz}\omega_{xy}$. In the six coordinates $(\omega_{tx},\omega_{ty},\omega_{tz},\omega_{xy},\omega_{xz},\omega_{yz})$ the Pfaffian is the nondegenerate quadratic form $x_1x_6-x_2x_5+x_3x_4$. The matrix of a nondegenerate alternating form has rank $4$, and its Pfaffian is the square root of its determinant, $\det\omega=\operatorname{Pf}(\omega)^2$.

**Corollary (the ranks).** An alternating form on $\mathbb{C}^4$ has rank $0$, $2$ or $4$. Rank $0$ is $\omega=0$; rank $2$ is exactly $\operatorname{Pf}(\omega)=0$ with $\omega\neq0$, that is a decomposable form $\omega=\alpha\wedge\beta$; rank $4$ is $\operatorname{Pf}(\omega)\neq0$, the nondegenerate case.

*Proof.* A skew-symmetric matrix has even rank; in dimension four the possible ranks are $0$, $2$, $4$. A nonzero skew-symmetric matrix of rank $2$ is of the form $\alpha\wedge\beta$ for two independent linear forms, and such a form squares to zero; the Pfaffian vanishes exactly when the rank is at most two.

**Proposition (the alternating forms and the $B$-skew endomorphisms).** The nondegenerate bilinear form $B$ gives an isomorphism
$$
\Lambda^2(\mathbb{C}^4)^{*}\cong\mathfrak{so}_4(\mathbb{C})=\{K\in\mathsf{M}_4(\mathbb{C}):K^{\mathsf T}B+BK=0\},
$$
sending $\omega$ to the unique $K$ with $\omega(Q,R)=B(KQ,R)$, of complex dimension $6$. The correspondence sends the decomposable forms to the rank-two elements of $\mathfrak{so}_4$ and the nondegenerate forms to the invertible skew operators; the volume form belongs to $\Lambda^4$ and not to $\Lambda^2$.

*Proof.* For $\omega$ alternating, $B(KQ,R)=\omega(Q,R)$ defines $K$; the condition $\omega(Q,Q)=0$ is $B(KQ,Q)=0$ for all $Q$, which is $K$ $B$-skew: $B(KQ,R)+B(Q,KR)=0$, that is $K^{\mathsf T}B+BK=0$. The map is a bijection between the six-dimensional spaces because $B$ is nondegenerate. The rank of $\omega$ is the rank of $K$ as a skew operator.

**Remark (no canonical alternating form).** The space $\Lambda^2(\mathbb{C}^4)^{*}$ has dimension $6$, and **there is no element of it selected by the space alone**: the four labels are permuted by the symmetry of the basis, and an alternating form pairs the labels. A nondegenerate alternating form is a choice, and the choice is studied in the next section.

## The Hodge Star and the Splitting

**The Hodge star defined by $B$ and the volume form is an involution of $\Lambda^2(\mathbb{C}^4)^{*}$ with eigenvalues $\pm1$, splitting the six-dimensional space into two three-dimensional halves, the self-dual and the anti-self-dual forms.**

**Definition.** The **Hodge star** on $2$-forms is the linear map $*:\Lambda^2(\mathbb{C}^4)^{*}\to\Lambda^2(\mathbb{C}^4)^{*}$ defined by
$$
\alpha\wedge*\beta=B(\alpha,\beta)\,\mathrm{vol},
$$
where the bilinear form on $\Lambda^2$ induced by $B$ is $B(\alpha,\beta)=\sum_{\mu<\nu}\alpha_{\mu\nu}\beta_{\mu\nu}$.

**Proposition (the star is an involution).** The star satisfies $*^2=\mathrm{id}$, so $\Lambda^2(\mathbb{C}^4)^{*}$ decomposes as
$$
\Lambda^2(\mathbb{C}^4)^{*}=\Lambda^2_+\oplus\Lambda^2_-,
\qquad \dim_{\mathbb{C}}\Lambda^2_+=\dim_{\mathbb{C}}\Lambda^2_-=3,
$$
the **self-dual** and **anti-self-dual** forms.

*Proof.* In the basis $dQ_\mu\wedge dQ_\nu$ the star is given by the permutation of the complementary pair with the sign of the permutation, for instance
$$
*(dQ_t\wedge dQ_x)=dQ_y\wedge dQ_z,\qquad *(dQ_t\wedge dQ_y)=dQ_z\wedge dQ_x,\qquad *(dQ_t\wedge dQ_z)=dQ_x\wedge dQ_y,
$$
and the same formulas with the pairs exchanged. Applying twice returns the original form because the complement of the complement is the original pair and the two permutation signs multiply to one. The eigenvalues are $\pm1$, and the two eigenspaces have equal dimension $3$ because the trace of the involution is zero: the six basis forms are paired into three pairs.

**Explicitly, a basis of the self-dual forms is**
$$
\omega_1=dQ_t\wedge dQ_x+dQ_y\wedge dQ_z,\quad
\omega_2=dQ_t\wedge dQ_y+dQ_z\wedge dQ_x,\quad
\omega_3=dQ_t\wedge dQ_z+dQ_x\wedge dQ_y,
$$
and a basis of the anti-self-dual forms is
$$
\eta_1=dQ_t\wedge dQ_x-dQ_y\wedge dQ_z,\quad
\eta_2=dQ_t\wedge dQ_y-dQ_z\wedge dQ_x,\quad
\eta_3=dQ_t\wedge dQ_z-dQ_x\wedge dQ_y.
$$

**Proposition (the Pfaffian splits).** For $\alpha=\alpha_++\alpha_-$ with $\alpha_\pm\in\Lambda^2_\pm$,
$$
\operatorname{Pf}(\alpha)=\operatorname{Pf}(\alpha_+)+\operatorname{Pf}(\alpha_-),
$$
the two summands being orthogonal for the quadratic form. Over the realification the Pfaffian diagonalises with three coefficients $+1$ and three $-1$, a split quadratic form; over $\mathbb{C}$ every nondegenerate quadratic form in six variables is equivalent to the sum of six squares.

*Proof.* The Pfaffian is the quadratic form $x_1x_6-x_2x_5+x_3x_4$ in the coordinates $(\omega_{tx},\omega_{ty},\omega_{tz},\omega_{xy},\omega_{xz},\omega_{yz})$. In the self-dual and anti-self-dual bases $\omega_i,\eta_i$ this form becomes $\sum_i a_i^2-\sum_i b_i^2$, that is $\operatorname{Pf}(\alpha_+)+\operatorname{Pf}(\alpha_-)$ with $\operatorname{Pf}(\alpha_+)=\sum a_i^2$ and $\operatorname{Pf}(\alpha_-)=-\sum b_i^2$. The decomposition is orthogonal because the star is an $B$-isometry of $\Lambda^2$ and an involution with eigenvalues $\pm1$.

**Remark (the Lie algebra).** Under the isomorphism $\Lambda^2(\mathbb{C}^4)^{*}\cong\mathfrak{so}_4(\mathbb{C})$ the star is the splitting
$$
\mathfrak{so}_4(\mathbb{C})\cong\mathfrak{sl}_2(\mathbb{C})\oplus\mathfrak{sl}_2(\mathbb{C}),
$$
the two three-dimensional simple ideals being the self-dual and the anti-self-dual skew operators. The isomorphism is *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$*.

## The Pairings and the Nondegenerate Alternating Forms

**A nondegenerate alternating form is a choice of pairing of the four labels; the three pairings give six nondegenerate forms, the sums and differences of the pair forms.**

**Definition.** A **pairing** of the four labels is a partition into two unordered pairs. There are three pairings:
$$
\{t,x\}\{y,z\},\qquad \{t,y\}\{x,z\},\qquad \{t,z\}\{x,y\}.
$$

**Proposition (the forms of a pairing).** To the pairing $\{t,x\}\{y,z\}$ are associated the two forms
$$
\omega_1=dQ_t\wedge dQ_x+dQ_y\wedge dQ_z,\qquad
\eta_1=dQ_t\wedge dQ_x-dQ_y\wedge dQ_z,
$$
and similarly for the other two pairings. Each of the six forms is nondegenerate, with Pfaffian $\pm1$; the three sums $\omega_1,\omega_2,\omega_3$ are the self-dual basis, and the three differences $\eta_1,\eta_2,\eta_3$ are the anti-self-dual basis.

*Proof.* The Pfaffians are $\omega_1:\ 1\cdot1-0+0=1$, $\eta_1:\ 1\cdot(-1)=-1$, and similarly for the other two. The self-dual basis is the one displayed above; the differences are the anti-self-dual basis.

**Theorem (the orbit of a nondegenerate alternating form).** The group $\mathrm{GL}_4(\mathbb{C})$ acts transitively on the nondegenerate alternating forms, and the stabiliser of one of them is the symplectic group $\mathrm{Sp}_4(\mathbb{C})$, of complex dimension $10$. The space of nondegenerate alternating forms is the open set $\{\operatorname{Pf}\neq0\}\subset\Lambda^2(\mathbb{C}^4)^{*}$, of complex dimension $6$.

*Proof.* A nondegenerate alternating form has a symplectic basis $f_1,f_2,g_1,g_2$ in which it is $df_1\wedge dg_1+df_2\wedge dg_2$; any two such bases are related by $\mathrm{GL}_4(\mathbb{C})$, so the action is transitive. The stabiliser is the group preserving the form, the complex symplectic group, of dimension $2\cdot4^2-4^2-4^2=10$ (equivalently the dimension of $\mathfrak{sp}_4$, the symmetric square of the four-dimensional space, of dimension $10$). The orbit dimension is $\dim\mathrm{GL}_4-\dim\mathrm{Sp}_4=16-10=6$, which is the dimension of the space of nondegenerate forms.

**Proposition (the Lagrangian subspaces).** Let $\omega$ be a nondegenerate alternating form on $\mathbb{C}^4$. A subspace $W$ is **$\omega$-isotropic** when $\omega(Q,R)=0$ for all $Q,R\in W$; the maximal isotropic subspaces are the **Lagrangian** subspaces and have complex dimension $2$. For the form $\omega_1=dQ_t\wedge dQ_x+dQ_y\wedge dQ_z$, one Lagrangian splitting is
$$
W=\operatorname{span}\{e_t,e_y\},\qquad W'=\operatorname{span}\{e_x,e_z\},
$$
and the two planes $W,W'$ are paired by $\omega_1$.

*Proof.* On a $2k$-dimensional symplectic space the maximal isotropic subspaces have dimension $k=2$; the displayed planes are spanned by vectors paired by $\omega_1$ and are isotropic because the form pairs only a vector of $W$ with a vector of $W'$. The Lagrangian Grassmannian of $\mathrm{Sp}_4(\mathbb{C})$ has complex dimension $2\cdot3/2=3$.

**Remark (the choice).** The three pairings are permuted by the symmetry of the four labels, and **there is no reason to prefer one of them**; the space of nondegenerate alternating forms has dimension $6$, and every one of them is equivalent under the change of basis. The canonical objects are the space $\Lambda^2(\mathbb{C}^4)^{*}$, its Hodge star, its Pfaffian and its splitting; the individual nondegenerate form is a choice.

## The Action of $J$ and the Realification

**The complex structure $J$ acts on the three form families by $H(JQ,JR)=H(Q,R)$, $B(JQ,JR)=-B(Q,R)$ and $\omega(JQ,JR)=-\omega(Q,R)$; the real and imaginary parts of the forms are computed in *The Realification of $\mathbb{C}^4$*.**

**Proposition (the invariance and anti-invariance).** For every $Q,R$:
$$
H(JQ,JR)=H(Q,R),\qquad B(JQ,JR)=-B(Q,R),\qquad \omega(JQ,JR)=-\omega(Q,R)
$$
for every alternating form $\omega$. The Hermitian form is invariant, the bilinear and the alternating forms are anti-invariant.

*Proof.* On a form linear or conjugate-linear in each slot, the two factors of $i$ multiply to $i^2=-1$ for the bilinear and alternating forms; for the Hermitian form one factor is $i$ and the other is $\bar i=-i$, whose product is $1$.

**Remark (the real and imaginary parts).** Write $\omega=a+ib$ with $a,b$ real alternating $2$-forms on $\mathbb{R}^8$; then $a$ and $b$ are both nondegenerate when $\omega$ is, and the Kähler form of the space is
$$
\Omega=-\operatorname{Im}H=\sum_\mu dq_\mu\wedge dq'_\mu,
$$
a real alternating form of rank $8$ not belonging to $\Lambda^2(\mathbb{C}^4)^{*}$. **The Kähler form comes from $H$, not from a holomorphic alternating form.** The computations and the inertias are *The Realification of $\mathbb{C}^4$*.

## Summary

- The three coordinate form families: the Hermitian forms (real dimension $16$), the complex-bilinear forms (complex dimension $16$), the alternating forms $\Lambda^2(\mathbb{C}^4)^{*}$ (complex dimension $6$).
- The standard Hermitian form $H$ has matrix $I_4$, is positive definite, is $J$-invariant and has isometry group $\mathrm{U}(4)$ of real dimension $16$.
- The standard bilinear form $B$ has matrix $I_4$, is symmetric and nondegenerate, is $J$-anti-invariant, has isometry group $\mathrm{O}(4,\mathbb{C})$ of complex dimension $6$, and has isotropic cone the smooth quadric $\mathbb{CP}^1\times\mathbb{CP}^1\subset\mathbb{CP}^3$; maximal isotropic subspaces have dimension $2$ and form two families.
- An alternating form has rank $0,2,4$; $\omega\wedge\omega=2\operatorname{Pf}(\omega)\mathrm{vol}$; $\operatorname{Pf}$ is a nondegenerate quadratic form on the six-dimensional space, and the nondegenerate forms are the open set $\operatorname{Pf}\neq0$, one $\mathrm{GL}_4(\mathbb{C})$-orbit with stabiliser $\mathrm{Sp}_4(\mathbb{C})$ of dimension $10$.
- The Hodge star defined by $B$ and $\mathrm{vol}$ is an involution splitting $\Lambda^2$ into the self-dual and anti-self-dual forms of dimension $3+3$, with $\mathfrak{so}_4(\mathbb{C})\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$.
- No alternating form is canonical: the three pairings of the four labels give the six nondegenerate forms $\omega_i,\eta_i$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $H(Q,R)=\sum_\mu Q_\mu\bar R_\mu$ | the standard Hermitian form |
| $B(Q,R)=\sum_\mu Q_\mu R_\mu$ | the standard bilinear form |
| $\Lambda^2(\mathbb{C}^4)^{*}$ | the alternating forms, complex dimension $6$ |
| $\mathrm{vol}=dQ_t\wedge dQ_x\wedge dQ_y\wedge dQ_z$ | the volume form |
| $\operatorname{Pf}(\omega)=\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy}$ | the Pfaffian |
| $*$ | the Hodge star on $2$-forms, $*^2=\mathrm{id}$ |
| $\omega_1,\omega_2,\omega_3$; $\eta_1,\eta_2,\eta_3$ | the self-dual and anti-self-dual bases |
| $\Omega=\sum_\mu dq_\mu\wedge dq'_\mu$ | the Kähler form, in the realification |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Complex Structure $J$](the-complex-structure-j.html), for the action of $J$ on the forms.
- [The Sesquilinear Forms on $\mathbb{C}^4$](the-sesquilinear-forms-on-c4.html), for the general theory, the inertia and the unitary group.
- [The Realification of $\mathbb{C}^4$](the-realification-of-c4.html), for the real and imaginary parts and the inertias.
- [The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$](the-exterior-square-the-splitting-and-the-klein-quadric-of-c4.html), for the Klein quadric and $\mathfrak{so}_4(\mathbb{C})$.
- [The Three Canonical Forms on $\mathbb{C}^2$](the-three-canonical-forms-on-c2.html), for the dimension-two comparison.
