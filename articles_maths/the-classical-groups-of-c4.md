# __The Classical Groups of $\mathbb{C}^4$__

## Introduction

This article collects the classical groups attached to the complex four-dimensional space: the general linear group $\mathrm{GL}_4(\mathbb{C})$ and the special linear group $\mathrm{SL}_4(\mathbb{C})$, the unitary groups $\mathrm{U}(4)$, $\mathrm{SU}(4)$, the projective unitary groups, the orthogonal groups $\mathrm{O}(4,\mathbb{C})$, $\mathrm{SO}(4,\mathbb{C})$ and the compact $\mathrm{O}(4)$, $\mathrm{SO}(4)$, and the symplectic groups $\mathrm{Sp}_4(\mathbb{C})$ and $\mathrm{Sp}(2)$.

The space and the element are *The Complex Four-Dimensional Space*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the sesquilinear forms are *The Sesquilinear Forms on $\mathbb{C}^4$*; the exterior square and the splitting of $\mathfrak{so}_4$ are *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$*. The general theory of the classical groups is *The Classical Groups*.

**Each group is the stabiliser of a form: $\mathrm{GL}$ of no form, $\mathrm{SL}$ of the volume form, $\mathrm{U}$ of the Hermitian form, $\mathrm{O}$ of the bilinear form, $\mathrm{Sp}$ of the alternating form.** The article states the definitions, the dimensions, the inclusions and the low-dimensional isomorphisms.

## The Linear and Unitary Groups

**The general linear group has complex dimension $16$; the special linear group is its determinant-one subgroup of complex dimension $15$; the unitary group is the compact real form, of real dimension $16$, and the special unitary group has real dimension $15$.**

**Definition.** The **general linear group** is
$$
\mathrm{GL}_4(\mathbb{C})=\{A\in\mathsf{M}_4(\mathbb{C}):\det A\neq0\},
$$
the **special linear group** is $\mathrm{SL}_4(\mathbb{C})=\{A:\det A=1\}$, the **unitary group** is
$$
\mathrm{U}(4)=\{A\in\mathsf{M}_4(\mathbb{C}):A^{\dagger}A=I\}=\{A:A\text{ preserves }H\},
$$
and the **special unitary group** is $\mathrm{SU}(4)=\mathrm{U}(4)\cap\mathrm{SL}_4(\mathbb{C})$.

**Theorem (dimensions).** The dimensions are:

| group | scalar field | complex dimension | real dimension |
|---|---|---|---|
| $\mathrm{GL}_4(\mathbb{C})$ | $\mathbb{C}$ | $16$ | $32$ |
| $\mathrm{SL}_4(\mathbb{C})$ | $\mathbb{C}$ | $15$ | $30$ |
| $\mathrm{U}(4)$ | real compact form | — | $16$ |
| $\mathrm{SU}(4)$ | real compact form | — | $15$ |
| $\mathrm{PGL}_4(\mathbb{C})=\mathrm{PSL}_4(\mathbb{C})$ | $\mathbb{C}$ | $15$ | $30$ |
| $\mathrm{PU}(4)=\mathrm{U}(4)/\mathrm{U}(1)$ | real compact form | — | $15$ |
| $\mathrm{PSU}(4)=\mathrm{SU}(4)/\mu_4$ | real compact form | — | $15$ |

*Proof.* $\mathrm{GL}_4(\mathbb{C})$ is the open set of invertible $4\times4$ matrices, of complex dimension $16$. The determinant is a homomorphism onto $\mathbb{C}^{\times}$, so its kernel has codimension one: $15$. The group $\mathrm{U}(4)$ is the stabiliser of the positive definite Hermitian form, equivalently the fixed points of the involution $A\mapsto(A^{\dagger})^{-1}$ of $\mathrm{GL}_4(\mathbb{C})$; its Lie algebra is the skew-Hermitian matrices, of real dimension $16$. The condition $\det=1$ cuts one real dimension (the trace of a skew-Hermitian matrix is purely imaginary), giving $15$. The projective quotients divide by the scalars: $\mathrm{PGL}_4$ has complex dimension $15$ because the scalars form a complex line; $\mathrm{PU}(4)=\mathrm{U}(4)/\mathrm{U}(1)$ has real dimension $15$; $\mathrm{PSU}(4)$ is the quotient of $\mathrm{SU}(4)$ by its centre $\mu_4$, of real dimension $15$.

