# __The Affine and Polynomial Automorphisms of $\mathbb{C}^4$__

## Introduction

An **affine automorphism** of $\mathbb{C}^4$ is a biholomorphism of the form
$$
F(Q)=AQ+b,\qquad A\in\mathrm{GL}_4(\mathbb{C}),\quad b\in\mathbb{C}^4.
$$
The affine automorphisms form the holomorphically affine group $\operatorname{Aff}_{\mathbb{C}}(\mathbb{C}^4)=\mathbb{C}^4\rtimes\mathrm{GL}_4(\mathbb{C})$, of real dimension $8+32=40$. A **polynomial automorphism** is a biholomorphism whose coordinate functions are polynomials; every affine automorphism is polynomial, and the polynomial automorphism group is much larger. The **Jacobian conjecture** asserts that a polynomial map of $\mathbb{C}^4$ with constant nonzero Jacobian determinant is a polynomial automorphism; in dimension four it is open.

Several affine subgroups are distinguished by what they preserve: the holomorphic isometries of the flat metric (the affine unitary group $\mathbb{C}^4\rtimes\mathrm{U}(4)$, of real dimension $24$), the real affine isometries ($\mathbb{R}^8\rtimes\mathrm{O}(8)$, of real dimension $36$), the holomorphic affine symplectomorphisms of the flat Kähler form (the same group $\mathbb{C}^4\rtimes\mathrm{U}(4)$), and the holomorphic volume-preserving affine maps ($\mathbb{C}^4\rtimes\mathrm{SL}_4(\mathbb{C})$, of real dimension $8+30=38$).

This article treats the affine group, the matrix part, the translations, the isometry and symplectic subgroups, the holomorphic isometries, the linear parts, the polynomial automorphisms, the tame and wild dichotomy, and the relation with the projective and nonlinear automorphism groups of the other model spaces. The flat Kähler structure is *The Flat Kähler Structure of $\mathbb{C}^4$*; the unitary group is *The Classical Groups of $\mathbb{C}^4$*; the ball and projective space are *The Ball and the Bicylinder in $\mathbb{C}^4$* and *The Complex Projective Space $\mathbb{CP}^3$*; the general theory of complex manifolds is *Complex Structure and Complex Manifolds*. The dimension-two analogue is *The Affine and Polynomial Automorphisms of $\mathbb{C}^2$*.

**The affine automorphisms of $\mathbb{C}^4$ are the maps $Q\mapsto AQ+b$ with $A$ invertible; the holomorphic isometries of the flat metric are exactly those with $A\in\mathrm{U}(4)$. The polynomial automorphisms include nonlinear maps, and the constant-Jacobian question is the Jacobian conjecture in four variables.**

## The Affine Group

**The affine automorphisms form the semidirect product $\mathbb{C}^4\rtimes\mathrm{GL}_4(\mathbb{C})$; the translations are a normal abelian subgroup and the linear parts form the stabiliser of the origin.**

**Definition.** Let $F(Q)=AQ+b$ with $A\in\mathrm{GL}_4(\mathbb{C})$ and $b\in\mathbb{C}^4$. The **affine automorphism group** is
$$
\operatorname{Aff}(\mathbb{C}^4)=\mathbb{C}^4\rtimes\mathrm{GL}_4(\mathbb{C}),
\qquad (b,A)(b',A')=(b+Ab',AA').
$$

**Proposition (the group).** Every map $Q\mapsto AQ+b$ with $A$ invertible is a biholomorphism of $\mathbb{C}^4$; conversely every biholomorphism of $\mathbb{C}^4$ whose derivative is constant is of this form. The group has real dimension $8+2\cdot16=40$.

*Proof.* The inverse of $Q\mapsto AQ+b$ is $R\mapsto A^{-1}(R-b)$, and the composition law is the semidirect product law. The real dimension of $\mathrm{GL}_4(\mathbb{C})$ is $2\cdot16=32$.

**Proposition (the translations).** The translations $T_b(Q)=Q+b$ form a normal abelian subgroup isomorphic to $\mathbb{C}^4$; the quotient of the affine group by the translations is $\mathrm{GL}_4(\mathbb{C})$, represented by the linear maps fixing the origin.

*Proof.* Translations compose by addition and are conjugated by linear maps into translations: $(A,0)(b,I)(A^{-1},0)=(Ab,I)$. The stabiliser of the origin is the group of linear maps.

