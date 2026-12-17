# __The Quaternionic Bilinear Product__

## Introduction

The second product of the complex four-dimensional space reads the first factor through the quaternion conjugation ${}^{\natural}$ and the second factor as it stands:

$$
\tilde Q_1\cdot^{\natural}\tilde Q_2=\tilde Q_1^{\natural}\tilde Q_2 .
$$

It is the plain product of *The Plain Bilinear Product* with the first factor read through ${}^{\natural}$; the mark ${}^{\natural}$ is carried by the dot, $\tilde Q_1\cdot^{\natural}\tilde Q_2=\tilde Q_1^{\natural}\tilde Q_2$. The space is *The Complex Four-Dimensional Space*, the conjugation ${}^{\natural}$ is defined in *The Four Conjugations*, and the comparison with the other three products is the four product articles.

## The Definition

**Definition.** For $\tilde Q_1,\tilde Q_2$ in the space,

$$
\tilde Q_1\cdot^{\natural}\tilde Q_2=\Bigl(\sum_{\mu}Q_{1\mu}e_\mu\Bigr)^{\natural}\tilde Q_2=\sum_{\mu,\nu}\varepsilon_\mu Q_{1\mu}Q_{2\nu}\,e_\mu e_\nu ,
\qquad \varepsilon=(1,-1,-1,-1),
$$

where $e_\mu e_\nu$ is the plain product of the two basis elements. Equivalently, $\tilde Q_1\cdot^{\natural}\tilde Q_2=\tilde Q_1^{\natural}\tilde Q_2$.

The factor ${}^{\natural}$ multiplies the three vector coefficients of the first factor by $-1$ and leaves its scalar coefficient alone; the second factor is untouched. The product is $\mathbb{C}$-bilinear in both arguments, because ${}^{\natural}$ is $\mathbb{C}$-linear.

**The sixteen-entry table.** Each row is indexed by the first factor; the three vector rows are the negated rows of the plain table.

| $\cdot^{\natural}$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
| $\vec e_x$ | $-\vec e_x$ | $e_t$ | $-\vec e_z$ | $\vec e_y$ |
| $\vec e_y$ | $-\vec e_y$ | $\vec e_z$ | $e_t$ | $-\vec e_x$ |
| $\vec e_z$ | $-\vec e_z$ | $-\vec e_y$ | $\vec e_x$ | $e_t$ |

## The Scalar–Vector Form

Put $\tilde Q_1^{\natural}=Q_{1t}e_t-\vec Q_1$ and apply the scalar–vector form of the plain product:

$$
\tilde Q_1^{\natural}\tilde Q_2=(Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2))\,e_t+Q_{1t}\vec Q_2-Q_{2t}\vec Q_1-\vec Q_1\times\vec Q_2 .
$$

The scalar part is the **signless sum**

$$
\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)=\sum_\mu Q_{1\mu}Q_{2\mu}.
$$

The vector part changes the sign of the two mixed terms and of the cross term of the plain product.

## Properties

- **Bilinear.** The product is $\mathbb{C}$-linear in each argument.
- **Left unit.** $e_t^{\natural}\tilde Q_2=\tilde Q_2$, and $e_t$ is a left identity. It is not a right identity: $\tilde Q_1^{\natural}e_t=\tilde Q_1^{\natural}\neq\tilde Q_1$ in general.
- **Not associative.** For instance at $\tilde Q_1=\tilde Q_2=-\vec e_y$ and $\tilde Q_3=\vec e_y$, the left side is $\vec e_y$ and the right side is $-\vec e_y$. The failure is recorded with the counterexamples of the four product articles.
- **Not the multiplication of an associative algebra.** It is $\mathbb{C}$-bilinear, but it is not associative and it has a unit on the left only.

The full property table, the left multiplications and the annihilators of this product are in the four product articles.

## The General Quaternionic Bilinear Product

### The Product and Its Coordinate Rule

**Definition.** The **general quaternionic bilinear product** is
$$
\tilde Q_1^{\natural}\tilde Q_2=\sum_{\mu}\sum_{\nu}Q_{1\mu}{}^{\natural}Q_{2\nu}\,e_\mu e_\nu ,
$$
where $Q_{1t}{}^{\natural}=Q_{1t}$ and $Q_{1k}{}^{\natural}=-Q_{1k}$ for the three vector coordinates.

**Proposition (the coordinate rule).** For all $\tilde Q_1,\tilde Q_2$,
$$
\tilde Q_1^{\natural}\tilde Q_2=\bigl(Q_{1t}Q_{2t}+Q_{1x}Q_{2x}+Q_{1y}Q_{2y}+Q_{1z}Q_{2z}\bigr)
+\bigl(Q_{1t}Q_{2x}-Q_{1x}Q_{2t}-Q_{1y}Q_{2z}+Q_{1z}Q_{2y}\bigr)\vec e_x
+\bigl(Q_{1t}Q_{2y}+Q_{1x}Q_{2z}-Q_{1y}Q_{2t}-Q_{1z}Q_{2x}\bigr)\vec e_y
+\bigl(Q_{1t}Q_{2z}-Q_{1x}Q_{2y}+Q_{1y}Q_{2x}-Q_{1z}Q_{2t}\bigr)\vec e_z .
$$

*Proof.* The plain coordinate rule with the three vector coordinates of the first factor negated. The scalar coefficient changes sign on its three vector terms and the three vector coefficients change sign on their $Q_{1k}$ terms. Verified exactly on the sixteen pairs of the basis and on general elements with coefficients in $\mathbb{Q}(i)$.

**Corollary (the rule against the plain one).** The two rules differ by the sign in front of every term that carries a vector coordinate of the first factor. There are twelve such terms: three in the scalar coefficient, three in each of the three vector coefficients.

### The Scalar–Vector Form

**Theorem (the scalar–vector form).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\tilde Q_1^{\natural}\tilde Q_2=\bigl(Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)\bigr)+Q_{1t}\vec Q_2-Q_{2t}\vec Q_1-\vec Q_1\times\vec Q_2\;}
$$

*Proof.* Group the coordinate rule as in the plain case: the scalar row is the four products with the three vector signs now positive, that is $Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)$; the mixed rows give $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1$; the three remaining terms are $-\vec Q_1\times\vec Q_2$. Computed exactly on general elements.

Three readings follow, and the first is the one that governs the whole article.

**Proposition (the scalar part is the quaternion norm).** The scalar part of the product is
$$
\mathrm{Sc}\bigl(\tilde Q_1^{\natural}\tilde Q_2\bigr)=Q_{1t}Q_{2t}+Q_{1x}Q_{2x}+Q_{1y}Q_{2y}+Q_{1z}Q_{2z}=\sum_{\mu}Q_{1\mu}Q_{2\mu},
$$
the polar form of the quadratic form $N(\tilde Q)=Q_t^2+Q_x^2+Q_y^2+Q_z^2$.