**Proposition (the embeddings and the compact form).** On the realification $\mathbb{R}^8$, the unitary group is $\mathrm{GL}_4(\mathbb{C})\cap\mathrm{O}(8)$, and $\mathrm{U}(4)$ is a maximal compact subgroup of $\mathrm{GL}_4(\mathbb{C})$; $\mathrm{SU}(4)$ is a maximal compact subgroup of $\mathrm{SL}_4(\mathbb{C})$. The centre of $\mathrm{U}(4)$ is $\mathrm{U}(1)$, the scalar matrices, and the centre of $\mathrm{SU}(4)$ is $\mu_4=\{i^kI:k=0,1,2,3\}$.

*Proof.* A complex-linear map preserves $H$ exactly when it is complex-linear and preserves the real Euclidean form $\operatorname{Re}H$, so $\mathrm{U}(4)=\mathrm{GL}_4(\mathbb{C})\cap\mathrm{O}(8)$ inside $\mathrm{GL}_8(\mathbb{R})$. The maximal compactness is the standard polar decomposition: every invertible $A$ is $U\lvert A\rvert$ with $U\in\mathrm{U}(4)$ and $\lvert A\rvert$ positive, and every positive matrix is the exponential of a Hermitian matrix, so $\mathrm{U}(4)$ is a deformation retract. The centres are the scalar matrices in the respective groups.

**Remark (the projective quotients).** The scalar centre acts trivially on the projective space $\mathbb{CP}^3$, so the projective linear group is the group of projective transformations; **the quotient is not an accident of notation: $\mathrm{PGL}_4(\mathbb{C})$ acts faithfully on $\mathbb{CP}^3$, and $\mathrm{PU}(4)$ is its compact real form.** The finite centre $\mu_4$ of $\mathrm{SU}(4)$ is invisible in the adjoint representation, and the quotient $\mathrm{PSU}(4)$ acts by conjugation on $\mathfrak{su}(4)$.

## The Orthogonal and Symplectic Groups

**The orthogonal group preserves the bilinear form and has complex dimension $6$; the symplectic group preserves an alternating form and has complex dimension $10$.**

**Definition.** The **orthogonal group** of the standard bilinear form $B$ is
$$
\mathrm{O}(4,\mathbb{C})=\{A\in\mathsf{M}_4(\mathbb{C}):A^{\mathsf T}A=I\}=\{A:B(AQ,AR)=B(Q,R)\},
$$
and the **special orthogonal group** is $\mathrm{SO}(4,\mathbb{C})=\mathrm{O}(4,\mathbb{C})\cap\mathrm{SL}_4(\mathbb{C})$. The **symplectic group** of a nondegenerate alternating form $\omega$ is
$$
\mathrm{Sp}_4(\mathbb{C})=\{A\in\mathsf{M}_4(\mathbb{C}):\omega(AQ,AR)=\omega(Q,R)\}.
$$
The compact real forms are $\mathrm{O}(4)=\mathrm{O}(4,\mathbb{C})\cap\mathrm{U}(4)$, $\mathrm{SO}(4)=\mathrm{SO}(4,\mathbb{C})\cap\mathrm{U}(4)$ and the compact symplectic group $\mathrm{Sp}(2)=\mathrm{Sp}_4(\mathbb{C})\cap\mathrm{U}(4)$.

**Theorem (dimensions).** The dimensions are:

| group | complex dimension | real dimension | defining form |
|---|---|---|---|
| $\mathrm{O}(4,\mathbb{C})$ | $6$ | $12$ | $B$ |
| $\mathrm{SO}(4,\mathbb{C})$ | $6$ | $12$ | $B$, orientation |
| $\mathrm{Sp}_4(\mathbb{C})$ | $10$ | $20$ | $\omega$ |
| $\mathrm{O}(4)$ | — | $6$ | $B$ restricted to the real form $\mathbb{R}^4$ |
| $\mathrm{SO}(4)$ | — | $6$ | $B$ restricted to the real form, orientation |
| $\mathrm{Sp}(2)$ | — | $10$ | $\omega$ and $H$ |