**Remark (the Klein geometry).** The affine group is the group of automorphisms of the flat affine connection on $\mathbb{C}^4$; the affine geometry of $\mathbb{C}^4$ is the geometry of the flat torsion-free connection, and its automorphisms are exactly the affine maps. **The compact stabiliser $\mathrm{U}(4)$ gives the flat Kähler isometry group, while the full linear stabiliser $\mathrm{GL}_4(\mathbb{C})$ gives all affine holomorphic automorphisms.**

## The Linear Part and Its Subgroups

**The linear part identifies $\mathrm{GL}_4(\mathbb{C})$ with the stabiliser of the origin; its classical subgroups correspond to the structures preserved by the affine map.**

**Proposition (the matrix part).** The stabiliser of the origin in the affine group is $\mathrm{GL}_4(\mathbb{C})$, of real dimension $32$. The following subgroups preserve the indicated structures:
1. $\mathrm{SL}_4(\mathbb{C})$ (real dimension $30$) preserves the holomorphic volume form $\Omega=dQ_t\wedge dQ_x\wedge dQ_y\wedge dQ_z$;
2. $\mathrm{U}(4)$ (real dimension $16$) preserves the Hermitian form, the Euclidean metric and the complex structure;
3. $\mathrm{SU}(4)$ (real dimension $15$) preserves the Hermitian form and the holomorphic volume form;
4. $\mathrm{Sp}_4(\mathbb{C})$ (complex dimension $10$, real dimension $20$) preserves a nondegenerate holomorphic $2$-form $\sigma$, for example $\sigma=dQ_t\wedge dQ_x+dQ_y\wedge dQ_z$.

*Proof.* The determinant condition is preservation of $\Omega$; the unitary condition is preservation of the Hermitian form; the special unitary condition is both. The symplectic group preserves a nondegenerate alternating form on $\mathbb{C}^4$; its complex dimension is $n(2n+1)$ with $2n=4$, namely $10$.

**Remark (the complex symplectic group).** The standard symplectic form on $\mathbb{C}^4$ is $\sigma=dQ_t\wedge dQ_x+dQ_y\wedge dQ_z$ (or any nondegenerate alternating form), not the holomorphic volume form $\Omega$ (which is a $4$-form). **The holomorphic volume form is preserved by $\mathrm{SL}_4(\mathbb{C})$; the holomorphic symplectic form is preserved by $\mathrm{Sp}_4(\mathbb{C})$; the two conditions are different in complex dimension four.**

## The Isometry and Symplectic Subgroups

**The holomorphic isometries of the flat metric are the affine unitary maps; the real isometries are larger; the holomorphic symplectomorphisms of the flat Kähler form coincide with the holomorphic isometries.**

**Theorem (the holomorphic isometries).** A biholomorphism $F(Q)=AQ+b$ preserves the flat Euclidean metric $g$ exactly when $A\in\mathrm{U}(4)$. The group of holomorphic isometries is
$$
\mathbb{C}^4\rtimes\mathrm{U}(4),
\qquad \dim_{\mathbb{R}}=8+16=24.
$$

*Proof.* The translation is an isometry; the linear part preserves $g$ exactly when $A^TA=I$ (real orthogonal) and commutes with $J$ (complex linear), which is $A\in\mathrm{U}(4)$.

**Theorem (the real isometries).** The group of all Euclidean isometries of $\mathbb{C}^4\cong\mathbb{R}^8$ is
$$
\mathbb{R}^8\rtimes\mathrm{O}(8),
\qquad \dim_{\mathbb{R}}=8+28=36.
$$
The holomorphic isometries form the subgroup $\mathbb{C}^4\rtimes\mathrm{U}(4)$ of real isometries that commute with $J$.

*Proof.* The Euclidean isometry group of $\mathbb{R}^8$ is the semidirect product of translations and $\mathrm{O}(8)$; the complex-linear orthogonal maps are the unitary group.

**Proposition (the holomorphic symplectomorphisms).** A complex-affine map $Q\mapsto AQ+b$ preserves the flat Kähler form $\omega=\sum_\mu dq_\mu\wedge dq'_\mu$ exactly when $A\in\mathrm{U}(4)$; hence the holomorphic affine symplectomorphisms are again $\mathbb{C}^4\rtimes\mathrm{U}(4)$.

*Proof.* The form $\omega$ is the real and imaginary part of the Hermitian form; a complex-linear $A$ preserves $\omega$ iff it preserves the Hermitian form and the complex structure, i.e. iff $A\in\mathrm{U}(4)$. The translation preserves $\omega$ because $\omega$ has constant coefficients.

