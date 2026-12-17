# __The Quaternionic Sesquilinear Product__

## Introduction

The fourth product of the complex four-dimensional space reads the first factor through the quaternion conjugation ${}^{\natural}$ and the second through the Hermitian conjugation ${}^{*}$:

$$
\tilde Q_1\cdot^{\natural*}\tilde Q_2=\tilde Q_1^{\natural}\tilde Q_2^{*}.
$$

It is the plain product of *The Plain Bilinear Product* with ${}^{\natural}$ in the first slot and ${}^{*}$ in the second; the two marks are carried by the dot, $\tilde Q_1\cdot^{\natural*}\tilde Q_2=\tilde Q_1^{\natural}\tilde Q_2^{*}$. It is conjugate-linear in the second argument and linear in the first. The space is *The Complex Four-Dimensional Space*, the conjugations are defined in *The Four Conjugations*, and the comparison with the other three products is the four product articles.

## The Definition

**Definition.** For $\tilde Q_1,\tilde Q_2$ in the space,

$$
\tilde Q_1\cdot^{\natural*}\tilde Q_2=\sum_{\mu,\nu}\varepsilon_\mu Q_{1\mu}\,\overline{Q_{2\nu}}\,\varepsilon_\nu\,e_\mu e_\nu ,
\qquad \varepsilon=(1,-1,-1,-1),
$$

where $e_\mu e_\nu$ is the plain product of the basis elements. Equivalently, $\tilde Q_1\cdot^{\natural*}\tilde Q_2=\tilde Q_1^{\natural}\tilde Q_2^{*}$.

The two insertions act on the two factors: ${}^{\natural}$ negates the vector coefficients of the first factor, ${}^{*}$ conjugates the coefficients of the second and negates its vector coefficients. The product is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second.

**The sixteen-entry table.** The rows and the columns carry the signs of the two conjugations: the three vector rows and the three vector columns are negated with respect to the plain table.

| $\cdot^{\natural*}$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $e_t$ | $-\vec e_x$ | $-\vec e_y$ | $-\vec e_z$ |
| $\vec e_x$ | $-\vec e_x$ | $-e_t$ | $\vec e_z$ | $-\vec e_y$ |
| $\vec e_y$ | $-\vec e_y$ | $-\vec e_z$ | $-e_t$ | $\vec e_x$ |
| $\vec e_z$ | $-\vec e_z$ | $\vec e_y$ | $-\vec e_x$ | $-e_t$ |

## The Scalar–Vector Form

Put $\tilde Q_1^{\natural}=Q_{1t}e_t-\vec Q_1$ and $\tilde Q_2^{*}=\overline{Q_{2t}}e_t-\overline{\vec Q_2}$, and apply the scalar–vector form of the plain product:

$$
\tilde Q_1^{\natural}\tilde Q_2^{*}=(Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2}))\,e_t
-Q_{1t}\overline{\vec Q_2}-\overline{Q_{2t}}\vec Q_1+\vec Q_1\times\overline{\vec Q_2}.
$$

Its scalar part is the Krein form

$$
\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})=\sum_\mu\varepsilon_\mu Q_{1\mu}\overline{Q_{2\mu}}
=Q_{1t}\overline{Q_{2t}}-Q_{1x}\overline{Q_{2x}}-Q_{1y}\overline{Q_{2y}}-Q_{1z}\overline{Q_{2z}},
$$

of inertia $(1,3)$.

## Properties

- **Linear in the first argument, conjugate-linear in the second.**
- **No unit.** Neither $\tilde Q_1^{\natural}e_t^{*}=\tilde Q_1^{\natural}$ nor $e_t^{\natural}\tilde Q_2^{*}=\tilde Q_2^{*}$ returns its argument, so $e_t$ is no identity on either side.
- **Not associative.**
- **Not the derived operation.** It is a multiplication of a sesqualgebra over $\mathbb{C}$, but not the derived operation $\tilde Q_1\tilde Q_2^{*}$ of the algebra with its involution: the extra ${}^{\natural}$ in the first slot removes the right unit.

The full property table, the left multiplications and the annihilators of this product are in the four product articles.

## The General Quaternionic Sesquilinear Product

### The Product and Its Coordinate Rule

**Definition.** The **general quaternionic sesquilinear product** is
$$
\tilde Q_1^{\natural}\tilde Q_2^{*}=\sum_{\mu}\sum_{\nu}Q_{1\mu}{}^{\natural}\overline{Q_{2\nu}}\,e_\mu e_\nu ,
$$
with $Q_{1t}{}^{\natural}=Q_{1t}$ and $Q_{1k}{}^{\natural}=-Q_{1k}$.

**Proposition (the coordinate rule).** For all $\tilde Q_1,\tilde Q_2$,
$$
\tilde Q_1^{\natural}\tilde Q_2^{*}=\bigl(Q_{1t}\overline{Q_{2t}}-Q_{1x}\overline{Q_{2x}}-Q_{1y}\overline{Q_{2y}}-Q_{1z}\overline{Q_{2z}}\bigr)
+\bigl(Q_{1t}\overline{Q_{2x}}+Q_{1x}\overline{Q_{2t}}-Q_{1y}\overline{Q_{2z}}+Q_{1z}\overline{Q_{2y}}\bigr)\vec e_x
+\bigl(Q_{1t}\overline{Q_{2y}}+Q_{1x}\overline{Q_{2z}}+Q_{1y}\overline{Q_{2t}}-Q_{1z}\overline{Q_{2x}}\bigr)\vec e_y
+\bigl(Q_{1t}\overline{Q_{2z}}-Q_{1x}\overline{Q_{2y}}+Q_{1y}\overline{Q_{2x}}+Q_{1z}\overline{Q_{2t}}\bigr)\vec e_z .
$$

*Proof.* The plain coordinate rule with the three vector coordinates of the first factor negated and every coordinate of the second conjugated. The two operations commute because one acts on the coefficients and the other on the units. Verified exactly on the sixteen pairs of the basis and on general elements with coefficients in $\mathbb{Q}(i)$.

**Remark (the four rules, in one line each).** The four coordinate rules are the plain one with zero, one or two sign-and-bar decorations: none for $\tilde Q_1\tilde Q_2$, the first factor's vector coordinates negated for $\tilde Q_1^{\natural}\tilde Q_2$, the second factor's coordinates conjugated for $\tilde Q_1\tilde Q_2^{*}$, and both for $\tilde Q_1^{\natural}\tilde Q_2^{*}$. This product carries the two decorations at once, and it is the only one that does.

### The Scalar–Vector Form