*Proof.* $\mathrm{SO}(4,\mathbb{C})$ has Lie algebra the skew-symmetric matrices, of complex dimension $\binom{4}{2}=6$; $\mathrm{O}(4,\mathbb{C})$ has the same dimension because the determinant takes the two values $\pm1$. The symplectic group has Lie algebra $\{X:X^{\mathsf T}\Omega+\Omega X=0\}$ for a skew-symmetric invertible $\Omega$; the condition is the symmetry of $\Omega X$, which has $\binom{4+1}{2}=10$ independent entries, and the map $X\mapsto\Omega X$ is an isomorphism onto the symmetric matrices, so the dimension is $10$. The compact real forms have the same real dimension as the complex dimension of the complex group, because the complex group is the complexification of its compact form and the dimension is unchanged on the Lie algebra.

**Proposition (the inclusions).** With the standard forms,
$$
\mathrm{SU}(4)\subset\mathrm{SL}_4(\mathbb{C}),\qquad
\mathrm{SO}(4)\subset\mathrm{SU}(4),\qquad
\mathrm{Sp}(2)\subset\mathrm{SU}(4),\qquad
\mathrm{SO}(4,\mathbb{C})\subset\mathrm{SL}_4(\mathbb{C}),\qquad
\mathrm{Sp}_4(\mathbb{C})\subset\mathrm{SL}_4(\mathbb{C}),
$$
and $\mathrm{O}(4)=\mathrm{O}(4,\mathbb{C})\cap\mathrm{U}(4)$, $\mathrm{Sp}(2)=\mathrm{Sp}_4(\mathbb{C})\cap\mathrm{U}(4)$.

*Proof.* The determinant of a complex orthogonal matrix is $\pm1$, so $\mathrm{SO}\subset\mathrm{SL}$; the symplectic form is alternating, so a symplectic matrix has determinant one (the Pfaffian identity: $\operatorname{Pf}(A^{\mathsf T}\Omega A)=\det A\operatorname{Pf}(\Omega)$), giving $\mathrm{Sp}_4\subset\mathrm{SL}_4$. A real orthogonal matrix is unitary, giving $\mathrm{SO}(4)\subset\mathrm{U}(4)\cap\mathrm{SL}=\mathrm{SU}(4)$. A quaternionic-linear matrix is unitary and has determinant one; this is $\mathrm{Sp}(2)\subset\mathrm{SU}(4)$. The intersections with $\mathrm{U}(4)$ give the compact real forms.

## The Low-Dimensional Isomorphisms

**The four-dimensional groups have the following exceptional isomorphisms: $\mathrm{SL}_2\times\mathrm{SL}_2$ covers $\mathrm{SO}_4(\mathbb{C})$, $\mathfrak{sl}_4\cong\mathfrak{so}_6$ and $\mathfrak{sp}_4\cong\mathfrak{so}_5$.**

**Theorem (the orthogonal group in dimension four).** The Hodge star on $\Lambda^2\mathbb{C}^4$ gives
$$
\mathfrak{so}_4(\mathbb{C})\cong\mathfrak{sl}_2(\mathbb{C})\oplus\mathfrak{sl}_2(\mathbb{C}),
\qquad
\mathrm{Spin}(4,\mathbb{C})\cong\mathrm{SL}_2(\mathbb{C})\times\mathrm{SL}_2(\mathbb{C}),
\qquad
\mathrm{SO}(4,\mathbb{C})\cong(\mathrm{SL}_2(\mathbb{C})\times\mathrm{SL}_2(\mathbb{C}))/\{\pm(I,I)\}.
$$
On the compact real form, $\mathrm{Spin}(4)\cong\mathrm{SU}(2)\times\mathrm{SU}(2)$ and $\mathrm{SO}(4)\cong(\mathrm{SU}(2)\times\mathrm{SU}(2))/\{\pm(I,I)\}$; the double cover is the two-to-one covering $\mathrm{Spin}(4)\to\mathrm{SO}(4)$.

*Proof.* This is *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$*: the star splits $\Lambda^2\mathbb{C}^4\cong\mathfrak{so}_4$ into two three-dimensional ideals, each isomorphic to $\mathfrak{sl}_2$, and the simply connected group is the product of the two $\mathrm{SL}_2$'s. The compact form is obtained by taking the compact real form $\mathrm{SU}(2)$ of each factor.