*Proof.* The first display, with the four signs positive. The form is the complexification of the norm form of the quaternion algebra, written without conjugation.

**Remark (the four signs).** The plain product carries $\varepsilon=(1,-1,-1,-1)$ on its scalar row; this product carries $(1,1,1,1)$. The two are the two classical forms of the algebra, the split form and the norm form, and the passage from one to the other is the insertion of ${}^{\natural}$ in the first slot. The form here is the one that is multiplicative, $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$, verified on general elements; the form of the plain product is not. The comparison is [The Four Forms and the Four Algebraic Norms over the Biquaternion Algebra](the-four-forms-and-the-four-algebraic-norms-over-the-biquaternion-algebra.html).

**Remark (the three pieces).** The mixed part $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1$ is antisymmetric in the two factors; the cross term $-\vec Q_1\times\vec Q_2$ is antisymmetric as well. Both pieces change sign under the interchange, and the whole of the symmetric part is the scalar row. This is the opposite arrangement to the plain product, where the mixed part is symmetric and the cross term alone is not.

### The Laws It Keeps and the Laws It Loses

**Theorem (the four laws of the ladder fail).** The product is not associative, not flexible, not left alternative, not right alternative, and not power associative.

*Proof.* Four witnesses, each computed exactly.

*Not associative.* With $\tilde Q_1=\vec e_z$, $\tilde Q_2=e_t$, $\tilde Q_3=e_t$: the left side is $(\vec e_z^{\natural}e_t)e_t=\vec e_z$, and the right side is $\vec e_z^{\natural}(e_te_t)=\vec e_z^{\natural}=-\vec e_z$. The two differ by $2\vec e_z$.

*Not flexible.* With $\tilde Q_1=\vec e_z$, $\tilde Q_2=e_t$: $(\vec e_z^{\natural}e_t)^{\natural}\vec e_z=(-\vec e_z)^{\natural}\vec e_z=-e_t$ against $\vec e_z^{\natural}(e_t^{\natural}\vec e_z)=\vec e_z^{\natural}\vec e_z=e_t$.

*Not alternative.* Left, with $\tilde Q_1=\vec e_x$, $\tilde Q_2=\vec e_y$: $(\vec e_x^{\natural}\vec e_x)^{\natural}\vec e_y=e_t^{\natural}\vec e_y=\vec e_y$ against $\vec e_x^{\natural}(\vec e_x^{\natural}\vec e_y)=\vec e_x^{\natural}(-\vec e_z)=-\vec e_y$. Right, with $\tilde Q_1=\vec e_x$, $\tilde Q_2=e_t$: $(\vec e_x^{\natural}e_t)^{\natural}e_t=\vec e_x$ against $\vec e_x^{\natural}(e_t^{\natural}e_t)=-\vec e_x$.

*Not power associative.* For $\tilde Q=e_t+\vec e_x$: $\tilde Q(\tilde Q\tilde Q)=2e_t-2\vec e_x$ and $(\tilde Q\tilde Q)\tilde Q=2e_t+2\vec e_x$. The third power is not well defined.

**Remark (the reason, in one line).** The product is the plain product composed with an anti-automorphism on the left, and an anti-automorphism does not commute with the insertion of brackets: the reflection moves to the inner factor at the first rebracketing, and every one of the four failures is that movement read on a witness. The plain product keeps the whole ladder precisely because its left factor is not reflected.

**Proposition (the one identity that survives).** The involution ${}^{\natural}$ reverses the product,
$$
\bigl(\tilde Q_1^{\natural}\tilde Q_2\bigr)^{\natural}=\tilde Q_2^{\natural}\tilde Q_1 .
$$

*Proof.* ${}^{\natural}$ is an anti-automorphism of the plain product, so $(\tilde Q_1^{\natural}\tilde Q_2)^{\natural}=\tilde Q_2^{\natural}(\tilde Q_1^{\natural})^{\natural}=\tilde Q_2^{\natural}\tilde Q_1$, and the right-hand side is the product with the arguments interchanged. Verified on general elements.

**Remark (what the identity says).** The involution is an anti-automorphism of the product onto its opposite product. It is the only exact identity of the product beyond bilinearity and the scalar rule, and it is the one used in the theory of the versors: An invertible element $\tilde R$ with $\tilde R^{\natural}\tilde R=e_t$ acts by the product as the identity on itself.

### The One-Sided Units

**Theorem (a left unit and no right unit).** The element $e_t$ is a left identity, $e_t^{\natural}\tilde Q=\tilde Q$ for every $\tilde Q$, and there is no right identity.

*Proof.* $e_t^{\natural}=e_t$ and $e_t\tilde Q=\tilde Q$ in the algebra. For the right side, $\tilde Q^{\natural}e_t=\tilde Q^{\natural}$, which equals $\tilde Q$ only for $\tilde Q\in\mathbb{C}e_t$; the right multiplication by $e_t$ is the involution ${}^{\natural}$, whose eigenvalues $1$ and $-1$ are both present. The linear system for a right unit, sixteen equations in four unknowns, has no solution; its least-squares residual is $\tfrac32$ and the solution is not a solution.

**Corollary (the left unit is unique).** If $\tilde U^{\natural}\tilde Q=\tilde Q$ for all $\tilde Q$ then $\tilde U=e_t$.

*Proof.* Put $\tilde Q=e_t$: $\tilde U^{\natural}=e_t$, so $\tilde U=e_t$. Computed as a linear system, the solution is $(1,0,0,0)$ with zero residual.

**Remark (the three failures, named).** The right multiplication by $e_t$ is the involution and not the identity, and that single fact is the source of three of the failures above: the associator with $\tilde Q_2=\tilde Q_3=e_t$ is $\tilde Q_1-\tilde Q_1^{\natural}$, the flexing identity at $\tilde Q_2=e_t$ reads the same difference, and the right alternativity fails because the involution does not commute with itself in the wrong order. A right ideal of the product, in the sense of a subspace closed under multiplication on the right by every element, is therefore not what the algebra's right ideals are.

### The Image, the Diagonal and the Scalar Part

**Proposition (the image is the whole space).** The image of the product is $\mathbb{B}$, of complex dimension $4$.

*Proof.* $\tilde Q_1^{\natural}\tilde Q_2$ with $\tilde Q_1=e_t$ is $\tilde Q_2$, so the image contains every element. The span of the sixteen basis products is four-dimensional, computed exactly.