**Remark (holomorphic versus complex symplectic).** The holomorphic symplectic form of the flat structure is the complex bilinear form $\sigma=dQ_t\wedge dQ_x+dQ_y\wedge dQ_z$ (or the volume form), and its affine symplectomorphisms are $\mathbb{C}^4\rtimes\mathrm{Sp}_4(\mathbb{C})$; the **Kähler form** $\omega$ is a real $(1,1)$-form, and its affine symplectomorphisms are the smaller group $\mathbb{C}^4\rtimes\mathrm{U}(4)$. **The two symplectic structures are different: one is complex and holomorphic, the other real and Kähler.**

## Polynomial Automorphisms and the Jacobian Conjecture

**A polynomial automorphism of $\mathbb{C}^4$ is a biholomorphism with polynomial coordinates; the affine maps are the degree-one case, the triangular maps give nonlinear examples, and the tame/wild distinction concerns the generated group.**

**Definition.** A **polynomial map** $F:\mathbb{C}^4\to\mathbb{C}^4$ is a map whose four coordinate functions lie in $\mathbb{C}[Q_t,Q_x,Q_y,Q_z]$. A **polynomial automorphism** is a polynomial map with a polynomial inverse. The group of polynomial automorphisms is denoted $\operatorname{Aut}_{\mathrm{poly}}(\mathbb{C}^4)$.

**Proposition (the Jacobian condition).** If $F$ is a polynomial automorphism, its Jacobian determinant $J_F(Q)=\det(\partial F_i/\partial Q_j)$ is a nonzero constant. The **Jacobian conjecture** states the converse: a polynomial map $F:\mathbb{C}^4\to\mathbb{C}^4$ with $J_F\in\mathbb{C}^\times$ is a polynomial automorphism. The conjecture is open in dimension $4$.

*Proof.* The chain rule applied to $F$ and $F^{-1}$ gives $J_F\cdot J_{F^{-1}}\circ F=1$; in the polynomial ring the only units are nonzero constants, so $J_F$ is constant. The converse is the conjecture; it is open for $n\ge2$, including $n=4$.

**Example (triangular automorphisms).** The maps
$$
(Q_t,Q_x,Q_y,Q_z)\longmapsto(Q_t, Q_x+f_1(Q_t), Q_y+f_2(Q_t,Q_x), Q_z+f_3(Q_t,Q_x,Q_y))
$$
with polynomials $f_1,f_2,f_3$ are polynomial automorphisms with Jacobian determinant $1$ and inverse obtained by successive substitution. They are nonlinear unless the $f_i$ are linear, and they generate the subgroup of **tame** polynomial automorphisms together with the affine group.

**Definition (tame and wild).** The **tame** subgroup of $\operatorname{Aut}_{\mathrm{poly}}(\mathbb{C}^4)$ is generated by the affine automorphisms and the elementary triangular automorphisms. A polynomial automorphism is **wild** if it is not tame. The **Nagata automorphism** of $\mathbb{C}^3$,
$$
(x,y,z)\longmapsto(x-2y(y^2+xz)-z(y^2+xz)^2,\ y+z(y^2+xz),\ z),
$$
is a wild automorphism of $\mathbb{C}^3$ with Jacobian $1$; it extends trivially to $\mathbb{C}^4$ and is wild there as well. Whether all polynomial automorphisms of $\mathbb{C}^4$ are tame is false in dimension at least three (the Nagata example and its extensions); the structure of the tame/wild decomposition is part of the theory of polynomial automorphisms.

**Remark (the degree and dynamical degree).** A polynomial automorphism has a degree and a dynamical degree measuring the growth of the degrees of its iterates; the Hénon maps of $\mathbb{C}^2$ have positive dynamical degree and are the basic nonlinear examples. **The polynomial automorphisms of $\mathbb{C}^4$ form an infinite-dimensional group; the affine group is the subgroup of degree one, the triangular group is a large solvable subgroup, and the wild automorphisms sit outside the tame subgroup.**

## Nonlinear Automorphisms of the Other Models

**The affine group is much smaller than the automorphism group of the ball or the projective space; the nonlinearity is what allows the larger groups.**

**Remark (comparison).** The holomorphic automorphism group of $\mathbb{C}^4$ is much larger than the affine group: it contains the triangular maps
$$
(Q_t,Q_x,Q_y,Q_z)\longmapsto(Q_t, Q_x+f_t(Q_t), Q_y+f_x(Q_t,Q_x), Q_z+f_y(Q_t,Q_x,Q_y))
$$
with entire functions $f_t,f_x,f_y$, which are biholomorphisms with Jacobian $1$ and are not affine unless the functions are linear; it also contains more general nonlinear automorphisms. The **affine group is the subgroup of automorphisms with constant derivative**, and the full automorphism group of $\mathbb{C}^4$ is infinite-dimensional.