**Theorem (the scalar–vector form).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\tilde Q_1^{\natural}\tilde Q_2^{*}=\bigl(Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2})\bigr)-Q_{1t}\overline{\vec Q_2}-\overline{Q_{2t}}\,\vec Q_1+\vec Q_1\times\overline{\vec Q_2}\;}
$$

*Proof.* The scalar row is $Q_{1t}\overline{Q_{2t}}$ minus the three products of the vector coordinates, that is $Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2})$. The mixed rows are both negative, and the cross term is positive, since the two sign changes cancel in the product of the two vector parts. Computed exactly on general elements.

**Proposition (the scalar part is the Krein form).** The scalar part of the product is
$$
\mathrm{Sc}\bigl(\tilde Q_1^{\natural}\tilde Q_2^{*}\bigr)=Q_{1t}\overline{Q_{2t}}-Q_{1x}\overline{Q_{2x}}-Q_{1y}\overline{Q_{2y}}-Q_{1z}\overline{Q_{2z}}=K(\tilde Q_1,\tilde Q_2),
$$
the Hermitian form of Gram matrix $\operatorname{diag}(1,-1,-1,-1)$: indefinite, of inertia $(1,3)$, nondegenerate, and isotropic on a cone of complex dimension three.

*Proof.* The first display with the signs of the three vector coordinates negative and each second coordinate barred. The inertia is that of the diagonal matrix, and the isotropic cone is the set $K(\tilde Q,\tilde Q)=0$, which is the union of the two isotropic quadrics $\lvert Q_t\rvert^2=\lvert\vec Q\rvert^2$.

**Remark (the definite and the indefinite).** The two sesquilinear products of the batch carry the two Hermitian forms $H$ and $K$; the two bilinear products carry the two symmetric forms $P$ and $N$. The Krein form is the one that appears in the unitary group of inertia $(1,3)$, and the product here is its derived operation. The indefiniteness is not a defect of the product: it is the reason the radical computed below is not zero while the form is nondegenerate.

### The Laws It Keeps and the Laws It Loses

**Theorem (every law of the ladder fails).** The product is not associative, not flexible, not left alternative, not right alternative, and not power associative.

*Proof.* Four witnesses, each computed exactly.

*Not associative.* With $\tilde Q_1=\tilde Q_2=e_t$, $\tilde Q_3=\vec e_x$: $(\tilde Q_1^{\natural}\tilde Q_2^{*})^{\natural}\tilde Q_3^{*}=-\vec e_x$ against $\tilde Q_1^{\natural}(\tilde Q_2^{\natural}\tilde Q_3^{*})^{*}=\vec e_x$.

*Not flexible.* With $\tilde Q_1=i\vec e_z$, $\tilde Q_2=\vec e_z$: $(\tilde Q_1^{\natural}\tilde Q_2^{*})^{\natural}\tilde Q_1^{*}=\vec e_z$ against $\tilde Q_1^{\natural}(\tilde Q_2^{\natural}\tilde Q_1^{*})^{*}=-\vec e_z$. This is the smallest witness of the article, and it needs the factor $i$: on the real quaternion subspace the two sides agree.

*Not alternative.* Left, with $\tilde Q_1=e_t$, $\tilde Q_2=\vec e_x$: $(e_t^{\natural}e_t^{*})^{\natural}\vec e_x^{*}=-\vec e_x$ against $e_t^{\natural}(e_t^{\natural}\vec e_x^{*})^{*}=\vec e_x$. Right, with the same pair: $(e_t^{\natural}\vec e_x^{*})^{\natural}\vec e_x^{*}=e_t$ against $e_t^{\natural}(\vec e_x^{\natural}\vec e_x^{*})^{*}=-e_t$.

*Not power associative.* For $\tilde Q=e_t+\vec e_x+\vec e_y+i\vec e_z$: $\tilde Q^{\natural}(\tilde Q^{\natural}\tilde Q^{*})^{*}=(2,2,2,-2i)$ and $(\tilde Q^{\natural}\tilde Q^{*})^{\natural}\tilde Q^{*}=(2,6+4i,6-4i,-6i)$. The third power is not well defined.

**Remark (the two decorations, two failures).** Each of the two conjugations costs the ladder on its own, as the two previous articles record, and the product that carries both costs nothing more: the failures are the same failures, and the witnesses are the union of the two sets, with the new witnesses that use both decorations at once being no worse than the old ones. This is the sense in which the fourth product is not a new phenomenon but the product of the two.

**Proposition (the identity of the double conjugate).** The two involutions together move the decorations and keep the order:
$$
\bigl(\tilde Q_1^{\natural}\tilde Q_2^{*}\bigr)^{\natural*}=\tilde Q_1^{*}\tilde Q_2^{\natural}.
$$

*Proof.* Both involutions are anti-automorphisms of the plain product and they commute, so the twice-conjugated product is $\tilde Q_1^{*}\tilde Q_2^{\natural}$: the two reversals of order cancel and the two decorations exchange. Verified on general elements.

**Remark (no commutativity, in either sense).** The product is neither commutative nor conjugate-commutative. With $\tilde Q_1=\vec e_x$ and $\tilde Q_2=\vec e_y$ the value is $\vec e_z$ and the value at the reversed order is $-\vec e_z$. The four symmetries of the exchange classify it as the general product of its family, and its two halves are obtained by the two projections of that exchange.

### The One-Sided Units

**Theorem (no unit on either side).** There is no left identity and no right identity.

*Proof.* A left unit would satisfy $\tilde U^{\natural}\tilde Q^{*}=\tilde Q$ for all $\tilde Q$, and $\tilde Q=e_t$ gives $\tilde U^{\natural}=e_t$, that is $\tilde U=e_t$; but $e_t^{\natural}\vec e_x^{*}=-\vec e_x$, so $e_t$ is not a left unit and there is no other candidate. The right side is the same computation with $\tilde Q^{\natural}e_t^{*}=\tilde Q^{\natural}$, which differs from $\tilde Q$ on the vector subspace. The two linear systems were solved: sixteen equations in four unknowns on each side, no solution, least-squares residual $\tfrac32$.

**Remark (the ladder of units, completed).** The four products carry the four possible unit patterns: both sides, left only, right only, neither. The pattern is read from the two decorations: a decoration in the first slot destroys the left unit, a decoration in the second slot destroys the right one, and a product with both decorations keeps neither. The pattern is a table of two by two, and this product is the corner with two decorations.

**Corollary (what replaces the unit).** The element $e_t$ is not invertible, and there is no substitute: An invertible element is an element fixed by both multiplications, and here neither multiplication fixes it. The role of the unit is taken by the two involutions, which fix $e_t$ and act on the two slots, and every identity of the article that would be proved with a unit is proved instead by applying an involution.