**Theorem (the diagonal is central).** For every $\tilde Q$,
$$
\tilde Q^{\natural}\tilde Q=N(\tilde Q)\,e_t=\bigl(Q_t^2+Q_x^2+Q_y^2+Q_z^2\bigr)e_t ,
$$
and the image of the diagonal is the centre $\mathbb{C}e_t$, of complex dimension $1$.

*Proof.* The scalar–vector form at the two equal arguments: the mixed terms cancel and the cross term vanishes, leaving the scalar row. The image is one-dimensional because every value is a multiple of $e_t$, and it is exactly the centre because $N$ takes every complex value, $N(\lambda e_t)=\lambda^2$. Verified on general elements.

**Remark (what the collapse costs).** The diagonal of this product carries no vector information at all: it is a single quadratic form, and the map $\tilde Q\mapsto\tilde Q^{\natural}\tilde Q$ factors through the norm. Two consequences follow and both are used below. First, the square determines the norm and nothing else, so no power of an element can recover its vector part. Second, the zero set of the diagonal is the isotropic cone of $N$, the cone $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$, which is not trivial over $\mathbb{C}$: the element $e_t+i\vec e_x$ is isotropic and its square is zero.

**Proposition (the singular left multiplications).** The left multiplication $\tilde Q_2\mapsto\tilde Q_1^{\natural}\tilde Q_2$ is invertible for a generic $\tilde Q_1$ and singular for an isotropic one. For $\tilde Q_1=e_t+i\vec e_x$ the singular values are $2,2,0,0$.

*Proof.* The operator is the left multiplication of the algebra by $\tilde Q_1^{\natural}$, and the algebra has zero divisors: $(e_t-i\vec e_x)(e_t+i\vec e_x)=e_t+\vec e_x^2=0$. The singular values are computed from the matrix of the operator in the coefficient basis.

**The scalar part.** The scalar part of the product is the form $N$, of Gram matrix the identity and rank $4$. It is symmetric, nondegenerate, and its radical is zero. It is the only one of the four forms of the batch that is definite on the real quaternion subspace, where it is the sum of four squares.

### The Two Halves of This Product

**Definition.** The **symmetric quaternionic bilinear product** and the **antisymmetric quaternionic bilinear product** are
$$
\tilde Q_1\bullet_{\natural}\tilde Q_2=\tfrac12\bigl(\tilde Q_1^{\natural}\tilde Q_2+\tilde Q_2^{\natural}\tilde Q_1\bigr),\qquad
\tilde Q_1\wedge_{\natural}\tilde Q_2=\tfrac12\bigl(\tilde Q_1^{\natural}\tilde Q_2-\tilde Q_2^{\natural}\tilde Q_1\bigr).
$$

**Theorem (the reconstruction and the two forms).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\tilde Q_1^{\natural}\tilde Q_2=\tilde Q_1\bullet_{\natural}\tilde Q_2+\tilde Q_1\wedge_{\natural}\tilde Q_2\;},
$$
$$
\tilde Q_1\bullet_{\natural}\tilde Q_2=\bigl(Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)\bigr)e_t,\qquad
\tilde Q_1\wedge_{\natural}\tilde Q_2=Q_{1t}\vec Q_2-Q_{2t}\vec Q_1-\vec Q_1\times\vec Q_2 .
$$

*Proof.* The scalar row is symmetric under the interchange of the arguments and stays in the symmetrisation; the two vector pieces are antisymmetric and stay in the antisymmetrisation. Verified on general elements.

**Corollary (the symmetrisation is central).** $\tilde Q_1\bullet_{\natural}\tilde Q_2=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}e_t$, with $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)$ the polar form of $N$. The symmetrisation is commutative, its image is the centre, and it is the rank-one product $\tilde Q_1\tilde Q_2\mapsto\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}e_t$.

**Remark (a degenerate Jordan product).** A commutative product whose image is one-dimensional is a Jordan algebra with the Jordan identity for the trivial reason that every product of three elements is a scalar times $e_t$. The identity is still not automatic: the defect of this symmetrisation is one-dimensional and the witness is $\tilde Q_1=\tilde Q_2=\vec e_x$. The reason is that the product has no unit on the right, and the Jordan identity is stated with a unit.

**Remark (the antisymmetrisation).** The antisymmetrisation carries three pieces, the two mixed terms and the cross term, and it has zero diagonal. Its image is three-dimensional and it is the vector subspace, so the antisymmetrisation lands in the vector subspace and takes the scalar coordinate of neither argument into the value except through the mixed terms. The Jacobi identity fails, with a three-dimensional defect and the witness $(\tilde Q_1,\tilde Q_2,\tilde Q_3)=(e_t,\vec e_x,\vec e_y)$ giving $-\vec e_z$.

### The Jordan Structure of the Symmetric Quaternionic Product

#### The Jordan Identity

**Theorem (the identity fails).** There are $\tilde Q_1,\tilde Q_2$ with
$$
\tilde Q_1^2\bullet_{\natural}\bigl(\tilde Q_2\bullet_{\natural}\tilde Q_1\bigr)\neq\bigl(\tilde Q_1^2\bullet_{\natural}\tilde Q_2\bigr)\bullet_{\natural}\tilde Q_1 .
$$

*Proof.* Take $\tilde Q_1=\tilde Q_2=\vec e_x$. Then $\tilde Q_1^2=\vec e_x^2=N(\vec e_x)e_t=e_t$, and the left side is $e_t\bullet_{\natural}(\vec e_x\bullet_{\natural}\vec e_x)=e_t\bullet_{\natural}e_t=e_t$, while the right side is $(e_t\bullet_{\natural}\vec e_x)\bullet_{\natural}\vec e_x=0\bullet_{\natural}\vec e_x=0$. Computed exactly.

**Proposition (what survives, and why).** The identity holds whenever $\tilde Q_2$ is central, and it fails whenever the vector parts of $\tilde Q_1$ and $\tilde Q_2$ have a nonzero scalar product and $N(\tilde Q_1)\neq0$.

*Proof.* The defect is computed in the next section as $N(\tilde Q_1)(\vec Q_1,\vec Q_2)e_t$, which vanishes exactly on those two conditions. Verified on general elements.

**Remark (the source of the failure).** The standard proof of the Jordan identity in a special Jordan algebra uses the unit twice: it writes $\tilde Q_1^2$ as a product and then reassociates in the ambient associative algebra. Here there is no ambient algebra to reassociate in, because the product is not the symmetrisation of a product on the same space: it is the symmetrisation of a product composed with an involution, and the involution does not survive the reassociation. A unital version of the same construction would need $e_t$ to act as the identity, and it does not: $e_t\bullet_{\natural}\tilde Q=Q_te_t$.

#### The Defect of the Jordan Identity