**Theorem (the other exceptional isomorphisms).** In dimensions four and five there are the isomorphisms of complex Lie algebras
$$
\mathfrak{sl}_4(\mathbb{C})\cong\mathfrak{so}_6(\mathbb{C}),\qquad
\mathfrak{sp}_4(\mathbb{C})\cong\mathfrak{so}_5(\mathbb{C}),
$$
hence at the group level $\mathrm{SL}_4(\mathbb{C})\cong\mathrm{Spin}(6,\mathbb{C})$ and $\mathrm{Sp}_4(\mathbb{C})\cong\mathrm{Spin}(5,\mathbb{C})$, and on the compact real forms $\mathrm{SU}(4)\cong\mathrm{Spin}(6)$ and $\mathrm{Sp}(2)\cong\mathrm{Spin}(5)$.

*Proof.* The space $\Lambda^2\mathbb{C}^4$ has dimension $6$, and the pairing
$$
\Lambda^2\mathbb{C}^4\times\Lambda^2\mathbb{C}^4\longrightarrow\mathbb{C},\qquad (\alpha,\beta)\longmapsto\frac{\alpha\wedge\beta}{\mathrm{vol}},
$$
is nondegenerate and symmetric (since $\deg\alpha=2$). The group $\mathrm{SL}_4(\mathbb{C})$ acts on $\Lambda^2\mathbb{C}^4$ preserving this form, giving an injective homomorphism $\mathrm{SL}_4(\mathbb{C})\to\mathrm{SO}_6(\mathbb{C})$; the differential is injective and both Lie algebras have dimension $15$, so $\mathfrak{sl}_4\cong\mathfrak{so}_6$ and, both groups being simply connected, $\mathrm{SL}_4(\mathbb{C})\cong\mathrm{Spin}(6,\mathbb{C})$. For the symplectic case, let $\omega^{-1}\in\Lambda^2\mathbb{C}^4$ be the bivector inverse of $\omega$; it spans a one-dimensional invariant subspace of $\Lambda^2\mathbb{C}^4$. The quotient $\Lambda^2\mathbb{C}^4/\mathbb{C}\omega^{-1}$ has dimension $5$, and the action of $\mathrm{Sp}_4(\mathbb{C})$ on it preserves a nondegenerate symmetric bilinear form; the differential gives $\mathfrak{sp}_4\cong\mathfrak{so}_5$, and the simply connected groups satisfy $\mathrm{Sp}_4(\mathbb{C})\cong\mathrm{Spin}(5,\mathbb{C})$. The compact real forms are obtained by restricting to the compact forms $\mathrm{SU}(4)$ and $\mathrm{Sp}(2)$, giving $\mathrm{SU}(4)\cong\mathrm{Spin}(6)$ and $\mathrm{Sp}(2)\cong\mathrm{Spin}(5)$.

**Remark (the exceptional isomorphisms are not of the defining representations).** **$\mathrm{SU}(4)$ is not the same group as $\mathrm{SO}(6)$ acting on the same space; the isomorphism changes the representation**: the standard $\mathbb{C}^4$ of $\mathrm{SU}(4)$ corresponds to the half-spin representation of $\mathrm{Spin}(6)$, and the vector representation of $\mathrm{SO}(6)$ corresponds to $\Lambda^2\mathbb{C}^4$. The two groups are isomorphic as abstract groups ($\mathrm{SU}(4)\cong\mathrm{Spin}(6)$) and have the same dimension $15$ and the same Lie algebra.

## The Dictionary of Forms and Groups

**The group is the stabiliser of the form, and the three families of forms give the three families of classical groups.**

| form | group | complex dimension | compact real form |
|---|---|---|---|
| none (volume only) | $\mathrm{GL}_4(\mathbb{C})$, $\mathrm{SL}_4(\mathbb{C})$ | $16$, $15$ | $\mathrm{U}(4)$, $\mathrm{SU}(4)$ |
| Hermitian $H$ | $\mathrm{U}(4)$, $\mathrm{SU}(4)$ | — | real dimension $16$, $15$ |
| symmetric bilinear $B$ | $\mathrm{O}(4,\mathbb{C})$, $\mathrm{SO}(4,\mathbb{C})$ | $6$ | $\mathrm{O}(4)$, $\mathrm{SO}(4)$, real dimension $6$ |
| alternating $\omega$ | $\mathrm{Sp}_4(\mathbb{C})$ | $10$ | $\mathrm{Sp}(2)$, real dimension $10$ |