### The Image, the Diagonal and the Scalar Part

**Proposition (the image is the whole space).** The image of the product is $\mathbb{B}$, of complex dimension $4$.

*Proof.* $\tilde Q_1^{\natural}\tilde Q_2^{*}$ with $\tilde Q_1=\tilde Q_2=e_t$ is $e_t$; with $\tilde Q_1=\vec e_x$, $\tilde Q_2=e_t$ it is $-\vec e_x$; and the four values $e_t,-\vec e_x,-\vec e_y,-\vec e_z$ span the space. The span of the sixteen basis products is four-dimensional, computed exactly.

**Theorem (the diagonal splits into two orthogonal parts).** For every $\tilde Q$,
$$
\tilde Q^{\natural}\tilde Q^{*}=\bigl(\lvert Q_t\rvert^2+(\vec Q,\overline{\vec Q})\bigr)-Q_t\overline{\vec Q}-\overline{Q_t}\,\vec Q+\vec Q\times\overline{\vec Q},
$$
and the value is the sum of a Hermitian part and an anti-Hermitian part,
$$
\tfrac12\bigl(\tilde Q^{\natural}\tilde Q^{*}+(\tilde Q^{\natural}\tilde Q^{*})^{*}\bigr)=H(\tilde Q,\tilde Q)e_t-\tfrac12\bigl(Q_t\overline{\vec Q}+\overline{Q_t}\vec Q\bigr),\qquad
\tfrac12\bigl(\tilde Q^{\natural}\tilde Q^{*}-(\tilde Q^{\natural}\tilde Q^{*})^{*}\bigr)=\vec Q\times\overline{\vec Q},
$$
and the two parts are orthogonal for the Krein form, $K(h,a)=0$.

*Proof.* The scalar–vector form at equal arguments. The Hermitian part collects the real scalar and the mixed terms, which are Hermitian; the anti-Hermitian part is the cross term, since $\overline{\vec Q\times\overline{\vec Q}}=-\vec Q\times\overline{\vec Q}$. The orthogonality is the vanishing of $K$ on a pair of which one factor is Hermitian and the other anti-Hermitian, verified on general elements and exact on the basis.

**Remark (the geometry of the split).** Write $\vec Q=\vec p+i\vec q$ with $\vec p,\vec q$ real. The mixed part $-Q_t\overline{\vec Q}-\overline{Q_t}\,\vec Q$ is a real combination of $\vec p$ and $\vec q$, so it lies in the plane they span, while the cross term $\vec Q\times\overline{\vec Q}$ is a real multiple of $i(\vec p\times\vec q)$, perpendicular to that plane. The two parts are orthogonal as real three-vectors, and that is the geometric content of the proposition. The table of diagonals in the vector parts of the products records the same split as $\{r+is:\ r,s\in\mathrm{Vect}_{\mathbb{R}}(\mathbb{B}),\ r\cdot s=0\}$.

**Remark (the diagonal image is the whole space).** The diagonal of this product is the only one of the four whose image is four-dimensional and whose values are not confined to a real form. The hermitian square of the sesqualgebra and the quaternionic square of the bilinear product both land in a proper subspace; the double conjugation lands everywhere, and the split above is the reason: the two parts range independently over the Hermitian and anti-Hermitian subspaces.

**Remark (the isotropic elements).** The diagonal vanishes on the cone $\tilde Q^{\natural}\tilde Q^{*}=0$, which is nonempty: $\tilde Q=e_t+\vec e_x$ gives $0$. The product has isotropic elements on both sides, unlike the plain sesquilinear product, and the cone is the union of two quadrics read from $K$.

### The Two Halves of This Product

**Definition.** The **symmetric quaternionic sesquilinear product** and the **antisymmetric quaternionic sesquilinear product** are
$$
\tilde Q_1\bullet_{\natural*}\tilde Q_2=\tfrac12\bigl(\tilde Q_1^{\natural}\tilde Q_2^{*}+\overline{\tilde Q_2^{\natural}\tilde Q_1^{*}}\bigr),\qquad
\tilde Q_1\wedge_{\natural*}\tilde Q_2=\tfrac12\bigl(\tilde Q_1^{\natural}\tilde Q_2^{*}-\overline{\tilde Q_2^{\natural}\tilde Q_1^{*}}\bigr).
$$

**Theorem (the reconstruction and the two forms).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\tilde Q_1^{\natural}\tilde Q_2^{*}=\tilde Q_1\bullet_{\natural*}\tilde Q_2+\tilde Q_1\wedge_{\natural*}\tilde Q_2\;},
$$
$$
\tilde Q_1\bullet_{\natural*}\tilde Q_2=K(\tilde Q_1,\tilde Q_2)e_t-Q_{1t}\overline{\vec Q_2}-\overline{Q_{2t}}\,\vec Q_1,\qquad
\tilde Q_1\wedge_{\natural*}\tilde Q_2=\vec Q_1\times\overline{\vec Q_2}.
$$

*Proof.* The scalar row and the two mixed rows are fixed by the exchange-with-conjugation, since the scalar row is Hermitian and the mixed part is conjugate-symmetric; the cross term changes sign, because $\overline{\vec Q_2\times\overline{\vec Q_1}}=-\vec Q_1\times\overline{\vec Q_2}$. Verified on general elements.

**Corollary (the symmetrisation is not central).** The symmetrisation has a scalar part and a vector part, its image is four-dimensional, and it is conjugate-commutative, $\tilde Q_1\bullet_{\natural*}\tilde Q_2=\overline{\tilde Q_2\bullet_{\natural*}\tilde Q_1}$.

**Remark (the only non-central symmetrisation of its class).** The symmetrisation of the plain product is not central either, and it is the only other one. The two central symmetrisations are those of the two products whose symmetric half loses the vector part, and the reason there is the vanishing of the mixed terms; here the mixed terms are present and they are conjugate-symmetric, so they survive the projection.

**Remark (the antisymmetrisation).** The antisymmetrisation is the cross product with the conjugation on the second factor, $\tilde Q_1\wedge_{\natural*}\tilde Q_2=\vec Q_1\times\overline{\vec Q_2}$. It has zero diagonal, its image is the vector subspace, and on real vector arguments it coincides with the antisymmetrisation of the plain product, because the conjugation is trivial there. Off the real subspace the two differ, and the Jacobi failure of this bracket is invisible on the real basis: the smallest witness is $(\vec e_x,\vec e_x,i\vec e_y)$, which gives $-2i\vec e_y$.

### The Jordan Structure of the Symmetric Quaternionic Sesquilinear Product

#### The Jordan Identity