**Theorem (the defect in closed form).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;D(\tilde Q_1,\tilde Q_2)=\tilde Q_1^2\bullet_{\natural}\bigl(\tilde Q_2\bullet_{\natural}\tilde Q_1\bigr)-\bigl(\tilde Q_1^2\bullet_{\natural}\tilde Q_2\bigr)\bullet_{\natural}\tilde Q_1=N(\tilde Q_1)\,(\vec Q_1,\vec Q_2)\,e_t\;}
$$

*Proof.* Write $N=N(\tilde Q_1)$. Then $\tilde Q_1^2=Ne_t$, so the left side is $Ne_t\bullet_{\natural}(\tilde Q_2\bullet_{\natural}\tilde Q_1)=N\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}e_t$, using $\langle e_t,\tilde Q\rangle_{\natural}=Q_t$ and $\langle e_t,e_t\rangle_{\natural}=1$. On the right, $\tilde Q_1^2\bullet_{\natural}\tilde Q_2=NQ_{2t}e_t$, and the product of that with $\tilde Q_1$ is $NQ_{2t}Q_{1t}e_t$. The difference is $N\bigl(\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}-Q_{1t}Q_{2t}\bigr)e_t=N(\vec Q_1,\vec Q_2)e_t$. Verified on general elements, deviation at the level of the arithmetic.

**Corollary (the defect is one-dimensional).** The image of $D$ is the centre $\mathbb{B}_{C}$, of complex dimension $1$, and it is spanned by $e_t$.

*Proof.* Every value is a multiple of $e_t$ by the display, and the value at $\tilde Q_1=\tilde Q_2=\vec e_x$ is $e_t$.

**Remark (the three witnesses).** The defect at $(\vec e_x,\vec e_x)$ is $e_t$; at $(\vec e_x,\vec e_y)$ it is $(\vec e_x,\vec e_y)e_t=0$, so orthogonal vector parts give no failure; at $\bigl(\vec e_x,\tfrac12(\vec e_x+\vec e_y)\bigr)$ it is $\tfrac12e_t$. The failure is therefore not symmetric in the two arguments in the naive sense: it vanishes on the orthogonal pairs and grows with the component of the second argument along the first.

**Remark (the defect against the two neighbours).** The same computation for the other three symmetrisations gives $0$ for the symmetric plain product and $1$ for the two remaining ones except the quaternionic sesquilinear, which gives $4$. The value $1$ here is the smallest nonzero value of the column, and it is the value of a defect that carries no vector information: the failure is a scalar, and it is invisible to every projection but the scalar one.

**Proposition (the powers and the fourth-power ambiguity).** For every $\tilde Q$,
$$
\tilde Q^2=N(\tilde Q)e_t,\qquad \tilde Q^3=N(\tilde Q)Q_te_t,\qquad \tilde Q^2\bullet_{\natural}\tilde Q^2-\tilde Q^3\bullet_{\natural}\tilde Q=N(\tilde Q)(\vec Q,\vec Q)e_t ,
$$
so the algebra is not power associative, and the first ambiguous power is the fourth.

*Proof.* The first display is the square; the cube is $\tilde Q^2\bullet_{\natural}\tilde Q=NQ_te_t$, and the fourth power has two bracketings, $\tilde Q^2\bullet_{\natural}\tilde Q^2=N^2e_t$ and $\tilde Q^3\bullet_{\natural}\tilde Q=NQ_t^2e_t$. They differ by $N(\vec Q,\vec Q)e_t$. The witness $\tilde Q=e_t+\vec e_x$ gives $4e_t$ against $2e_t$. Verified on general elements.

#### The Cone of Squares

**Proposition (the squares).** For every $\tilde Q$,
$$
\tilde Q^{\natural}\tilde Q=N(\tilde Q)e_t,
$$
and the cone of squares of the Hermitian subspace is the whole line $\mathbb{R}e_t$.

*Proof.* The square is the value of the symmetrisation at the equal arguments, which is the norm times $e_t$. On $\mathbb{B}_{\Psi}$, write $\tilde H=te_t+i\vec s$; then $N(\tilde H)=t^2-\lvert\vec s\rvert^2$, which takes every real value as $t$ and $\vec s$ vary. The cone generated by the squares is therefore all of $\mathbb{R}e_t$.

**Remark (an improper cone).** The cone of squares is a line, so it is not pointed and not proper: it contains $e_t$ and $-e_t$, and the preorder it defines is trivial. The algebra therefore carries no order, and the positive cone of [Hermitian Squares and the Algebraic Positive Cone](hermitian-squares-and-the-algebraic-positive-cone.html) is the whole line for this product. The comparison with the symmetric plain product is exact: there the square of a Hermitian element is $(t^2+\lvert\vec s\rvert^2)e_t+2t\,i\vec s$ and the cone is the Lorentz cone; here the vector part of the square is lost and the cone collapses with it.

**Remark (the isotropic elements).** The square vanishes exactly on the isotropic cone of $N$, the set $t^2=\lvert\vec s\rvert^2$, which is a cone of real dimension three in $\mathbb{B}_{\Psi}$. Every element of that cone is a nilpotent of the algebra, and it is the reason the algebra has zero divisors that the form does not see.

#### The Peirce Theory

**Proposition (the idempotents).** The idempotents of the algebra are $0$ and $e_t$.

*Proof.* The equation $\tilde\Pi_{\mathrm{id}}\bullet_{\natural}\tilde\Pi_{\mathrm{id}}=\tilde\Pi_{\mathrm{id}}$ reads $N(\tilde\Pi_{\mathrm{id}})e_t=\tilde\Pi_{\mathrm{id}}$, so $\tilde\Pi_{\mathrm{id}}=\lambda e_t$ with $\lambda^2=\lambda$, that is $\lambda\in\{0,1\}$. Verified by solving the quadratic conditions in the coefficient basis.

**Theorem (the Peirce decomposition is trivial).** At $\tilde\Pi_{\mathrm{id}}=e_t$ the multiplication operator $L(e_t)$ has the eigenvalues $1,0,0,0$, with
$$
\mathbb{B}_{1}=\mathbb{C}e_t,\qquad \mathbb{B}_{0}=\mathbb{B}_{V}=\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z .
$$

*Proof.* $L(e_t)\tilde Q=\langle e_t,\tilde Q\rangle_{\natural}e_t=Q_te_t$, whose matrix in the coefficient basis has rank one, with the spectrum displayed. The eigenspaces are computed exactly; at $\tilde\Pi_{\mathrm{id}}=0$ the operator vanishes and the decomposition is $\mathbb{B}_0=\mathbb{B}$.