**Proposition (the Lie algebras).** The Lie algebras are
$$
\mathfrak{gl}_4=\mathsf{M}_4(\mathbb{C}),\quad
\mathfrak{sl}_4=\{X:\operatorname{tr}X=0\},\quad
\mathfrak{u}(4)=\{X:X^{\dagger}=-X\},\quad
\mathfrak{su}(4)=\{X:X^{\dagger}=-X,\ \operatorname{tr}X=0\},
$$
$$
\mathfrak{so}_4=\{X:X^{\mathsf T}=-X\},\quad
\mathfrak{sp}_4=\{X:X^{\mathsf T}\Omega+\Omega X=0\}.
$$
Since the forms satisfy $A$ preserves the form exactly when $A^{\mathsf T}GA=G$ (respectively $G^{\dagger}$), the Lie algebra condition is $X^{\mathsf T}G+GX=0$.

*Proof.* Differentiate the identity $A(t)^{\mathsf T}GA(t)=G$ at $t=0$ with $A(0)=I$ and $\dot A(0)=X$: $X^{\mathsf T}G+GX=0$. For the Hermitian group replace $G$ by $I$ and transpose by adjoint, giving $X^{\dagger}+X=0$. The dimensions are the number of free entries: $16$, $15$, $16$ real, $15$ real, $6$, $10$.

**Remark (three families, not one).** The groups are distinct: $\mathrm{U}(4)$ and $\mathrm{Sp}(2)$ are both inside $\mathrm{SU}(4)$ but are not conjugate in $\mathrm{GL}_4(\mathbb{C})$ (the first stabilises a Hermitian form, the second an alternating form); $\mathrm{SO}(4,\mathbb{C})$ is inside $\mathrm{SL}_4(\mathbb{C})$ and has dimension $6$. **The classification of the classical groups is the classification of the three families of forms**, and the low-dimensional coincidences are the isomorphisms of the Lie algebras of the last section.

## Summary

- $\mathrm{GL}_4(\mathbb{C})$ has complex dimension $16$; $\mathrm{SL}_4$ has $15$; $\mathrm{U}(4)$ and $\mathrm{SU}(4)$ are the compact real forms of real dimensions $16$ and $15$; $\mathrm{PGL}_4\cong\mathrm{PSL}_4$ and $\mathrm{PU}(4)$, $\mathrm{PSU}(4)$ have dimensions $15$.
- $\mathrm{O}(4,\mathbb{C})$ and $\mathrm{SO}(4,\mathbb{C})$ have complex dimension $6$; $\mathrm{Sp}_4(\mathbb{C})$ has complex dimension $10$; the compact real forms are $\mathrm{O}(4)$, $\mathrm{SO}(4)$, $\mathrm{Sp}(2)$ of real dimensions $6$, $6$, $10$.
- The groups are the stabilisers of the forms: $\mathrm{GL}$ of none, $\mathrm{SL}$ of the volume, $\mathrm{U}$ of $H$, $\mathrm{O}$ of $B$, $\mathrm{Sp}$ of $\omega$.
- $\mathfrak{so}_4\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$, $\mathrm{SO}(4,\mathbb{C})\cong(\mathrm{SL}_2\times\mathrm{SL}_2)/\{\pm\}$; $\mathfrak{sl}_4\cong\mathfrak{so}_6$, $\mathfrak{sp}_4\cong\mathfrak{so}_5$, hence $\mathrm{SU}(4)\cong\mathrm{Spin}(6)$ and $\mathrm{Sp}(2)\cong\mathrm{Spin}(5)$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathrm{GL}_4(\mathbb{C})$, $\mathrm{SL}_4(\mathbb{C})$ | the linear groups |
| $\mathrm{U}(4)$, $\mathrm{SU}(4)$ | the unitary groups |
| $\mathrm{O}(4,\mathbb{C})$, $\mathrm{SO}(4,\mathbb{C})$ | the complex orthogonal groups |
| $\mathrm{Sp}_4(\mathbb{C})$, $\mathrm{Sp}(2)$ | the symplectic groups, complex and compact |
| $\mathrm{Spin}(4,\mathbb{C})\cong\mathrm{SL}_2\times\mathrm{SL}_2$ | the spin group of $B$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the forms.
- [The Sesquilinear Forms on $\mathbb{C}^4$](the-sesquilinear-forms-on-c4.html), for the Hermitian and general sesquilinear forms.
- [The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$](the-exterior-square-the-splitting-and-the-klein-quadric-of-c4.html), for the splitting of $\mathfrak{so}_4$.
- [The Classical Groups](matrix-groups-and-classical-groups.html), for the general theory.