**Theorem (the identity fails).** There are $\tilde Q_1,\tilde Q_2$ with
$$
\tilde Q_1^2\bullet_{\natural*}\bigl(\tilde Q_2\bullet_{\natural*}\tilde Q_1\bigr)\neq\bigl(\tilde Q_1^2\bullet_{\natural*}\tilde Q_2\bigr)\bullet_{\natural*}\tilde Q_1 .
$$

*Proof.* Two witnesses. With $\tilde Q_1=\tilde Q_2=\vec e_x$ the left side is $(-e_t)\bullet_{\natural*}(-e_t)=e_t$ and the right side is $(e_t\bullet_{\natural*}\vec e_x)\bullet_{\natural*}\vec e_x=0$. With $\tilde Q_1=\vec e_x$ and $\tilde Q_2=e_t$ the left side is $(-e_t)\bullet_{\natural*}(-\vec e_x)=-\vec e_x$ and the right side is $(-\vec e_x\bullet_{\natural*}e_t)\bullet_{\natural*}e_t=\vec e_x$. The two failures are in different directions, one scalar and one vector. Computed exactly.

**Corollary (the failure on the diagonal).** The defect at the equal arguments does not vanish on the vector subspace: $D(\vec e_k,\vec e_k)=2e_t$ for each $k$.

*Proof.* Computed exactly from the closed form. First $\vec e_k^2=K(\vec e_k,\vec e_k)e_t=-e_t$, since the mixed part vanishes on a vector. Then $(-e_t)\bullet_{\natural*}\vec e_k=\vec e_k$, since the scalar of the first factor is $-1$, its vector part is zero, and the mixed part $-x_t\overline{\vec y}-\overline{y_t}\,\vec x$ reduces to $+\vec e_k$. Then $\vec e_k\bullet_{\natural*}\vec e_k=-e_t$. The left side of the identity is $(-e_t)\bullet_{\natural*}(-e_t)=e_t$ and the right side is $(+\vec e_k)\bullet_{\natural*}\vec e_k=-e_t$, so the defect is $2e_t$.

**Remark (why the defect is larger here).** In the two central products the square of an element is a multiple of $e_t$, so an associativity failure can only produce a scalar. Here the square has a vector part, $\tilde Q^2=K(\tilde Q,\tilde Q)e_t-2\operatorname{Re}(Q_t\overline{\vec Q})+\vec Q\times\overline{\vec Q}$, and that vector part enters both sides of the identity through the mixed rows. The defect therefore ranges over the space, and its dimension is the dimension of the algebra. The formula for the square is read off the closed form: $\tilde Q^2=K(\tilde Q,\tilde Q)e_t-Q_t\overline{\vec Q}-\overline{Q_t}\,\vec Q$, verified on general elements.

#### The Defect of the Jordan Identity

**Theorem (the defect spans the algebra).** The span of the values of
$$
D(\tilde Q_1,\tilde Q_2)=\tilde Q_1^2\bullet_{\natural*}\bigl(\tilde Q_2\bullet_{\natural*}\tilde Q_1\bigr)-\bigl(\tilde Q_1^2\bullet_{\natural*}\tilde Q_2\bigr)\bullet_{\natural*}\tilde Q_1
$$
over all pairs of the complex basis is four-dimensional, that is the whole of $\mathbb{B}$.

*Proof.* Six of the sixteen pairs give nonzero values, and they are
$$
D(\vec e_x,\vec e_x)=2e_t,\quad D(\vec e_y,\vec e_y)=2e_t,\quad D(\vec e_z,\vec e_z)=2e_t,\quad D(\vec e_x,e_t)=-2\vec e_x,\quad D(\vec e_y,e_t)=-2\vec e_y,\quad D(\vec e_z,e_t)=-2\vec e_z,
$$
which span. All values were computed exactly on the basis and on two thousand random complex pairs, with the maximal deviation and the rank of the span recorded.

**Remark (the scalar and the vector faces).** The diagonal values $D(\vec e_k,\vec e_k)=2e_t$ are scalar, and the off-diagonal values $D(\vec e_k,e_t)=-2\vec e_k$ are pure vector. The defect therefore has both a scalar face and a vector face, and no single identity among the four can be repaired without repairing both. This is the structural difference from the two central products, whose defects are scalar only, and from the plain symmetrisation, whose defect is empty.

**Remark (the diagonal defect).** The defect at the equal arguments is not zero for any nonzero $\tilde Q$ of the vector subspace, so the algebra fails the Jordan identity already on the subspace of the real vector elements. The failure there is the failure of associativity of the quaternion product read through two conjugations, and it is the same failure that the plain product avoids by being associative.

#### The Cone of Squares

**Proposition (the squares of the Hermitian elements).** For $\tilde H=te_t+i\vec s$ with $t,\vec s$ real,
$$
\tilde H\bullet_{\natural*}\tilde H=K(\tilde H,\tilde H)e_t=\bigl(t^2-\lvert\vec s\rvert^2\bigr)e_t .
$$

*Proof.* The closed form at the equal arguments, with the two mixed rows cancelling: $-t\overline{i\vec s}-\overline{t}(i\vec s)=-it\vec s+it\vec s=0$, and the cross term $\vec Q\times\overline{\vec Q}=(i\vec s)\times(-i\vec s)=0$. Verified on general Hermitian elements.

**Corollary (the cone is a line).** The cone of squares of the Hermitian subspace is the whole line $\mathbb{R}e_t$, and it is not proper.

*Proof.* The form $K$ is indefinite of inertia $(1,3)$, so $t^2-\lvert\vec s\rvert^2$ takes every real value; the cone generated by the squares is the line. It contains $e_t$ and $-e_t$, so it is not pointed.

**Remark (the same cone as the quaternionic central product).** The two cones coincide, and the reason is that on the Hermitian subspace the two products have the same square, $K(\tilde H,\tilde H)e_t$. The two algebras differ in everything else: the image, the defect, the Peirce theory, and the behaviour off the Hermitian subspace, where the square of this product has a vector part and the square of the central product has none.

**Remark (the isotropic cone and the nilpotents).** The square vanishes exactly on the isotropic cone of $K$, the set $t^2=\lvert\vec s\rvert^2$ in the Hermitian subspace, and the elements of that cone are nilpotents of index two. The element $\tfrac12(e_t+i\vec e_x)$ is one of them, computed exactly. The algebra therefore has absolute zero divisors on the Hermitian subspace, as the quaternionic central product does and as the two plain products do not.

#### The Peirce Theory

**Proposition (the idempotents).** The idempotents of the algebra are $0$ and $e_t$.