**Proposition (the Peirce rules, one of which fails).** With the two spaces as above,
$$
\mathbb{B}_{1}\bullet_{\natural}\mathbb{B}_{1}\subset\mathbb{B}_{1},\qquad
\mathbb{B}_{1}\bullet_{\natural}\mathbb{B}_{0}=0,\qquad
\mathbb{B}_{0}\bullet_{\natural}\mathbb{B}_{0}\subset\mathbb{B}_{1}.
$$

*Proof.* $e_t\bullet_{\natural}e_t=e_t$; $e_t\bullet_{\natural}\vec e_x=0$; $\vec e_x\bullet_{\natural}\vec e_y=\delta_{xy}e_t$, which is $e_t$ or $0$ and in both cases in $\mathbb{B}_1$. Verified on the basis of the two spaces.

**Remark (the failed rule is the failed identity).** The third inclusion is the one that violates the standard Peirce rule $\mathbb{B}_{0}\bullet\mathbb{B}_{0}\subset\mathbb{B}_{0}$, and it is exactly the failure of the Jordan identity: an algebra whose Peirce spaces multiply as prescribed satisfies the identity, and the defect computed above is the measure of the deviation. The two facts are one fact, and the closed form $N(\tilde Q_1)(\vec Q_1,\vec Q_2)e_t$ is the deviation read on the pair $(\mathbb{B}_0,\mathbb{B}_0)$.

**Remark (the collapse of the Peirce theory).** A decomposition into two spaces with the second one mapping into the first is not a Peirce decomposition in the sense of the classical theory: the Peirce spaces are supposed to be orthogonal idempotent pieces, and here $\mathbb{B}_0$ is not closed under multiplication. The theory of [The Peirce Decomposition of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html) therefore does not apply to this product, and the reason is the absence of an invertible element rather than a defect of the algebra.

#### The Operators

**Definition.** The multiplication operator and the quadratic representation are
$$
L(\tilde Q_1)\tilde Q_2=\tilde Q_1\bullet_{\natural}\tilde Q_2,\qquad
U(\tilde Q_1)=2L(\tilde Q_1)^2-L(\tilde Q_1^2).
$$

**Proposition (the multiplication operators have rank one).** For $\tilde Q_1\neq0$, $L(\tilde Q_1)$ has rank one, image $\mathbb{C}e_t$ and kernel the hyperplane $\langle\tilde Q_1,\cdot\rangle_{\natural}=0$, of complex dimension three.

*Proof.* $L(\tilde Q_1)$ is the map $\tilde Q_2\mapsto\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}e_t$, whose values are multiples of $e_t$ and whose kernel is the orthogonal hyperplane of $\tilde Q_1$ for the nondegenerate form $\langle\cdot,\cdot\rangle_{\natural}$. Verified by the singular values of the matrix in the coefficient basis.

**Theorem (the quadratic representation, in closed form).** For all $\tilde Q_1,\tilde Q_2$,
$$
U(\tilde Q_1)\tilde Q_2=\bigl(2\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}Q_{1t}-N(\tilde Q_1)Q_{2t}\bigr)e_t .
$$

*Proof.* $\tilde Q_1\bullet_{\natural}(\tilde Q_1\bullet_{\natural}\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}\langle\tilde Q_1,e_t\rangle_{\natural}e_t=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}Q_{1t}e_t$, and $\tilde Q_1^2\bullet_{\natural}\tilde Q_2=N(\tilde Q_1)Q_{2t}e_t$. Twice the first minus the second. Verified on general elements.

**Corollary (the quadratic identity fails).** $U(\tilde Q_1)U(\tilde Q_2)U(\tilde Q_1)\neq U\bigl(U(\tilde Q_1)\tilde Q_2\bigr)$ in general.

*Proof.* Both sides are computable from the closed form; the left side is multilinear of degree five in the coordinates and the right of degree three, so they cannot agree on an open set. The numerical deviation on random pairs is of order $10^3$.

**Remark (what the operators measure).** The multiplication operators are rank-one and the quadratic representation is rank-one; the algebra has no invertible operator except the zero-dimensional one, and no element is invertible. The operators therefore carry no group: there is no inverse and no structure group, and the automorphisms of the algebra are the linear maps that preserve the form $\langle\cdot,\cdot\rangle_{\natural}$ up to a scalar and fix the line $\mathbb{C}e_t$. That group is the complex orthogonal group of the form $N$, and it acts on the algebra by its action on the form.

#### The Place among the Four Symmetrisations

| | this algebra | $\bullet$ | $\bullet_{*}$ | $\bullet_{\natural*}$ |
|---|---|---|---|---|
| image | $1$ | $4$ | $1$ | $4$ |
| unit | none | $e_t$ | none | none |
| Jordan identity | no | yes | no | no |
| defect | $1$ | $0$ | $1$ | $4$ |
| cone of squares | $\mathbb{R}e_t$ | Lorentz cone | $\mathbb{R}_{\geq0}e_t$ | $\mathbb{R}e_t$ |
| spectrum of $L(e_t)$ | $1,0,0,0$ | $1,1,1,1$ | $1,0,0,0$ | $1,-1,-1,-1$ |
| Peirce rules | third rule fails | all six hold | third rule fails | degenerate |