**Remark (the ball and the projective space).** The automorphism group of the ball is $\mathrm{PU}(4,1)$ (real dimension $24$), and that of $\mathbb{CP}^3$ is $\mathrm{PU}(4)$ (real dimension $15$); both contain no translations because the domains are not translation-invariant in the ball case and the projective space is compact. **The affine group is the symmetry group of the flat affine geometry, not of the bounded or projective models.**

**Remark (the flat Kähler isometry group as a Klein geometry).** The flat Kähler manifold $(\mathbb{C}^4,g,J)$ is a homogeneous space for $G=\mathbb{C}^4\rtimes\mathrm{U}(4)$ with stabiliser $H=\mathrm{U}(4)$; it is the symmetric space $G/H$ of a semidirect product, not a semisimple symmetric space. **The ball $B^4=\mathrm{PU}(4,1)/\mathrm{U}(4)$ has the same stabiliser $\mathrm{U}(4)$ but a different transitive group, of the same real dimension $24$; the two spaces are not isometric, as the curvature distinguishes them.**

## Summary

- The affine automorphism group is $\operatorname{Aff}(\mathbb{C}^4)=\mathbb{C}^4\rtimes\mathrm{GL}_4(\mathbb{C})$, of real dimension $40$; translations are normal and the linear stabiliser is $\mathrm{GL}_4(\mathbb{C})$.
- The linear subgroups preserve the structures: $\mathrm{SL}_4(\mathbb{C})$ the holomorphic volume form, $\mathrm{U}(4)$ the Hermitian form and flat metric, $\mathrm{SU}(4)$ both, $\mathrm{Sp}_4(\mathbb{C})$ a holomorphic symplectic form.
- The holomorphic isometries of the flat metric are $\mathbb{C}^4\rtimes\mathrm{U}(4)$ of real dimension $24$; the real isometries are $\mathbb{R}^8\rtimes\mathrm{O}(8)$ of real dimension $36$.
- The holomorphic affine symplectomorphisms of the flat Kähler form coincide with the holomorphic isometries, $\mathbb{C}^4\rtimes\mathrm{U}(4)$; the complex symplectic group is larger, $\mathbb{C}^4\rtimes\mathrm{Sp}_4(\mathbb{C})$.
- The full automorphism group of $\mathbb{C}^4$ is infinite-dimensional and contains nonlinear maps; the affine group is the constant-derivative subgroup.
- Polynomial automorphisms have polynomial inverse and constant nonzero Jacobian determinant; the converse is the Jacobian conjecture, open in dimension $4$. The triangular automorphisms are tame; the Nagata automorphism of $\mathbb{C}^3$ extends to a wild automorphism of $\mathbb{C}^4$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\operatorname{Aff}(\mathbb{C}^4)=\mathbb{C}^4\rtimes\mathrm{GL}_4(\mathbb{C})$ | the affine automorphism group |
| $\mathbb{C}^4\rtimes\mathrm{U}(4)$ | the holomorphic isometries of the flat metric |
| $\mathbb{R}^8\rtimes\mathrm{O}(8)$ | the real isometries of $\mathbb{C}^4\cong\mathbb{R}^8$ |
| $\mathrm{Sp}_4(\mathbb{C})$ | the complex symplectic group of a holomorphic $2$-form |
| $\Omega=dQ_t\wedge dQ_x\wedge dQ_y\wedge dQ_z$ | the holomorphic volume form |

Conventions follow *Algebra and Element Conventions*.

## Further Reading

- [The Flat Kähler Structure of $\mathbb{C}^4$](the-flat-kahler-structure-of-c4.html), for the metric and Kähler form.
- [The Classical Groups of $\mathbb{C}^4$](the-classical-groups-of-c4.html), for $\mathrm{U}(4)$, $\mathrm{SU}(4)$ and the other classical groups.
- [The Ball and the Bicylinder in $\mathbb{C}^4$](the-ball-and-the-bicylinder-in-c4.html), for the nonlinear automorphism groups.
- [The Complex Projective Space $\mathbb{CP}^3$](the-complex-projective-space-cp3.html), for the projective automorphism group.
- [The Affine and Polynomial Automorphisms of $\mathbb{C}^2$](the-affine-and-polynomial-automorphisms-of-c2.html), for the dimension-two analogue.