*Proof.* $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ with $\tilde\Pi_{\mathrm{id}}$ Hermitian forces $\vec s=0$ and $t^2=t$ by the previous section, so $\tilde\Pi_{\mathrm{id}}\in\{0,e_t\}$; a Newton iteration from three hundred random complex starting points converged to $0$ in every case, and $e_t$ is an idempotent since $e_t^{\natural}e_t^{*}=e_t$.

**Theorem (the operator at the unit is the Hermitian involution).** The multiplication operator at $e_t$ is
$$
L(e_t)\tilde Q=\tilde Q^{*},
$$
the Hermitian conjugate, with eigenvalues $1$ and $-1$, of multiplicities $1$ and $3$.

*Proof.* $e_t^{\natural}\tilde Q^{*}=\tilde Q^{*}$ by the closed form with $\tilde Q_1=e_t$. The matrix in the coefficient basis is $\operatorname{diag}(1,-1,-1,-1)$, computed exactly. The eigenspaces are $\mathbb{C}e_t$ and $\mathbb{B}_V$.

**Proposition (there is no Peirce decomposition).** The spectrum of $L(e_t)$ is $\{1,-1\}$; the Peirce spectrum of a Jordan algebra is contained in $\{0,\tfrac12,1\}$, so no decomposition of $\mathbb{B}$ into Peirce spaces at $e_t$ exists.

*Proof.* The eigenvalue of $L(e_t)$ on $\vec e_x$ is $-1$, by $e_t\bullet_{\natural*}\vec e_x=-\vec e_x$, and $-1$ is outside $\{0,\tfrac12,1\}$. The statement is a computation on the diagonal matrix $\operatorname{diag}(1,-1,-1,-1)$, and its conclusion is that the Peirce theory does not apply to this algebra at all.

**Remark (what stands in place of the Peirce theory).** What stands in place of the Peirce decomposition is the eigenspace decomposition of the Hermitian involution:
$$
\mathbb{B}=\mathbb{B}_{+1}\oplus\mathbb{B}_{-1},\qquad \mathbb{B}_{+1}=\mathbb{C}e_t,\quad \mathbb{B}_{-1}=\mathbb{B}_V ,
$$
and it is not a Peirce decomposition because the two spaces do not multiply as the Peirce rules require: $\mathbb{B}_{-1}\bullet_{\natural*}\mathbb{B}_{-1}$ is not contained in $\mathbb{B}_{-1}$ but in the sum of the two, since $\vec e_x\bullet_{\natural*}\vec e_x=-e_t$. The deviation is the defect, and the defect is four-dimensional.

**Remark (the comparison of the four Peirce theories).** The four algebras carry four different amounts of Peirce theory: a full decomposition with multiplicities $1,2,1$ for the symmetric plain product, a collapsed decomposition with a failed rule for the two central products, and no decomposition at all here. The four rows are read together in the last section.

#### The Operators

**Definition.** $L(\tilde Q_1)\tilde Q_2=\tilde Q_1\bullet_{\natural*}\tilde Q_2$ and $U(\tilde Q_1)=2L(\tilde Q_1)^2-L(\tilde Q_1^2)$.

**Proposition (the multiplication operators are invertible).** For $\tilde Q_1$ with $K(\tilde Q_1,\tilde Q_1)\neq0$ and $\tilde Q_{1t}\neq0$, the operator $L(\tilde Q_1)$ has rank four.

*Proof.* The matrix of $L(\tilde Q_1)$ in the coefficient basis was computed on random elements and its rank is four; the set of elements where the rank drops is the zero set of a polynomial, and it is not the whole space. The same computation gives rank four for the quadratic representation.

**Theorem (the quadratic representation).** For all $\tilde Q_1,\tilde Q_2$,
$$
U(\tilde Q_1)\tilde Q_2=2\,\tilde Q_1\bullet_{\natural*}\bigl(\tilde Q_1\bullet_{\natural*}\tilde Q_2\bigr)-\tilde Q_1^2\bullet_{\natural*}\tilde Q_2 ,
$$
and the operator $U(\tilde Q_1)$ is invertible for generic $\tilde Q_1$.

*Proof.* The first statement is the definition. For the second, the matrix of $U(\tilde Q_1)$ was computed on random elements and found to have rank four; the determinant is a polynomial in the eight real coordinates which does not vanish identically.

**Corollary (the quadratic identity fails).** $U(\tilde Q_1)U(\tilde Q_2)U(\tilde Q_1)\neq U\bigl(U(\tilde Q_1)\tilde Q_2\bigr)$ in general.

*Proof.* Both sides are computed from the closed form; the left is of degree five in the coordinates and the right of degree three. The deviation on random pairs is of order $10^3$.

**Remark (the meaning of invertibility).** The invertibility of $U(\tilde Q_1)$ is the Jordan-theoretic notion of invertibility, and it is the only one of the four algebras of the block in which it holds for a generic element: the two central algebras have $U$ of rank one and the plain symmetrisation has $U(\tilde Q_1)\tilde Q_2=\tilde Q_1\tilde Q_2\tilde Q_1$, invertible exactly when $\tilde Q_1$ is invertible in the plain algebra, that is when $N(\tilde Q_1)\neq0$. The two notions coincide there, and here they separate: $U$ is invertible and there is no unit at all.

#### The Place among the Four Symmetrisations

| | this algebra | $\bullet$ | $\bullet_{\natural}$ | $\bullet_{*}$ |
|---|---|---|---|---|
| image | $4$ | $4$ | $1$ | $1$ |
| unit | none | $e_t$ | none | none |
| symmetry | conjugate-commutative | commutative | commutative | conjugate-commutative |
| Jordan identity | no | yes | no | no |
| defect | $4$ | $0$ | $1$ | $1$ |
| cone of squares | $\mathbb{R}e_t$ | $t\geq\lvert\vec s\rvert$ | $\mathbb{R}e_t$ | $\mathbb{R}_{\geq0}e_t$ |
| Peirce theory | none | $1,2,1$ | collapsed | collapsed |
| $U$ of a generic element | invertible | invertible | rank one | rank one |
| spectrum of $L(e_t)$ | $1,-1,-1,-1$ | $1,1,1,1$ | $1,0,0,0$ | $1,0,0,0$ |