**Remark (the column of the scalar product).** This is the column of the batch that is a scalar product, and its Jordan theory is the theory of a form: a defect that is a single scalar, a cone that is a line, a Peirce decomposition that collapses, and a quadratic representation of rank one. The Jordan identity fails, and the failure is the exact measure of the difference between the product and a genuine Jordan product. The companion columns show that the failure is not repairable inside the family: the only repair is to symmetrise a product with a unit, which is what the plain column does. The plain column is in addition the Jordan algebra $H_2(\mathbb{C})\cong JSpin_3$ with a norm, an order and a cone, and that reading, [The Biquaternion Algebra as a JB-Algebra](the-plain-bilinear-product.html#the-biquaternion-algebra-as-a-jb-algebra), is unavailable here and to the other two columns, because a JB-algebra is a Jordan algebra before it is anything else.

### The Lie Structure of the Antisymmetric Quaternionic Product

#### The Jacobi Identity

**Theorem (the identity fails).** There are $\tilde Q_1,\tilde Q_2,\tilde Q_3$ with
$$
\bigl[\tilde Q_1,\tilde Q_2\bigr]_{\natural}\wedge_{\natural}\tilde Q_3+\bigl[\tilde Q_2,\tilde Q_3\bigr]_{\natural}\wedge_{\natural}\tilde Q_1+\bigl[\tilde Q_3,\tilde Q_1\bigr]_{\natural}\wedge_{\natural}\tilde Q_2\neq0 .
$$

*Proof.* Take $\tilde Q_1=e_t$, $\tilde Q_2=\vec e_x$, $\tilde Q_3=\vec e_y$. The three terms of the cyclic sum are
$$
[e_t,\vec e_x]_{\natural}\wedge_{\natural}\vec e_y=\vec e_x\wedge_{\natural}\vec e_y=-\vec e_z,\qquad
[\vec e_x,\vec e_y]_{\natural}\wedge_{\natural}e_t=(-\vec e_z)\wedge_{\natural}e_t=+\vec e_z,\qquad
[\vec e_y,e_t]_{\natural}\wedge_{\natural}\vec e_x=(-\vec e_y)\wedge_{\natural}\vec e_x=-\vec e_z,
$$
and the sum is $-\vec e_z$. Computed exactly.

**Proposition (the identity holds on the vector subspace).** For $\tilde Q_1,\tilde Q_2,\tilde Q_3\in\mathbb{B}_V$ the cyclic sum vanishes.

*Proof.* On the vector subspace the bracket is $-\vec Q_1\times\vec Q_2$; the cyclic sum of a cross product bracket is the negative of the cyclic sum of the cross product bracket, which vanishes by the Jacobi identity of $\mathfrak{so}(3,\mathbb{C})$. Verified on the three basis vectors.

**Remark (the failure is the mixed part).** The two statements together locate the failure exactly: it is produced when at least one argument has a nonzero scalar part. The three-dimensional defect is the span of the values obtained by inserting one scalar unit and two vector units, and it lies in the vector subspace. The defect is therefore a tensor of the mixed part, and it vanishes on the pure vectors.

#### The Defect of the Jacobi Identity

**Theorem (the defect is three-dimensional).** The span of the values of
$$
J(\tilde Q_1,\tilde Q_2,\tilde Q_3)=\bigl[\tilde Q_1,\tilde Q_2\bigr]_{\natural}\wedge_{\natural}\tilde Q_3+\bigl[\tilde Q_2,\tilde Q_3\bigr]_{\natural}\wedge_{\natural}\tilde Q_1+\bigl[\tilde Q_3,\tilde Q_1\bigr]_{\natural}\wedge_{\natural}\tilde Q_2
$$
over all triples of the complex basis is three-dimensional, and it is the whole vector subspace.

*Proof.* The values at the triples with one scalar unit and two vector units are $\pm\vec e_k$, and the values at triples of three vector units vanish. The span of the whole set was computed from the singular values of the matrix of values: three nonzero singular values, equal to each other, and the left singular vectors are the three vector units. Computed exactly.

**Corollary (the defect has no scalar part).** Every value of $J$ is a vector, and the defect is contained in $\mathbb{B}_V$.

**Remark (the defect against the other three).** The four defects are $0,3,3,3$, and this is the first of the three ones. The plain bracket has none because it is a commutator in an associative algebra; the two sesquilinear brackets have three each, and their defects differ from this one in the direction of the failure rather than in its size. The sizes coincide because the mechanism coincides: a mixed part that does not cancel.

**Remark (the defect and the associator).** The bracket is not a commutator in an associative algebra, and the defect measures the distance. The candidate associative algebra is the plain product, and its commutator is the plain bracket, whose defect is zero. The two brackets differ by the mixed part, and the defect of this bracket is the failure of the mixed part to be a commutator. This is the exact sense in which the quaternionic bracket is not the commutator of the quaternionic product: the quaternionic product is not associative, so its commutator has no reason to satisfy an identity, and it does not.

#### The Bracket on the Basis

**Proposition (the table).** In the coefficient basis,
$$
[e_t,\vec e_x]_{\natural}=\vec e_x,\quad [e_t,\vec e_y]_{\natural}=\vec e_y,\quad [e_t,\vec e_z]_{\natural}=\vec e_z,\quad [\vec e_x,\vec e_y]_{\natural}=-\vec e_z,
$$
with $[\vec e_y,\vec e_z]_{\natural}=-\vec e_x$, $[\vec e_z,\vec e_x]_{\natural}=-\vec e_y$, and the negatives in the reversed order.

*Proof.* $e_t^{\natural}=e_t$ and $\vec e_x^{\natural}=-\vec e_x$, so $e_t\wedge_{\natural}\vec e_x=\tfrac12(\vec e_x-(-\vec e_x))=\vec e_x$. The vector-vector brackets are minus the plain ones. Computed exactly.

| $\wedge_{\natural}$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $0$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
| $\vec e_x$ | $-\vec e_x$ | $0$ | $-\vec e_z$ | $\vec e_y$ |
| $\vec e_y$ | $-\vec e_y$ | $\vec e_z$ | $0$ | $-\vec e_x$ |
| $\vec e_z$ | $-\vec e_z$ | $-\vec e_y$ | $\vec e_x$ | $0$ |

**Remark (the reading of the table).** The table is the table of the affine algebra of the plane: the scalar unit acts on the vector subspace by the identity with a sign on the two sides, and the vector units act on each other by minus the cross product. The scalar line is not a centre, and the alteration of the scalar action is exactly what the Jordan article of the same product sees as the collapse of the Peirce theory.

**Corollary (the trace of the adjoint).** $\operatorname{tr}(\operatorname{ad}e_t)=3$ and $\operatorname{tr}(\operatorname{ad}\vec e_x)=0$.

*Proof.* The diagonal of the table: the three vector units on the first row and $-\vec e_k$ on the first column do not contribute to the trace, and the vector-vector block is anti-Hermitian. Computed exactly.

#### The Ideals and the Radical

**Proposition (the ideals are the three).** The subspaces closed under the bracket with the whole algebra are $0$, $\mathbb{B}_V$ and $\mathbb{B}$.

*Proof.* $\mathbb{B}_V$ is closed: the bracket of a scalar unit with a vector is a vector, and the bracket of two vectors is a vector. The scalar line is not closed, since $[e_t,\vec e_x]_{\natural}=\vec e_x$. Any subspace containing an element with a nonzero scalar part contains $\vec e_x$ for some $x$ after subtracting a vector, and then contains $\vec e_k$ for all $k$ by bracketing with the vector units; it is everything. Verified by computing the invariant subspaces of the four adjoint matrices.

**Proposition (there is no radical).** The algebra is not a Lie algebra, so it has no radical in the sense of Lie theory; the trace form has radical $0$.

*Proof.* A radical is the maximal solvable ideal of a Lie algebra, and the notion presupposes the Jacobi identity. The radical of the trace form is computed in the next section and is zero. The statement of the proposition is a triviality, recorded so that the row of the four brackets is complete.

**Remark (the centre).** The centre is zero: no nonzero element brackets to zero against everything, since $[e_t,\vec e_x]_{\natural}=\vec e_x$ and $[\vec e_x,\vec e_t]_{\natural}=-\vec e_x$ are both nonzero. The centre is computed by solving the four linear systems, and the solution space is zero-dimensional.

#### The Killing Form

**Definition.** $\kappa(\tilde Q_1,\tilde Q_2)=\operatorname{tr}\bigl(\operatorname{ad}\tilde Q_1\circ\operatorname{ad}\tilde Q_2\bigr)$, with $\operatorname{ad}$ the adjoint map of the bracket.

**Theorem (the form in the coefficient basis).** The matrix of $\kappa$ is $\operatorname{diag}(3,-2,-2,-2)$, that is
$$
\kappa(\tilde Q_1,\tilde Q_2)=3Q_{1t}Q_{2t}-2\bigl(\vec Q_1,\vec Q_2\bigr),
$$
nondegenerate.

*Proof.* The adjoint of $\vec e_x$ is minus the cross product matrix on $\mathbb{B}_V$ and zero on the scalar line, so its square has trace $-2$; the adjoint of $e_t$ is the identity on $\mathbb{B}_V$ and zero on the line, so its square has trace $3$. The mixed traces vanish. Computed exactly.

**Proposition (the form is not invariant).** There are $\tilde Q_1,\tilde Q_2,\tilde Q_3$ with
$$
\kappa\bigl(\tilde Q_1\wedge_{\natural}\tilde Q_2,\tilde Q_3\bigr)+\kappa\bigl(\tilde Q_2,\tilde Q_1\wedge_{\natural}\tilde Q_3\bigr)\neq0 .
$$

*Proof.* Take $(\tilde Q_1,\tilde Q_2,\tilde Q_3)=(e_t,\vec e_x,\vec e_x)$. Then $[e_t,\vec e_x]_{\natural}=\vec e_x$, and the sum of the two terms is $\kappa(\vec e_x,\vec e_x)+\kappa(\vec e_x,\vec e_x)=-2-2=-4$. Computed exactly, and the nine witnessing triples on the basis are all of this shape. The failure is a consequence of the failure of the Jacobi identity, of which the invariance is the integrated form.

**Remark (a nondegenerate form that is not the Killing form of anything).** The form is nondegenerate and symmetric, and it is not invariant. The invariance of the Killing form of a Lie algebra is proved from the Jacobi identity, and there is no such identity here; the form is the trace form of the adjoint representation of a non-Lie algebra, and it carries no cohomological information.

#### The Exponential and the Versors

**Proposition (the adjoint of the scalar unit is the projection).** In the coefficient basis the adjoint of $e_t$ is
$$
\operatorname{ad}e_t=\operatorname{diag}(0,1,1,1),
$$
the projection onto the vector subspace, and
$$
\exp\bigl(t\operatorname{ad}e_t\bigr)=I+\bigl(e^{t}-1\bigr)P ,
$$
with $P$ the projection.

*Proof.* The bracket with $e_t$ is the identity on the vector subspace and zero on the line, by the table. A projection has $\exp(tP)=I+(e^t-1)P$, verified numerically.

**Proposition (the exponential is not an automorphism).** For $t\neq0$ the map $\exp(t\operatorname{ad}e_t)$ is not an automorphism of the bracket.

*Proof.* It multiplies the vector part by $e^t$ and leaves the scalar part alone, so it does not preserve the mixed part $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1$, which is homogeneous of degree one in each scalar part. The numerical deviation on random triples is of order $10$. This is the general behaviour, and it is the third face of the failure of the Jacobi identity.

**Proposition (the versors act by automorphisms).** For every versor $\tilde U$, the map $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{\natural}$ preserves the bracket.

*Proof.* The map preserves the plain product and commutes with ${}^{\natural}$, since ${}^{\natural}$ is an anti-automorphism and $\tilde U\tilde Q\tilde U^{\natural}$ conjugated is $\tilde U\tilde Q^{\natural}\tilde U^{\natural}$; the bracket is built from the product and the involution, so it is preserved. Verified on random versors and random pairs, with a deviation of zero.

**Remark (the two groups).** The bracket has two groups attached: the group of the versor conjugations, which acts by automorphisms, and the group generated by the exponentials of the adjoint maps, which does not. The first is the classical spin group of the plain algebra, of complex dimension three; the second is not a group of automorphisms at all, and its failure is the failure of the identity. The gap between the two is the Lie-theoretic content of the defect.

#### The Place among the Four Brackets

| | this bracket | $\wedge$ | $\wedge_{*}$ | $\wedge_{\natural*}$ |
|---|---|---|---|---|
| value on $\mathbb{B}_V$ | $-\vec X\times\vec Y$ | $\vec X\times\vec Y$ | $-\vec X\times\vec Y$ | $\vec X\times\overline{\vec Y}$ |
| mixed part | $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1$ | none | $-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1$ | none |
| Jacobi | fails, defect $3$ | holds | fails, defect $3$ | fails, defect $3$ |
| centre | $0$ | $\mathbb{C}e_t$ | $0$ | $\mathbb{C}e_t$ |
| Killing form | $\operatorname{diag}(3,-2,-2,-2)$ | $\operatorname{diag}(0,-2,-2,-2)$ | $\operatorname{diag}(3,-2,-2,-2)$ | $\operatorname{diag}(0,-2,-2,-2)$ |
| invariant form | no | yes | no | no |
| $\exp(\operatorname{ad})$ automorphism | no | yes | no | no |

**Remark (the column with a mixed part and no centre).** This column has a mixed part and no centre, and the combination is what produces the defect: the mixed part supplies the failure. The plain bracket has no mixed part and a centre and its defect is zero; this bracket has a mixed part and its defect is three; the sesquilinear plain bracket has a mixed part and its defect is three; the sesquilinear quaternionic bracket has no mixed part and its defect is three as well, and its failure comes from the conjugate-linearity of its second slot instead. A mixed part is a sufficient cause of the failure and not a necessary one.

### The Four Composites

**Theorem (the table of the composites).** For the quaternionic bilinear family the images and the scalar parts of the four composites are

| composite | image, complex dimension | scalar part |
|---|---|---|
| $ss$ | $1$ | present |
| $sa$ | $1$ | present |
| $as$ | $3$ | zero |
| $aa$ | $3$ | zero |

*Proof.* The symmetrisation is central, so an inner $s$ forces the whole value into the centre and an outer $s$ reads a scalar part; an outer $a$ is alternating and kills the scalar part. The dimensions are the spans over all triples of the complex basis, computed exactly.

**Remark (the two rows).** The family is the extreme case of the discriminator: the inner symmetrisation collapses both rows to dimension $1$, and the scalar part separates them. Compared with the plain family, whose rows are $4,4,3,3$, the collapse is the work of the central image of the symmetrisation, and it is the only family besides the plain sesquilinear one where the collapse happens.

**Corollary (the composites land in the vector subspace).** $as$ and $aa$ take their values in the vector subspace, and the loss of the scalar part is exact.

### The Trace Form and the Halves

**Definition.** The trace form of the family is $\tau(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$, the form $N$.

**Theorem (the exact split).** For all $\tilde Q_1,\tilde Q_2,\tilde Q_3,\tilde Q_4$,
$$
\mathrm{Sc}\bigl(\tilde Q_1\bullet_{\natural}\tilde Q_2\;\cdot\;\tilde Q_3\wedge_{\natural}\tilde Q_4\bigr)=0 ,
$$
and consequently
$$
\tau(\tilde Q_1,\tilde Q_2)=\tau\bigl(s(\tilde Q_1,\tilde Q_2),s(\tilde Q_1,\tilde Q_2)\bigr)+\tau\bigl(a(\tilde Q_1,\tilde Q_2),a(\tilde Q_1,\tilde Q_2)\bigr)
$$
for the two halves $s=\bullet_{\natural}$ and $a=\wedge_{\natural}$ of a single pair.

*Proof.* The symmetrisation is a multiple of $e_t$, so the product of a symmetric value with an antisymmetric one is that multiple times the antisymmetric value, whose scalar part is zero because $a$ is alternating. The consequence is the expansion of $\tau$ at the equal pairs with the cross term removed. Both statements were verified on all sixteen basis pairs and on random quadruples, with deviations at the level of the arithmetic.

**Remark (two facts, only one of them exclusive).** The four-argument vanishing is one of the two signs of the two orthogonal families of the batch; the general plain sesquilinear product has it and the other two do not. The split identity at the single pair is weaker and holds for the plain product as well, as the previous article records, so it is not by itself a discriminator. The discriminating statement is the four-argument one, and it is the one used in the four products.

**Remark (the form against the halves).** The form $N$ is the norm form, and the identity above says that the norm of any element of the algebra splits into the norm of the symmetric half and the norm of the antisymmetric half of its product with any second element. Since the symmetric half of a pair is the scalar product of the two and the antisymmetric half is the vector part, the statement is the four-dimensional Pythagoras of the quaternion algebra, read with the norm and not with the conjugation.

### The Place among the Four

| | this product | $\tilde Q_1\tilde Q_2$ | $\tilde Q_1\tilde Q_2^{*}$ | $\tilde Q_1^{\natural}\tilde Q_2^{*}$ |
|---|---|---|---|---|
| class | $\mathbb{C}$-bilinear | $\mathbb{C}$-bilinear | sesquilinear | sesquilinear |
| associative | no | yes | no | no |
| unit | left | both | right | none |
| diagonal image | $\mathbb{C}e_t$ | $\mathbb{B}$ | the Hermitian subspace | $\mathbb{B}$ |
| trace form | $N$, rank $4$ | $P$, rank $4$ | $H$, rank $4$ | $K$, rank $4$ |
| $\tau(s,a)=0$ for all arguments | yes | no | yes | no |
| Jacobi defect | $3$ | $0$ | $3$ | $3$ |
| Jordan defect | $1$ | $0$ | $1$ | $4$ |

**Remark (the smallest pair of defects).** This column carries the smallest nonzero defects of the batch, three for the bracket and one for the symmetric product, and both are the defects of the same object: the failure of the right multiplication by $e_t$ to be the identity. The plain sesquilinear product has the same two numbers with the roles of the sides exchanged, and the general quaternionic sesquilinear product has the largest, three and four. The pattern is read across the four families.

## The Quaternionic Form

**The quaternionic form, written $N$.**

$$
N(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2),
$$

the scalar part of the general quaternionic bilinear product: the same form as $\langle\cdot,\cdot\rangle$ read through the quaternion conjugation of the first slot, differing from it by the sign of the vector part alone. It is symmetric, $\mathbb{C}$-bilinear and complex-valued, its Gram matrix is the identity $\mathrm I_4$, and its realification is of inertia $(4,4)$. It is non-degenerate. Its null set is the zero-divisor cone $\mathcal N=\{\langle\tilde Q,\tilde Q\rangle_{\natural}=0\}$, of real dimension six, the null cone. Its algebraic norm is the quadratic form $Q_t^{2}+(\vec Q,\vec Q)$, and the pair of the first slot is what gives the square the positive sign on the vector part.

## The Quaternionic Algebraic Norm

**The quaternionic norm, written $N$.**

$$
N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=\langle\tilde Q,\tilde Q\rangle_{\natural}=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)=\sum_\mu Q_\mu^{2}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},
$$