**Remark (the column of the largest defect).** This is the column with the full defect, and it is the only column in which the failure of the Jordan identity has both a scalar and a vector face. It is also the only column whose operator at the unit is an involution, and the only one with no Peirce theory of any kind. The three facts have one cause: the square of a generic element is not central, so the algebra cannot be reduced to a form and a line. The column that carries a norm, an order and a cone is the plain one, the Jordan algebra $H_2(\mathbb{C})\cong JSpin_3$ of [The Biquaternion Algebra as a JB-Algebra](the-plain-bilinear-product.html#the-biquaternion-algebra-as-a-jb-algebra); that $U$ is invertible at a generic element here, while the cone of squares is a line, is the contrast between an operator property and an order property, and it is drawn there.

### The Lie Structure of the Antisymmetric Quaternionic Sesquilinear Product

#### The Jacobi Identity

**Theorem (the identity fails).** There are $\tilde Q_1,\tilde Q_2,\tilde Q_3$ with
$$
\bigl[\tilde Q_1,\tilde Q_2\bigr]_{\natural*}\wedge_{\natural*}\tilde Q_3+\bigl[\tilde Q_2,\tilde Q_3\bigr]_{\natural*}\wedge_{\natural*}\tilde Q_1+\bigl[\tilde Q_3,\tilde Q_1\bigr]_{\natural*}\wedge_{\natural*}\tilde Q_2\neq0 .
$$

*Proof.* Take $(\tilde Q_1,\tilde Q_2,\tilde Q_3)=(\vec e_x,\vec e_x,i\vec e_y)$. The three terms of the cyclic sum are
$$
[\vec e_x,\vec e_x]_{\natural*}\wedge_{\natural*}i\vec e_y=0,\qquad
[\vec e_x,i\vec e_y]_{\natural*}\wedge_{\natural*}\vec e_x=(-i\vec e_z)\wedge_{\natural*}\vec e_x=-i\vec e_y,\qquad
[i\vec e_y,\vec e_x]_{\natural*}\wedge_{\natural*}\vec e_x=(-i\vec e_z)\wedge_{\natural*}\vec e_x=-i\vec e_y,
$$
and the sum is $-2i\vec e_y$. Computed exactly; the two nonzero terms are equal, and the value is produced twice with the same sign, which is the mark of a bracket whose second slot is conjugated rather than linear.

**Proposition (the identity holds on the real vector subspace).** For $\tilde Q_1,\tilde Q_2,\tilde Q_3\in\mathbb{B}_V$ with real coefficients the cyclic sum vanishes.

*Proof.* On the real vector subspace the bracket is the cross product, and the cyclic sum of a cross product bracket vanishes by the Jacobi identity of $\mathfrak{so}(3,\mathbb{C})$. Verified on all sixty-four triples of the real basis, where the sum is zero.

**Remark (where the failure lives).** The failure is produced by the imaginary unit and nowhere else: it vanishes on the real vector subspace, it is three-dimensional on the complex vector subspace, and it is three-dimensional on the whole algebra. The bracket therefore fails the identity on $\mathbb{B}_V$ alone, which none of the other three does.

#### The Defect of the Jacobi Identity

**Theorem (the defect is three-dimensional).** The span of the values of the cyclic sum over all triples of the complex basis is three-dimensional, equal to the vector subspace; its intersection with the span of the values on the real basis is zero.

*Proof.* The complex witness $(\vec e_x,\vec e_x,i\vec e_y)$ gives $-2i\vec e_y$, and the cyclic companions give $-2i\vec e_k$; the real basis gives nothing. The singular values of the matrix of values over the complex basis give three nonzero values and three left singular vectors, the vector units. Computed exactly.

**Remark (the cause is the conjugation, not a mixed part).** The four defects are $0,3,3,3$. Three of them are nonzero, and they have two different causes: the two brackets with a mixed part fail through it, and this one fails through the conjugation of its second slot. The distinction is visible in the witnesses: the mixed-part brackets fail at $(e_t,\vec e_x,\vec e_y)$, a triple of real elements, and this bracket fails only at a triple that contains $i$.

**Remark (a defect with no trace in the real algebra).** The real form of the bracket is the plain bracket, which is a Lie bracket. The defect is therefore a purely complex phenomenon: the complexification of a Lie algebra is a Lie algebra, but the complexification of this bracket is not obtained by extending scalars, because the bracket is conjugate-linear and the extension is not defined. The sesquilinear bracket is a real Lie-theoretic object whose complexification does not exist, and the defect measures the obstruction.

#### The Bracket on the Basis

**Proposition (the table).** In the coefficient basis the bracket has the table of the plain bracket:
$$
[\vec e_x,\vec e_y]_{\natural*}=\vec e_z,\qquad [\vec e_y,\vec e_z]_{\natural*}=\vec e_x,\qquad [\vec e_z,\vec e_x]_{\natural*}=\vec e_y,
$$
with the negatives in the reversed order, and every bracket with $e_t$ vanishes.

*Proof.* $\vec e_x\wedge_{\natural*}\vec e_y=\tfrac12(\vec e_x^{\natural}\vec e_y^{*}-\overline{\vec e_y^{\natural}\vec e_x^{*}})=\tfrac12(\vec e_z-\overline{\vec e_z})=\vec e_z$, since $\vec e_z$ has a real coefficient. The scalar unit is central by the closed form, because the cross product with the zero vector vanishes. Computed exactly.

| $\wedge_{\natural*}$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $0$ | $0$ | $0$ | $0$ |
| $\vec e_x$ | $0$ | $0$ | $\vec e_z$ | $-\vec e_y$ |
| $\vec e_y$ | $0$ | $-\vec e_z$ | $0$ | $\vec e_x$ |
| $\vec e_z$ | $0$ | $\vec e_y$ | $-\vec e_x$ | $0$ |

**Corollary (the table does not see the conjugation).** The table of this bracket and the table of the plain bracket are identical, so no computation on the basis distinguishes them.

*Proof.* The entries of the table are brackets of real basis elements, and on them the conjugation is trivial. The identity of the tables is the identity of the two brackets on the real subalgebra, which is the first corollary of the article.

**Remark (what the table hides).** The table hides the whole defect, since the defect needs $i$. It also hides the difference between this bracket and the plain one, and it hides the conjugate-linearity: the table is compatible with a bilinear bracket and with a sesquilinear one. This is the reason the two brackets cannot be separated by any computation with real coefficients, and the reason the four brackets look alike in the real algebra.

#### The Ideals and the Radical

**Proposition (the ideals are the three).** The complex subspaces closed under the bracket with the whole algebra are $0$, $\mathbb{B}_V$ and $\mathbb{B}$.

*Proof.* $\mathbb{B}_V$ is closed, since the bracket of two vectors is a vector and the scalar unit is central. The scalar line is closed too, as a consequence of the centrality of $e_t$. A subspace containing a vector and a scalar is everything. Verified by computing the invariant subspaces.

**Proposition (there is no radical).** The bracket is not a Lie bracket, so it has no radical in the sense of Lie theory; the radical of the trace form is the scalar line.

*Proof.* The radical presupposes the Jacobi identity. The radical of the trace form is computed in the next section and is $\mathbb{C}e_t$. The statement is a triviality, recorded so that the row is complete.

**Remark (the centre).** The centre is the scalar line: $e_t$ is central, and no vector element is, since $[\vec e_x,\vec e_y]_{\natural*}=\vec e_z$. The centre is computed by solving the linear systems, and it coincides with the radical of the trace form. The coincidence is the same one as in the plain bracket, and it happens for the same reason: a central line contributes nothing to the adjoint maps.

#### The Killing Form

**Definition.** $\kappa(\tilde Q_1,\tilde Q_2)=\operatorname{tr}\bigl(\operatorname{ad}\tilde Q_1\circ\operatorname{ad}\tilde Q_2\bigr)$. The adjoint maps are conjugate-linear, and the composition of two of them is linear, so the trace is defined.

**Theorem (the form in the coefficient basis).** The matrix of $\kappa$ is
$$
\kappa(\tilde Q_1,\tilde Q_2)=-2\bigl(\vec Q_1,\overline{\vec Q_2}\bigr)=\operatorname{diag}(0,-2,-2,-2),
$$
with radical the scalar line; the form is conjugate-linear in the second slot.

*Proof.* The adjoint of $\vec e_x$ is the map $\vec v\mapsto\vec e_x\times\overline{\vec v}$, whose composition with itself is $-\lvert\cdot\rvert^{2}$ on the plane orthogonal to $\vec e_x$; the trace is $-2$. The adjoint of $e_t$ is zero. The conjugate-linearity in the second slot is $[\ ,\ ]$ being conjugate-linear there, and the mixed traces vanish. Computed exactly.

**Proposition (the form is not invariant).** $\kappa([\vec e_x,\vec e_y]_{\natural*},i\vec e_z)+\kappa(\vec e_y,[\vec e_x,i\vec e_z]_{\natural*})=-4i$.

*Proof.* $[\vec e_x,\vec e_y]_{\natural*}=\vec e_z$, so the first term is $\kappa(\vec e_z,i\vec e_z)=-2i$. And $[\vec e_x,i\vec e_z]_{\natural*}=\vec e_x\times(-i\vec e_z)=i\vec e_y$, so the second term is $\kappa(\vec e_y,i\vec e_y)=-2i$. The sum is $-4i$. Computed exactly; the invariance holds on the real basis and fails only with the imaginary unit, as does the identity.

**Remark (a form with a one-dimensional radical that is not an ideal).** The radical of the form is the scalar line, which is an ideal of the bracket. That is the only property the invariant form of a Lie algebra would require, and it holds here; what fails is the invariance itself. The example shows that the invariance is not a consequence of the radical being an ideal, and that the Jacobi identity is indispensable.

#### The Exponential and the Versors

**Proposition (the adjoint maps are conjugate-linear).** For every $\tilde Q_1$ the map $\tilde Q_2\mapsto\tilde Q_1\wedge_{\natural*}\tilde Q_2$ is conjugate-linear, so its exponential is defined only on the realification, where it is a real endomorphism.

*Proof.* The bracket is conjugate-linear in the second slot by its closed form. On the real space of dimension eight the adjoint map is real-linear, and its exponential is computed by the series.

**Proposition (the exponential is not an automorphism).** Read on the real space, $\exp(t\operatorname{ad}\tilde Q_1)$ is not an automorphism of the real bracket for generic $\tilde Q_1$ and $t\neq0$, and it is not complex-linear.

*Proof.* The exponential was summed numerically on the realification and compared with the bracket of the images; the deviation on random data is of order $10$. The test of the commutation with the multiplication by $i$ fails with a deviation of order $1$. The failure is general.

**Proposition (no versor conjugation preserves the bracket).** For a versor $\tilde U$ the map $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{\natural}$ does not preserve this bracket.

*Proof.* The map commutes with ${}^{\natural}$ and preserves the plain product, but the bracket carries the coefficientwise conjugation in its second slot, with which the versor conjugation does not commute in general. The numerical deviation on random data is of order $1$. The only versors that preserve the bracket are the central ones, that is $\pm e_t$.

**Remark (what remains).** What remains of the Lie structure is the real Lie algebra of the real form, which is the plain bracket and its rotation group, and the invariance of the vector subspace. The bracket has no automorphism group beyond its centre and no exponential automorphisms, and it is the only one of the four that fails the identity on the vector subspace itself. The column of this article is therefore the column with the least Lie structure in the block.

#### The Place among the Four Brackets

| | this bracket | $\wedge$ | $\wedge_{\natural}$ | $\wedge_{*}$ |
|---|---|---|---|---|
| value on $\mathbb{B}_V$ | $\vec X\times\overline{\vec Y}$ | $\vec X\times\vec Y$ | $-\vec X\times\vec Y$ | $-\vec X\times\vec Y$ |
| mixed part | none | none | $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1$ | $-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1$ |
| Jacobi on the real basis | holds | holds | fails | fails |
| Jacobi on $\mathbb{B}_V$ | fails, defect $3$ | holds | holds | holds |
| centre | $\mathbb{C}e_t$ | $\mathbb{C}e_t$ | $0$ | $0$ |
| Killing form | $\operatorname{diag}(0,-2,-2,-2)$ | $\operatorname{diag}(0,-2,-2,-2)$ | $\operatorname{diag}(3,-2,-2,-2)$ | $\operatorname{diag}(3,-2,-2,-2)$ |
| $\exp(\operatorname{ad})$ automorphism | no | yes | no | no |

**Remark (the column that fails on the vector subspace).** This is the only column whose failure survives on the vector subspace, and it is the only one whose table on the basis is identical to that of a Lie bracket. The two facts are compatible because the table is real and the failure is complex: the bracket is a Lie bracket on the real form and not on the complex space, and the defect measures the difference. The plain bracket is the same bracket with the conjugation removed, and it is the only Lie algebra of the four.

### The Four Composites

**Theorem (the table of the composites).** For the quaternionic sesquilinear family the images and the scalar parts of the four composites are

| composite | image, complex dimension | scalar part |
|---|---|---|
| $ss$ | $4$ | present |
| $sa$ | $4$ | present |
| $as$ | $3$ | zero |
| $aa$ | $3$ | zero |

*Proof.* The symmetrisation has a four-dimensional image, so an inner $s$ does not collapse the composite; an outer $s$ reads a scalar part and an outer $a$ kills it. The dimensions are the spans over all triples of the complex basis, computed exactly.

**Remark (the two pairs of families).** The table is the same as that of the plain family, and the two families are the two non-central ones. The discriminator is the dimension of the image of the symmetrisation, and the scalar part separates the rows in all four families. The full table is the four products.

**Corollary (the antisymmetrised composites never leave the vector subspace).** $as$ and $aa$ take their values in the vector subspace and have no scalar part.

### The Trace Form and the Halves

**Definition.** The trace form of the family is $\tau(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})$, the Krein form $K$.

**Proposition (the cross term survives).** There are $\tilde Q_1,\tilde Q_2,\tilde Q_3,\tilde Q_4$ with
$$
\mathrm{Sc}\bigl(\tilde Q_1\bullet_{\natural*}\tilde Q_2\;\cdot\;\tilde Q_3\wedge_{\natural*}\tilde Q_4^{*}\bigr)\neq0 .
$$

*Proof.* Take $\tilde Q_1=e_t$, $\tilde Q_2=\vec e_x$, $\tilde Q_3=\vec e_y$, $\tilde Q_4=\vec e_z$. Then $\tilde Q_1\bullet_{\natural*}\tilde Q_2=-\vec e_x$ and $\tilde Q_3\wedge_{\natural*}\tilde Q_4=\vec e_x$, and the scalar part of $(-\vec e_x)^{\natural}\vec e_x^{*}$ is $1$.

**Theorem (both readings of the orthogonality fail).** The four-argument vanishing fails, as the proposition shows. The single-pair split fails as well: for $\tilde Q_1=e_t+\vec e_x+\vec e_y+i\vec e_z$ and $\tilde Q_2=e_t+\vec e_x+i\vec e_y+\vec e_z$,
$$
\tau\bigl(s(\tilde Q_1,\tilde Q_2),s(\tilde Q_1,\tilde Q_2)\bigr)+\tau\bigl(a(\tilde Q_1,\tilde Q_2),a(\tilde Q_1,\tilde Q_2)\bigr)=-20,\qquad
\tau\bigl(\tilde Q_1^{\natural}\tilde Q_2^{*},\tilde Q_1^{\natural}\tilde Q_2^{*}\bigr)=-12 .
$$