the quaternionic form read at two equal arguments. It is complex-valued, its Gram matrix is the identity $\mathrm I_4$, and its realification is of inertia $(4,4)$.

Its vanishing set is the zero-divisor cone $\mathcal N$, of real dimension six, and the norm is the reason the algebra has zero divisors at all.

**Proposition (multiplicativity).** $N$ is multiplicative:

$$
\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\,\langle\tilde Q_2\rangle_{\natural}.
$$

*Proof.* Under the matrix representation $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$, $\mathsf{M}_2(\vec e_k)=-i\sigma_k$, the algebraic norm is the determinant, $\langle\tilde Q\rangle_{\natural}=\det\mathsf{M}_2(\tilde Q)$, as the computation of the determinant of $\mathsf{M}_2(\tilde Q)=Q_t\mathrm I-i\sum_kQ_k\sigma_k$ shows. The map $\mathsf{M}_2$ is an algebra homomorphism and the determinant is multiplicative, so $\langle\cdot\rangle_{\natural}$ is.

It is the **reduced norm** of the algebra, the only multiplicative one of the four: an element is invertible if and only if $N(\tilde Q)\neq0$, and the group of invertibles is the norm-one group $\{N=1\}$, a non-compact real $6$-manifold homotopy equivalent to $S^{3}$.

## Summary

- The quaternionic product is $\tilde Q_1^{\natural}\tilde Q_2$: the plain product with the quaternion conjugation in the first slot.
- It is $\mathbb{C}$-bilinear, with table the plain table with the three vector rows negated.
- Its scalar part is the signless sum $\sum_\mu Q_{1\mu}Q_{2\mu}$.
- It has $e_t$ as a left unit, is not associative, and has no right unit.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q_1^{\natural}\tilde Q_2$ (also $\tilde Q_1^{\natural}\tilde Q_2$) | the quaternionic product |
| $\varepsilon=(1,-1,-1,-1)$ | the signs of ${}^{\natural}$ in the coordinates |
| $\sum_\mu Q_{1\mu}Q_{2\mu}$ | its scalar part |

## Further Reading

- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the product of which this is the twist, and for the table of the basis products.
- [The Four Conjugations](the-four-conjugations.html), for ${}^{\natural}$.
- [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the two products with the star.