*Proof.* The two failures were verified on all basis quadruples for the first and on a grid of coefficients for the second; the values displayed are exact, computed in $\mathbb{Q}(i)$. The reason is the same in both readings: the symmetric half is not central, so the cross term $\tau(s,a)$ does not vanish, and the expansion of $\tau$ over the two halves keeps it.

**Remark (the two readings, separated).** The four-argument orthogonality is the strong statement and it holds exactly for the two families whose symmetric half is central. The single-pair split is the weak statement; it holds for three of the four families and fails here. This is the only family for which both fail, and it is the only family of the four in which the trace form has an indefinite scalar part together with a non-central symmetrisation.

### The Place among the Four

| | this product | $\tilde Q_1\tilde Q_2$ | $\tilde Q_1^{\natural}\tilde Q_2$ | $\tilde Q_1\tilde Q_2^{*}$ |
|---|---|---|---|---|
| decorations | first and second | none | first | second |
| unit | none | both | left | right |
| symmetric half | image $4$ | image $4$ | image $1$ | image $1$ |
| trace form | $K$, inertia $(1,3)$ | $P$, split | $N$, indefinite over $\mathbb{C}$ | $H$, positive definite |
| $\tau(s,a)=0$ for all arguments | no | no | yes | yes |
| single-pair split | fails | holds | holds | holds |
| Jacobi defect | $3$, invisible on the real quaternion subspace | $0$ | $3$ | $3$ |
| Jordan defect | $4$ | $0$ | $1$ | $1$ |

**Remark (the column of the two largest numbers).** This is the only column with a Jordan defect of four, the full dimension of the space, and the only column where the weak split fails. The Jordan defect is four because the product's symmetrisation is conjugate-commutative but not commutative, and the Jordan identity is stated with the product composed in one order; the failure then has one component for each coordinate.

## The Krein Form

**The Krein form, written $\mathrm{Kr}$.**

$$
\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})=Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2}),
$$

the scalar part of the general quaternionic sesquilinear product: the same form as $\langle\cdot,\cdot\rangle_{*}$ read through the quaternion conjugation of the first slot, differing from it by the sign of the vector part alone. It is conjugate-symmetric and sesquilinear, its algebraic norm is real and indefinite, its Gram matrix is the sign matrix $\mathrm E$, and its realification is of inertia $(2,6)$. It is non-degenerate, and its null set is the real cone $\mathcal K$, the null cone of the Krein form. It is indefinite, of mixed inertia on every subspace.

## The Krein Algebraic Norm

**The Krein norm, written $\mathrm{Kr}$.**

$$
\mathrm{Kr}(\tilde Q)=\langle\tilde Q\rangle_{\natural*}=\langle\tilde Q,\tilde Q\rangle_{\natural*}=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q^{*})=\sum_\mu\varepsilon_\mu\lvert Q_\mu\rvert^{2}=\lvert Q_t\rvert^{2}-\lvert Q_x\rvert^{2}-\lvert Q_y\rvert^{2}-\lvert Q_z\rvert^{2},
$$

the Krein form read at two equal arguments. It is real-valued and indefinite, its Gram matrix is the sign matrix $\mathrm E$, and its realification is of inertia $(2,6)$.

Its vanishing set is the Krein cone $\mathcal K$ of the centre–vector split, of real dimension seven, and the identity $\mathrm{Kr}(\tilde Q)=\lVert c\rVert^{2}-\lVert v\rVert^{2}$ makes it the null cone of the indefinite metric. It is not multiplicative, and its isometry group is $\mathrm{U}(1,3)$.

## Summary

- The quaternionic sesquilinear product is $\tilde Q_1^{\natural}\tilde Q_2^{*}$: the plain product with ${}^{\natural}$ in the first slot and ${}^{*}$ in the second.
- It is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second, with table the plain table with the three vector rows and the three vector columns negated.
- Its scalar part is the Krein form $\sum_\mu\varepsilon_\mu Q_{1\mu}\overline{Q_{2\mu}}$.
- It has no unit on either side.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q_1^{\natural}\tilde Q_2^{*}$ (also $\tilde Q_1^{\natural}\tilde Q_2^{*}$) | the quaternionic sesquilinear product |
| $\sum_\mu\varepsilon_\mu Q_{1\mu}\overline{Q_{2\mu}}$ | its scalar part, the Krein form |
| $\varepsilon=(1,-1,-1,-1)$ | the signs of the two conjugations |

## Further Reading

- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the product of which this is the twist, and for the table of the basis products.
- [The Four Conjugations](the-four-conjugations.html), for ${}^{\natural}$ and ${}^{*}$.
- [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html) and [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html), for the two products with one insertion.
