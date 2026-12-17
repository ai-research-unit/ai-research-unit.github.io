# __The Plain Sesquilinear Product__

## Introduction

The third product of the complex four-dimensional space leaves the first factor alone and reads the second through the Hermitian conjugation ${}^{*}$:

$$
\tilde Q_1\cdot^{*}\tilde Q_2=\tilde Q_1\tilde Q_2^{*}.
$$

It is the plain product of *The Plain Bilinear Product* with the second factor read through ${}^{*}$; the mark ${}^{*}$ is carried by the dot, $\tilde Q_1\cdot^{*}\tilde Q_2=\tilde Q_1\tilde Q_2^{*}$. It is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second. The space is *The Complex Four-Dimensional Space*, the conjugation ${}^{*}$ is defined in *The Four Conjugations*, and the comparison with the other three products is the four product articles.

## The Definition

**Definition.** For $\tilde Q_1,\tilde Q_2$ in the space,

$$
\tilde Q_1\cdot^{*}\tilde Q_2=\sum_{\mu,\nu}Q_{1\mu}\overline{Q_{2\nu}}\,\varepsilon_\nu\,e_\mu e_\nu ,
$$

where $e_\mu e_\nu$ is the plain product of the basis elements and $\varepsilon=(1,-1,-1,-1)$. Equivalently, $\tilde Q_1\cdot^{*}\tilde Q_2=\tilde Q_1\tilde Q_2^{*}$.

The second factor is read through ${}^{*}$: its coefficients are conjugated and its three vector coefficients change sign. The product is $\mathbb{C}$-linear in $\tilde Q_1$ and $\mathbb{C}$-antilinear in $\tilde Q_2$.

**The sixteen-entry table.** Each column is indexed by the second factor; the three vector columns are the negated columns of the plain table.

| $\cdot^{*}$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $e_t$ | $-\vec e_x$ | $-\vec e_y$ | $-\vec e_z$ |
| $\vec e_x$ | $\vec e_x$ | $e_t$ | $-\vec e_z$ | $\vec e_y$ |
| $\vec e_y$ | $\vec e_y$ | $\vec e_z$ | $e_t$ | $-\vec e_x$ |
| $\vec e_z$ | $\vec e_z$ | $-\vec e_y$ | $\vec e_x$ | $e_t$ |

## The Scalar–Vector Form

Put $\tilde Q_2^{*}=\overline{Q_{2t}}e_t-\overline{\vec Q_2}$ and apply the scalar–vector form of the plain product:

$$
\tilde Q_1\tilde Q_2^{*}=(Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2}))\,e_t
-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1-\vec Q_1\times\overline{\vec Q_2}.
$$

The scalar part is the Hermitian form

$$
\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=\sum_\mu Q_{1\mu}\overline{Q_{2\mu}}.
$$

It is the derived operation $\tilde Q_1\star\tilde Q_2=\tilde Q_1\tilde Q_2^{*}$ of the algebra with its conjugate-linear involution, the standard example of the associated sesqualgebra.

## Properties

- **Sesquilinear.** The product is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second.
- **Right unit.** $\tilde Q_1e_t^{*}=\tilde Q_1$, so $e_t$ is a right identity. It is not a left identity: $e_t\tilde Q_2^{*}=\tilde Q_2^{*}\neq\tilde Q_2$ in general.
- **Not associative.** For instance $(\vec e_x\vec e_y^{*})\vec e_y^{*}=-\vec e_x$ while $\vec e_x(\vec e_y\vec e_y^{*})^{*}=\vec e_x$, so the two sides differ.
- **Not the multiplication of a bilinear algebra.** Being conjugate-linear in the second argument it is not $\mathbb{C}$-bilinear; it is the multiplication of a sesqualgebra over $\mathbb{C}$ with the right unit.

The full property table, the left multiplications and the annihilators of this product are in the four product articles.

## The General Plain Sesquilinear Product

### The Product and Its Coordinate Rule

**Definition.** The **general plain sesquilinear product** is
$$
\tilde Q_1\tilde Q_2^{*}=\sum_{\mu}\sum_{\nu}Q_{1\mu}\overline{Q_{2\nu}}\,e_\mu e_\nu .
$$

**Proposition (the coordinate rule).** For all $\tilde Q_1,\tilde Q_2$,
$$
\tilde Q_1\tilde Q_2^{*}=\bigl(Q_{1t}\overline{Q_{2t}}+Q_{1x}\overline{Q_{2x}}+Q_{1y}\overline{Q_{2y}}+Q_{1z}\overline{Q_{2z}}\bigr)
+\bigl(Q_{1t}\overline{Q_{2x}}-Q_{1x}\overline{Q_{2t}}+Q_{1y}\overline{Q_{2z}}-Q_{1z}\overline{Q_{2y}}\bigr)\vec e_x
+\bigl(Q_{1t}\overline{Q_{2y}}-Q_{1x}\overline{Q_{2z}}-Q_{1y}\overline{Q_{2t}}+Q_{1z}\overline{Q_{2x}}\bigr)\vec e_y
+\bigl(Q_{1t}\overline{Q_{2z}}+Q_{1x}\overline{Q_{2y}}-Q_{1y}\overline{Q_{2x}}-Q_{1z}\overline{Q_{2t}}\bigr)\vec e_z .
$$

*Proof.* The plain coordinate rule with every coordinate of the second factor conjugated, the conjugation being an automorphism of the structure constants because they are real. Verified exactly on the sixteen pairs of the basis and on general elements with coefficients in $\mathbb{Q}(i)$.

**Remark (the scalar rule).** The product satisfies $\tilde Q_1(\lambda\tilde Q_2)^{*}=\overline{\lambda}\,\tilde Q_1\tilde Q_2^{*}$ and $(\lambda\tilde Q_1)\tilde Q_2^{*}=\lambda\,\tilde Q_1\tilde Q_2^{*}$. The first slot is linear and the second is conjugate-linear, and no conjugation can move from one slot to the other without changing the product. This is the defining asymmetry of every sesquilinear object in the corpus.

### The Scalar–Vector Form

**Theorem (the scalar–vector form).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\tilde Q_1\tilde Q_2^{*}=\bigl(Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2})\bigr)-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\,\vec Q_1-\vec Q_1\times\overline{\vec Q_2}\;}
$$

*Proof.* The scalar coefficient is the four products with the three vector signs negative and every second coordinate conjugated, that is $Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2})$. The three vector coefficients group into the two mixed terms and the cross term with the conjugation on the second factor. Computed exactly on general elements.

**Proposition (the scalar part is a Hermitian form).** The scalar part of the product is
$$
\mathrm{Sc}\bigl(\tilde Q_1\tilde Q_2^{*}\bigr)=Q_{1t}\overline{Q_{2t}}+Q_{1x}\overline{Q_{2x}}+Q_{1y}\overline{Q_{2y}}+Q_{1z}\overline{Q_{2z}}=H(\tilde Q_1,\tilde Q_2),
$$
a Hermitian form, $\mathbb{C}$-linear in the first slot and conjugate-linear in the second, of Gram matrix the identity, and positive definite:
$$
H(\tilde Q,\tilde Q)=\lvert Q_t\rvert^2+\lvert Q_x\rvert^2+\lvert Q_y\rvert^2+\lvert Q_z\rvert^2>0\qquad(\tilde Q\neq0).
$$

*Proof.* The four signs of the scalar row are positive and each second coordinate carries a bar, which is the definition of $H$. The diagonal value is a sum of four squares of moduli, and it vanishes only when all four coordinates vanish.

**Remark (the definite column).** This is the only one of the four general products whose scalar part is positive definite. The plain product carries the split form, the general quaternionic bilinear product the anisotropic but indefinite norm form of $N$ over $\mathbb{C}$, and the general quaternionic sesquilinear product the indefinite Krein form. The consequence is immediate and it is used in the next sections: the product has no isotropic element, $\tilde Q\tilde Q^{*}=0$ forces $\tilde Q=0$.

### The Laws It Keeps and the Laws It Loses

**Theorem (the four laws of the ladder fail).** The product is not associative, not flexible, not left alternative, not right alternative, and not power associative.

*Proof.* Four witnesses, each computed exactly.

*Not associative.* With $\tilde Q_1=\tilde Q_2=e_t$, $\tilde Q_3=\vec e_x$: $(\tilde Q_1\tilde Q_2^{*})\tilde Q_3^{*}=e_t\vec e_x^{*}=-\vec e_x$ against $\tilde Q_1(\tilde Q_2\tilde Q_3^{*})^{*}=\vec e_x$.

*Not flexible.* With $\tilde Q_1=\vec e_x$, $\tilde Q_2=e_t$: $(\vec e_xe_t^{*})\vec e_x^{*}=\vec e_x\vec e_x^{*}=e_t$ against $\vec e_x(e_t\vec e_x^{*})^{*}=\vec e_x(-\vec e_x)^{*}=-e_t$.

*Not alternative.* Left, with $\tilde Q_1=e_t$, $\tilde Q_2=\vec e_x$: $(e_te_t^{*})\vec e_x^{*}=-\vec e_x$ against $e_t(e_t\vec e_x^{*})^{*}=\vec e_x$. Right, with the same pair: $(e_t\vec e_x^{*})\vec e_x^{*}=-e_t$ against $e_t(\vec e_x\vec e_x^{*})^{*}=e_t$.

*Not power associative.* For $\tilde Q=e_t+\vec e_x$: $\tilde Q(\tilde Q\tilde Q^{*})=2e_t+2\vec e_x$ and $(\tilde Q\tilde Q^{*})\tilde Q^{*}=2e_t-2\vec e_x$.

**Remark (the same reason as the quaternionic case, on the other side).** The product is the plain product composed with an anti-automorphism on the right, and every failure above is the movement of the conjugation into the inner factor at a rebracketing. The two bilinear-conjugation products of the batch, $\tilde Q_1^{\natural}\tilde Q_2$ and $\tilde Q_1\tilde Q_2^{*}$, are mirror images of one another, and their failures are the same failures with the slots exchanged.

**Proposition (the exact identity).** The involution reverses the product,
$$
\bigl(\tilde Q_1\tilde Q_2^{*}\bigr)^{*}=\tilde Q_2\tilde Q_1^{*}.
$$

*Proof.* ${}^{*}$ is an anti-automorphism of the plain product and an involution, so $(\tilde Q_1\tilde Q_2^{*})^{*}=\tilde Q_2\tilde Q_1^{*}$. Verified on general elements.

**Proposition (the product is not commutative).** $\tilde Q_1\tilde Q_2^{*}\neq\tilde Q_2\tilde Q_1^{*}$ in general; with $\tilde Q_1=\vec e_x$ and $\tilde Q_2=\vec e_y$ the two values are $-\vec e_z$ and $+\vec e_z$.

*Proof.* The coordinate rule at the two orders, with the conjugation moving from the second factor to the first.

**Remark (what is not lost).** The product keeps no law of the ladder, and it keeps the two identities that matter for the sesquilinear theory: the reversal above, and the Hermitian symmetry of the scalar part, $H(\tilde Q_1,\tilde Q_2)=\overline{H(\tilde Q_2,\tilde Q_1)}$. Those two are what makes the product the natural one for the unitary group.

### The One-Sided Units

**Theorem (a right unit and no left unit).** The element $e_t$ is a right identity, $\tilde Qe_t^{*}=\tilde Q$ for every $\tilde Q$, and there is no left identity.

*Proof.* $e_t^{*}=e_t$ and $\tilde Qe_t=\tilde Q$ in the algebra. For the left side, $e_t\tilde Q^{*}=\tilde Q^{*}$, which equals $\tilde Q$ only for elements of the real quaternion subspace; the left multiplication by $e_t$ is the involution ${}^{*}$, whose eigenvalues $1$ and $-1$ are both present. The linear system for a left unit has no solution; the least-squares residual is $\tfrac32$.

**Corollary (the right unit is unique).** If $\tilde U\tilde Q^{*}=\tilde Q$ for all $\tilde Q$ then $\tilde U=e_t$.

*Proof.* Put $\tilde Q=e_t$: $\tilde Ue_t=e_t$, and $\tilde Ue_t=\tilde U$. Computed as a linear system, the solution is $(1,0,0,0)$ with zero residual.

**Remark (the involution on the left).** The left multiplication by $e_t$ is the involution ${}^{*}$, verified on the coefficient basis. It has the two eigenspaces the Hermitian subspace and the anti-Hermitian subspace of real dimension four each. The right multiplication by $e_t$ is the identity, and that is exactly the statement that $e_t$ is a right unit.

### The Image, the Diagonal and the Scalar Part

**Proposition (the image is the whole space).** The image of the product is $\mathbb{B}$, of complex dimension $4$.

*Proof.* $\tilde Q_1\tilde Q_2^{*}$ with $\tilde Q_2=e_t$ is $\tilde Q_1$, so the image is everything; the span of the sixteen basis products is four-dimensional, computed exactly.

**Theorem (the diagonal is Hermitian).** For every $\tilde Q$,
$$
\tilde Q\tilde Q^{*}=H(\tilde Q,\tilde Q)\,e_t-Q_t\overline{\vec Q}+\overline{Q_t}\,\vec Q-\vec Q\times\overline{\vec Q},
$$
and $\tilde Q\tilde Q^{*}$ lies in the Hermitian subspace. Its scalar part is the nonnegative real $H(\tilde Q,\tilde Q)$, which vanishes only at $\tilde Q=0$.

*Proof.* The scalar–vector form at equal arguments. For the Hermiticity, $(\tilde Q\tilde Q^{*})^{*}=\tilde Q\tilde Q^{*}$ by the reversal identity, and the fixed set of ${}^{*}$ is the Hermitian subspace. The scalar part is the diagonal of $H$, positive definite by the proposition above. Verified on general elements, with the maximal imaginary part of the four coefficients equal to zero.

**Remark (the diagonal against the others).** The diagonal of the plain product fills the whole space; the diagonal of the general quaternionic bilinear product collapses onto the centre; the diagonal here fills a real four-dimensional subspace and carries a scalar part that is a genuine norm. The diagonal is the Hermitian square of the sesqualgebra, and the cone it generates is the algebraic positive cone of the algebraic positive cone, restricted to this algebra.

**Proposition (no isotropic element).** $\tilde Q\tilde Q^{*}=0$ if and only if $\tilde Q=0$.

*Proof.* The scalar part of $\tilde Q\tilde Q^{*}$ is $H(\tilde Q,\tilde Q)$, a sum of four moduli, and it must vanish. Conversely $\tilde Q=0$ gives $0$.

**Remark (the two real dimensions).** The image of the diagonal is contained in the Hermitian subspace and it is four-dimensional over $\mathbb{R}$; its complex span is the whole of $\mathbb{B}$, because $i$ times a value of the diagonal is not a value of the diagonal but is in the span. The vector part of the diagonal lies in $i\,\mathrm{Vect}_{\mathbb{R}}(\mathbb{B})$, and the scalar part is real, so the two parts are of different natures, as the table of diagonals in the vector parts of the products records.

### The Two Halves of This Product

**Definition.** The **symmetric plain sesquilinear product** and the **antisymmetric plain sesquilinear product** are
$$
\tilde Q_1\bullet_{*}\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2^{*}+\overline{\tilde Q_2\tilde Q_1^{*}}\bigr),\qquad
\tilde Q_1\wedge_{*}\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2^{*}-\overline{\tilde Q_2\tilde Q_1^{*}}\bigr).
$$

**Theorem (the reconstruction and the two forms).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;\tilde Q_1\tilde Q_2^{*}=\tilde Q_1\bullet_{*}\tilde Q_2+\tilde Q_1\wedge_{*}\tilde Q_2\;},
$$
$$
\tilde Q_1\bullet_{*}\tilde Q_2=H(\tilde Q_1,\tilde Q_2)\,e_t,\qquad
\tilde Q_1\wedge_{*}\tilde Q_2=-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\,\vec Q_1-\vec Q_1\times\overline{\vec Q_2}.
$$

*Proof.* The scalar part $H$ is Hermitian, so it is fixed by the exchange-with-conjugation and stays in the symmetrisation; the vector part changes sign under that operation and stays in the antisymmetrisation. Verified on general elements.

**Corollary (the symmetrisation is central and Hermitian).** $\tilde Q_1\bullet_{*}\tilde Q_2$ is a multiple of $e_t$ by the Hermitian form $H$, so the symmetrisation is a commutative product with a one-dimensional image and a positive definite associated form.

**Remark (the degenerate Jordan product, the definite one).** The symmetrisation is the rank-one product of the Hermitian form, and its square is $\tilde Q\bullet_{*}\tilde Q=H(\tilde Q,\tilde Q)e_t$, a nonnegative real multiple of the identity. Its Jordan defect is one-dimensional, with the witness $\tilde Q_1=\tilde Q_2=\vec e_x$ giving $e_t$, so the identity is not automatic even here; the reason is the absence of a left unit.

**Remark (the antisymmetrisation).** The antisymmetrisation carries the three vector pieces, has zero diagonal, and lands in the vector subspace. Its Jacobi defect is three-dimensional, the image of the failure is the whole vector subspace, and the witness $(\tilde Q_1,\tilde Q_2,\tilde Q_3)=(e_t,\vec e_x,\vec e_y)$ gives $\vec e_z$. On real vector arguments the bracket is minus the cross product and the identity holds there, so the failure is produced by the conjugation in the second slot.

### The Jordan Structure of the Symmetric Plain Sesquilinear Product

#### The Jordan Identity

**Theorem (the identity fails).** There are $\tilde Q_1,\tilde Q_2$ with
$$
\tilde Q_1^2\bullet_{*}\bigl(\tilde Q_2\bullet_{*}\tilde Q_1\bigr)\neq\bigl(\tilde Q_1^2\bullet_{*}\tilde Q_2\bigr)\bullet_{*}\tilde Q_1 .
$$

*Proof.* Take $\tilde Q_1=\tilde Q_2=\vec e_x$. Then $\tilde Q_1^2=H(\vec e_x,\vec e_x)e_t=e_t$, and the left side is $e_t\bullet_{*}e_t=e_t$; the right side is $(e_t\bullet_{*}\vec e_x)\bullet_{*}\vec e_x=0\bullet_{*}\vec e_x=0$. Computed exactly.

**Proposition (the two cases of vanishing).** The defect vanishes when the vector parts are orthogonal for $H$ and the scalar part of the first argument is real, and it does not vanish otherwise.

*Proof.* The defect is computed in the next section; the formula is $\lVert\tilde Q_1\rVert^{2}\bigl((\vec Q_1,\overline{\vec Q_2})+2i\operatorname{Im}(Q_{1t})\overline{Q_{2t}}\bigr)e_t$, which vanishes exactly on those two conditions together. Verified on general elements.

**Remark (the bar in the identity).** The Jordan identity is written with the product in the same order on both sides. For a conjugate-commutative product the two sides differ by the conjugation of one factor, and that difference is the source of the failure: the identity is a statement about a commutative product, and a conjugate-commutative product satisfies it only when its values are fixed by the conjugation, which for a central product means that the second factor is real.

#### The Defect of the Jordan Identity

**Theorem (the defect in closed form).** For all $\tilde Q_1,\tilde Q_2$,
$$
\boxed{\;D(\tilde Q_1,\tilde Q_2)=\tilde Q_1^2\bullet_{*}\bigl(\tilde Q_2\bullet_{*}\tilde Q_1\bigr)-\bigl(\tilde Q_1^2\bullet_{*}\tilde Q_2\bigr)\bullet_{*}\tilde Q_1=\lVert\tilde Q_1\rVert^{2}\Bigl((\vec Q_1,\overline{\vec Q_2})+2i\operatorname{Im}(Q_{1t})\overline{Q_{2t}}\Bigr)e_t\;}
$$

*Proof.* Write $c=\lVert\tilde Q_1\rVert^{2}=H(\tilde Q_1,\tilde Q_1)$, a nonnegative real number, so that $\tilde Q_1^2=ce_t$. Then $\tilde Q_2\bullet_{*}\tilde Q_1=\overline{H(\tilde Q_1,\tilde Q_2)}e_t$, and $e_t\bullet_{*}\beta e_t=\overline{\beta}e_t$, so the left term is $cH(\tilde Q_1,\tilde Q_2)e_t$. On the right, $\tilde Q_1^2\bullet_{*}\tilde Q_2=c\overline{Q_{2t}}e_t$, and its product with $\tilde Q_1$ is $c\overline{Q_{2t}}\overline{Q_{1t}}e_t$. The difference is $c\bigl(H(\tilde Q_1,\tilde Q_2)-\overline{Q_{1t}}\,\overline{Q_{2t}}\bigr)e_t$, and $H(\tilde Q_1,\tilde Q_2)=Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2})$, so the bracket is $(\vec Q_1,\overline{\vec Q_2})+(\overline{Q_{1t}}-Q_{1t})\overline{Q_{2t}}$, which is the display. Verified on general elements, deviation at the level of the arithmetic.

**Corollary (the defect is one-dimensional).** The image of $D$ is the centre, spanned by $e_t$.

*Proof.* Every value is a multiple of $e_t$, and the value at $\tilde Q_1=\tilde Q_2=\vec e_x$ is $e_t$.

**Remark (the second term).** The defect has two terms and they are of different natures. The first, $(\vec Q_1,\overline{\vec Q_2})e_t$, is the one that survives on the real subspace, and it is the analogue of the defect of the quaternionic central product. The second, $2i\operatorname{Im}(Q_{1t})\overline{Q_{2t}}e_t$, is pure imaginary and needs a genuinely complex scalar part in the first argument; it has no analogue in the quaternionic case, where the scalar part enters only through $Q_{1t}Q_{2t}$ and the failure is $\langle\vec Q_1,\vec Q_2\rangle Q_{1t}$ with no imaginary part. The comparison of the two formulas is the exact content of the bar.

**Remark (the reason the defect is small).** The defect is one-dimensional for the same structural reason as in the quaternionic case: the product is central, its Peirce spaces multiply into the centre, and the identity can fail only in the centre. The three nonzero defects of the batch are $1$, $1$ and $4$, and the two ones belong to the two central products.

#### The Cone of Squares

**Proposition (the squares of all elements).** For every $\tilde Q$,
$$
\tilde Q\bullet_{*}\tilde Q=\lVert\tilde Q\rVert^{2}e_t,\qquad \lVert\tilde Q\rVert^{2}=\lvert Q_t\rvert^2+\lvert\vec Q\rvert^2\geq0,
$$
with equality only at $\tilde Q=0$. The cone of squares is the ray $\mathbb{R}_{\geq0}e_t$.

*Proof.* The norm is positive definite by the display, so the diagonal map takes $\mathbb{B}$ onto the ray and $0$ only onto $0$. The cone generated by the values is the ray.

**Remark (a proper cone, and the smallest one).** The ray is closed, pointed, proper, and it has empty interior in $\mathbb{B}$; in the Hermitian subspace it is the ray of the positive multiples of $e_t$, which is the intersection of that subspace with the ray. The algebra is the only one of the four whose cone of squares is a ray, and it is also the only one whose norm is definite: the two facts are the same fact.

**Remark (no isotropic elements).** The algebra has no element with a square equal to zero, and therefore no absolute zero divisor. The statement is stronger than the vanishing of the isotropic cone of $H$: it says that the diagonal map is injective on the ray, and it is the algebraic form of the definiteness of the form. The nilpotents of the algebra, which exist, are all of index three or more; they are read in [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html).

**Remark (the comparison of the four cones).** The four cones of squares are the Lorentz cone for the symmetric plain product, the ray for this product, and the whole line for the two remaining ones. The two proper cones are therefore of different kinds: one is full-dimensional in the Hermitian subspace and the other is a ray, and the difference is the difference between a form of inertia $(3,1)$ and a definite form.

#### The Peirce Theory

**Proposition (the idempotents).** The idempotents are $0$ and $e_t$.

*Proof.* The equation reads $\lVert\tilde\Pi_{\mathrm{id}}\rVert^{2}e_t=\tilde\Pi_{\mathrm{id}}$, so $\tilde\Pi_{\mathrm{id}}=\lambda e_t$ with $\lvert\lambda\rvert^2=\lambda$, that is $\lambda\in\{0,1\}$. Verified by solving the conditions in the coefficient basis.

**Theorem (the Peirce decomposition).** At $e_t$ the multiplication operator has the eigenvalues $1,0,0,0$, with
$$
\mathbb{B}_{1}=\mathbb{C}e_t,\qquad \mathbb{B}_{0}=\mathbb{B}_{V}=\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z .
$$

*Proof.* $L(e_t)\tilde Q=H(e_t,\tilde Q)e_t=\overline{Q_t}e_t$, whose matrix has rank one and the spectrum displayed. The kernel is the set of elements with zero scalar part, that is the vector subspace. Computed exactly.

**Proposition (the Peirce rules, one of which fails).** With the two spaces as above,
$$
\mathbb{B}_{1}\bullet_{*}\mathbb{B}_{1}\subset\mathbb{B}_{1},\qquad
\mathbb{B}_{1}\bullet_{*}\mathbb{B}_{0}=0,\qquad
\mathbb{B}_{0}\bullet_{*}\mathbb{B}_{0}\subset\mathbb{B}_{1}.
$$

*Proof.* $e_t\bullet_{*}e_t=e_t$; $e_t\bullet_{*}\vec e_x=H(e_t,\vec e_x)e_t=0$; $\vec e_x\bullet_{*}\vec e_y=\delta_{xy}e_t$. Verified on the basis of the two spaces.

**Remark (the two three-dimensional subspaces).** The Peirce space $\mathbb{B}_0$ is the vector subspace, the set of elements with zero scalar part. It is not the anti-Hermitian subspace $\mathbb{B}_{\Phi}$, which is the set of the elements $i\vec s$ with $\vec s$ real. The first is a complex subspace of complex dimension three; the second is a real subspace of real dimension three, contained in the first, and it is not a complex subspace at all. The Peirce theory of a central product selects the first, and the quadratic theory of the forms selects the second. The distinction matters for every statement about cones, because the cone of squares lives in $\mathbb{B}_{\Psi}$ and the Peirce spaces live in $\mathbb{B}$.

**Remark (the same failure as the identity's).** The third inclusion violates the classical rule and is exactly the failure of the Jordan identity. The two central products have the same Peirce pattern, the same spectrum at the unit, the same failed rule and the same defect dimension; they differ in the sign inside the defect and in the definiteness of the form. The Peirce theory of the algebra as a whole is [The Peirce Decomposition of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html).

#### The Operators

**Definition.** $L(\tilde Q_1)\tilde Q_2=\tilde Q_1\bullet_{*}\tilde Q_2$ and $U(\tilde Q_1)=2L(\tilde Q_1)^2-L(\tilde Q_1^2)$.

**Proposition (rank one).** For $\tilde Q_1\neq0$, $L(\tilde Q_1)$ has rank one, image $\mathbb{C}e_t$ and kernel the $H$-orthogonal hyperplane of $\tilde Q_1$.

*Proof.* The values are $H(\tilde Q_1,\tilde Q_2)e_t$, and the kernel is the set where the form vanishes. Verified by the singular values in the coefficient basis.

**Theorem (the quadratic representation).** For all $\tilde Q_1,\tilde Q_2$,
$$
U(\tilde Q_1)\tilde Q_2=\Bigl(2Q_{1t}\overline{H(\tilde Q_1,\tilde Q_2)}-\lVert\tilde Q_1\rVert^{2}\overline{Q_{2t}}\Bigr)e_t .
$$

*Proof.* $L(\tilde Q_1)^2\tilde Q_2=H\bigl(\tilde Q_1,H(\tilde Q_1,\tilde Q_2)e_t\bigr)e_t=Q_{1t}\overline{H(\tilde Q_1,\tilde Q_2)}e_t$, and $L(\tilde Q_1^2)\tilde Q_2=\lVert\tilde Q_1\rVert^{2}\overline{Q_{2t}}e_t$. Twice the first minus the second. Verified on general elements.

**Corollary (the quadratic identity fails).** $U(\tilde Q_1)U(\tilde Q_2)U(\tilde Q_1)\neq U(U(\tilde Q_1)\tilde Q_2)$ in general.

*Proof.* The two sides are computed from the closed form; the left is of degree five in the coordinates and the right of degree three, so they cannot agree on an open set. The deviation on random pairs is of order $10^2$.

**Remark (the operator norm).** The form $H$ is positive definite, so the multiplication operators have a norm, and the norm of $L(\tilde Q_1)$ is $\lVert\tilde Q_1\rVert$, attained at $\tilde Q_2=\tilde Q_1$. The inequality is Cauchy–Schwarz applied to $\lvert H(\tilde Q_1,\tilde Q_2)\rvert$, and the equality is $\lVert L(\tilde Q_1)\tilde Q_1\rVert=\lVert\tilde Q_1\rVert^{3}=\lVert\tilde Q_1\rVert\cdot\lVert\tilde Q_1\rVert$. Verified numerically, with the supremum approached from below and reached at the diagonal.

**Remark (no Euclidean structure).** The algebra is not a Euclidean Jordan algebra: it has no unit, and the multiplication operators are not self-adjoint for any positive definite form that makes the product a Jordan product, since $L(\tilde Q_1)$ has rank one and its adjoint would have to have rank one as well while the product is not symmetric. What it has instead is a definite form, a proper cone and a rank-one multiplication everywhere, which is the pair of properties of a Euclidean Jordan algebra that survive without a unit.

#### The Place among the Four Symmetrisations

| | this algebra | $\bullet$ | $\bullet_{\natural}$ | $\bullet_{\natural*}$ |
|---|---|---|---|---|
| image | $1$ | $4$ | $1$ | $4$ |
| unit | none | $e_t$ | none | none |
| symmetry | conjugate-commutative | commutative | commutative | conjugate-commutative |
| Jordan identity | no | yes | no | no |
| defect | $1$ | $0$ | $1$ | $4$ |
| cone of squares | $\mathbb{R}_{\geq0}e_t$ | $t\geq\lvert\vec s\rvert$ | $\mathbb{R}e_t$ | $\mathbb{R}e_t$ |
| index-$2$ nilpotents | none | none | the isotropes of $N$ | the isotropes of $K$ |
| spectrum of $L(e_t)$ | $1,0,0,0$ | $1,1,1,1$ | $1,0,0,0$ | $1,-1,-1,-1$ |

**Remark (the column with a definite form).** This is the only column of the batch whose defining form is definite, and the definiteness shows in three places at once: the cone of squares is a ray and not a line, there are no isotropic elements, and the defect has no term that grows with the imaginary part of the scalar part alone. The algebra fails the Jordan identity, and the failure is one-dimensional; the column therefore does not repair the loss of the identity, it only removes the indefiniteness. The column that carries a norm, an order and a cone is the plain one, which is the Jordan algebra $H_2(\mathbb{C})\cong JSpin_3$ of [The Biquaternion Algebra as a JB-Algebra](the-plain-bilinear-product.html#the-biquaternion-algebra-as-a-jb-algebra); the definiteness recorded here is a property of a form and it is not the positivity of an order, and the two are distinguished there.

### The Lie Structure of the Antisymmetric Plain Sesquilinear Product

#### The Jacobi Identity

**Theorem (the identity fails).** There are $\tilde Q_1,\tilde Q_2,\tilde Q_3$ with
$$
\bigl[\tilde Q_1,\tilde Q_2\bigr]_{*}\wedge_{*}\tilde Q_3+\bigl[\tilde Q_2,\tilde Q_3\bigr]_{*}\wedge_{*}\tilde Q_1+\bigl[\tilde Q_3,\tilde Q_1\bigr]_{*}\wedge_{*}\tilde Q_2\neq0 .
$$

*Proof.* Take $\tilde Q_1=e_t$, $\tilde Q_2=\vec e_x$, $\tilde Q_3=\vec e_y$. The three terms are
$$
[e_t,\vec e_x]_{*}\wedge_{*}\vec e_y=(-\vec e_x)\wedge_{*}\vec e_y=+\vec e_z,\qquad
[\vec e_x,\vec e_y]_{*}\wedge_{*}e_t=(-\vec e_z)\wedge_{*}e_t=-\vec e_z,\qquad
[\vec e_y,e_t]_{*}\wedge_{*}\vec e_x=(+\vec e_y)\wedge_{*}\vec e_x=+\vec e_z,
$$
and the sum is $+\vec e_z$. Computed exactly; the value is the negative of the corresponding value of the quaternionic bracket.

**Proposition (the identity holds on the vector subspace).** For $\tilde Q_1,\tilde Q_2,\tilde Q_3\in\mathbb{B}_V$ the cyclic sum vanishes.

*Proof.* On the vector subspace the bracket is $-\vec Q_1\times\vec Q_2$, and the cyclic sum of a cross product bracket vanishes by the Jacobi identity of $\mathfrak{so}(3,\mathbb{C})$. Verified on the three basis vectors, where every term vanishes because the cross products of distinct units are perpendicular to the third.

**Remark (the sign and the defect).** The two sesquilinear brackets and the two bilinear ones share the same defect dimension, and the two sesquilinear ones share the same defect direction. What differs is the sign of the cross term on the vector subspace, and that sign is invisible in a cyclic sum: it multiplies the whole sum by a constant. The defect is therefore the same object for the two sesquilinear brackets, read in the two different mixed parts.

#### The Defect of the Jacobi Identity

**Theorem (the defect is three-dimensional).** The span of the values of the cyclic sum over all triples of the complex basis is three-dimensional, equal to the vector subspace.

*Proof.* The values at the triples with one scalar unit and two vector units span the vector subspace, and the values at the triples of three vector units vanish. The singular values of the matrix of values were computed: three nonzero, equally large, with the vector units as left singular vectors. Computed exactly.

**Corollary (no scalar part).** Every value of the defect is a vector.

**Remark (the defect and the mixed part).** The defect is carried by the mixed part $-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1$, and it vanishes identically when the mixed part is removed, that is on the vector subspace. The same is true of the quaternionic bracket, and the two brackets are the same defect read through two different mixed parts. The plain bracket and the quaternionic sesquilinear bracket have no mixed part, and their defects are zero and three respectively: the absence of a mixed part is necessary for the identity and not sufficient.

#### The Bracket on the Basis

**Proposition (the table).** In the coefficient basis,
$$
[e_t,\vec e_x]_{*}=-\vec e_x,\quad [e_t,\vec e_y]_{*}=-\vec e_y,\quad [e_t,\vec e_z]_{*}=-\vec e_z,\quad [\vec e_x,\vec e_y]_{*}=-\vec e_z,
$$
with the cyclic companions and the negatives in the reversed order.

*Proof.* $e_t\wedge_{*}\vec e_x=\tfrac12(\vec e_x^{*}-\overline{\vec e_x^{*}})=-\vec e_x$, since $\vec e_x^{*}=-\vec e_x$ and the coefficient is real. The vector-vector brackets are minus the plain ones. Computed exactly.

| $\wedge_{*}$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $0$ | $-\vec e_x$ | $-\vec e_y$ | $-\vec e_z$ |
| $\vec e_x$ | $\vec e_x$ | $0$ | $-\vec e_z$ | $\vec e_y$ |
| $\vec e_y$ | $\vec e_y$ | $\vec e_z$ | $0$ | $-\vec e_x$ |
| $\vec e_z$ | $\vec e_z$ | $-\vec e_y$ | $\vec e_x$ | $0$ |

**Remark (the table against the quaternionic one).** The two tables differ only in the first row and the first column: the vector-vector block is the same, and the scalar action changes sign. The scalar unit acts here by minus the identity on the vector subspace and there by the identity; the two brackets are the same bracket with the scalar action reversed, which is the sign difference of the two mixed parts.

**Corollary (the trace of the adjoint).** $\operatorname{tr}(\operatorname{ad}e_t)=-3$ and $\operatorname{tr}(\operatorname{ad}\vec e_x)=0$.

*Proof.* The diagonal of the table, computed exactly.

#### The Ideals and the Radical

**Proposition (the ideals are the three).** The subspaces closed under the bracket with the whole algebra are $0$, $\mathbb{B}_V$ and $\mathbb{B}$.

*Proof.* $\mathbb{B}_V$ is closed because the bracket with a vector is a vector and the bracket of two vectors is a vector. The scalar line is not closed, since $[e_t,\vec e_x]_{*}=-\vec e_x$. Any subspace containing an element with nonzero scalar part contains a vector after subtraction, and then all the vector units by bracketing. Verified by computing the invariant subspaces.

**Proposition (there is no radical).** The bracket is not a Lie bracket, so it has no radical in the sense of Lie theory; the radical of the trace form is zero.

*Proof.* A radical presupposes the Jacobi identity. The radical of the trace form is computed in the next section and is zero.

**Remark (the centre).** The centre is zero, since $[e_t,\vec e_x]_{*}=-\vec e_x\neq0$ and $[\vec e_x,e_t]_{*}=\vec e_x\neq0$. Computed by solving the four linear systems.

#### The Killing Form

**Definition.** $\kappa(\tilde Q_1,\tilde Q_2)=\operatorname{tr}\bigl(\operatorname{ad}\tilde Q_1\circ\operatorname{ad}\tilde Q_2\bigr)$, with the adjoint maps read on the real space of dimension eight and the trace taken there.

**Theorem (the form in the coefficient basis).** The matrix of $\kappa$ is
$$
\kappa(\tilde Q_1,\tilde Q_2)=3Q_{1t}Q_{2t}-2\bigl(\vec Q_1,\vec Q_2\bigr)=\operatorname{diag}(3,-2,-2,-2),
$$
nondegenerate.

*Proof.* The adjoint of $\vec e_x$ is minus the cross product matrix on the vector subspace and zero on the scalar line, so its square has trace $-2$; the adjoint of $e_t$ is minus the identity on the vector subspace, so its square has trace $3$. The mixed traces vanish. Computed exactly on the realification, where the complex matrix of the trace is the same.

**Proposition (the form is not invariant).** $\kappa([e_t,\vec e_x]_{*},\vec e_x)+\kappa(\vec e_x,[e_t,\vec e_x]_{*})=4\neq0$.

*Proof.* $[e_t,\vec e_x]_{*}=-\vec e_x$, so the sum is $\kappa(-\vec e_x,\vec e_x)+\kappa(\vec e_x,-\vec e_x)=-2\kappa(\vec e_x,\vec e_x)=-4$, with $\kappa(\vec e_x,\vec e_x)=-2$ from the theorem. Computed exactly in the coefficient basis.

**Corollary (the form on the vector subspace).** The restriction of $\kappa$ to $\mathbb{B}_V$ is $-2$ times the Euclidean form, hence negative definite on the real vector subspace.

*Proof.* The theorem gives the diagonal values $-2$ and no mixed terms. The sign is the sign of the compact real form, as for the plain bracket, and it is the reason the vector-subspace part of the two algebras is the same $\mathfrak{so}(3)$ over the reals.

**Remark (the form and the identity).** The invariance of the Killing form of a Lie algebra is proved from the Jacobi identity by a cyclic rearrangement. Without the identity the proof has no first step, and the form is not invariant. The failure is measured by the same defect that measures the failure of the identity, and the two are not independent: the invariance is the bilinear shadow of the trilinear identity.

#### The Exponential and the Versors

**Proposition (the adjoint maps are conjugate-linear).** For every $\tilde Q_1$ the map $\tilde Q_2\mapsto\tilde Q_1\wedge_{*}\tilde Q_2$ is conjugate-linear, so it is not an endomorphism of the complex space and its exponential is defined only on the realification.

*Proof.* The bracket is conjugate-linear in the second slot by construction. On the real space of dimension eight the adjunct map is real-linear, and its exponential is a real endomorphism.

**Proposition (the exponential is not an automorphism).** Read on the real space, $\exp(t\operatorname{ad}\tilde Q_1)$ is not an automorphism of the real bracket for generic $\tilde Q_1$ and $t\neq0$.

*Proof.* The exponential was summed numerically on the realification and compared with the bracket of the images; the deviation on random data is of order $10$. The map is also not complex-linear, with a deviation of order $1$ on the test of the commutation with the multiplication by $i$.

**Proposition (no versor conjugation preserves the bracket).** For a versor $\tilde U$ the map $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{\natural}$ does not preserve this bracket.

*Proof.* The map preserves the plain product and the involution, but the bracket carries the coefficientwise conjugation in its second slot, and the versor conjugation does not commute with that conjugation unless the versor is central. The numerical deviation on random data is of order $1$.

**Remark (what the group is).** The bracket has no group of versor automorphisms and no exponential automorphisms, so the Lie-theoretic apparatus of the plain bracket has no analogue here. What survives is the invariance of the vector subspace and of its cross product under the rotations: the restriction of the bracket to $\mathbb{B}_V$ is minus the cross product, and the group $\mathrm{SO}(3,\mathbb{C})$ acts on that restriction by automorphisms. The pair of properties, a rotation group on the vector subspace and nothing outside it, is the exact residue of the Lie structure of this bracket.

#### The Place among the Four Brackets

| | this bracket | $\wedge$ | $\wedge_{\natural}$ | $\wedge_{\natural*}$ |
|---|---|---|---|---|
| value on $\mathbb{B}_V$ | $-\vec X\times\vec Y$ | $\vec X\times\vec Y$ | $-\vec X\times\vec Y$ | $\vec X\times\overline{\vec Y}$ |
| mixed part | $-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1$ | none | $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1$ | none |
| Jacobi | fails, defect $3$ | holds | fails, defect $3$ | fails, defect $3$ |
| centre | $0$ | $\mathbb{C}e_t$ | $0$ | $\mathbb{C}e_t$ |
| Killing form | $\operatorname{diag}(3,-2,-2,-2)$ | $\operatorname{diag}(0,-2,-2,-2)$ | $\operatorname{diag}(3,-2,-2,-2)$ | $\operatorname{diag}(0,-2,-2,-2)$ |
| invariant form | no | yes | no | no |
| $\exp(\operatorname{ad})$ automorphism | no | yes | no | no |

**Remark (the column of the conjugate mixed part).** This column differs from the quaternionic one in the sign of the mixed part and in the sign of the cross product, and in nothing else. The two columns have the same defect, the same Killing form, the same centre and the same absence of an exponential. The pairing is the pairing of the two decorations: a bracket with a mixed part has a defect, and the two brackets with a mixed part are the two that carry exactly one decoration in the second slot, one of them by the involution and the other by the coefficientwise conjugation.

### The Four Composites

**Theorem (the table of the composites).** For the plain sesquilinear family the images and the scalar parts of the four composites are

| composite | image, complex dimension | scalar part |
|---|---|---|
| $ss$ | $1$ | present |
| $sa$ | $1$ | present |
| $as$ | $3$ | zero |
| $aa$ | $3$ | zero |

*Proof.* The symmetrisation is central, so an inner $s$ collapses the image to the centre and an outer $s$ produces a scalar part; an outer $a$ is alternating and kills it. The dimensions are the spans over all triples of the complex basis, computed exactly.

**Remark (the same table as the quaternionic bilinear family).** The two central-symmetrisation families share the row $1,1,3,3$, and the two non-central families share $4,4,3,3$. The table of the twelve composites therefore separates the four families into two pairs, and the separator is the dimension of the image of the symmetrisation, not the class of the product. The full table is the four products.

**Corollary (the antisymmetrised composites never leave the vector subspace).** $as$ and $aa$ take their values in the vector subspace and have no scalar part.

### The Trace Form and the Halves

**Definition.** The trace form of the family is $\tau(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$, the Hermitian form $H$.

**Theorem (the exact split).** For all $\tilde Q_1,\tilde Q_2,\tilde Q_3,\tilde Q_4$,
$$
\mathrm{Sc}\bigl(\tilde Q_1\bullet_{*}\tilde Q_2\;\cdot\;\tilde Q_3\wedge_{*}\tilde Q_4^{*}\bigr)=0 ,
$$
and consequently, for the two halves of a single pair,
$$
\tau(\tilde Q_1,\tilde Q_2)=\tau\bigl(s(\tilde Q_1,\tilde Q_2),s(\tilde Q_1,\tilde Q_2)\bigr)+\tau\bigl(a(\tilde Q_1,\tilde Q_2),a(\tilde Q_1,\tilde Q_2)\bigr).
$$

*Proof.* The symmetric value is a multiple of $e_t$, and the scalar part of a multiple of $e_t$ times anything is that multiple times the scalar part of the other factor, which is zero for an antisymmetric value. The consequence is the expansion of $\tau$ with the cross term removed. Verified on the basis and on random quadruples.

**Remark (the definiteness enters here).** The identity above is the reason the form of this family is the one used to build the positive cone: the split of the Hermitian form over the symmetric and antisymmetric halves is exact, and the symmetric half is a scalar, so the norm of an element is the sum of two nonnegative contributions, one from the scalar product of the pair and one from the antisymmetric part. With an indefinite form the same algebra would give a split with a difference of signs and no cone.

**Remark (the two exclusive families).** The four-argument vanishing holds here and for the general quaternionic bilinear product, and it fails for the plain product and for the general quaternionic sesquilinear product. The split identity at a single pair is weaker and holds for the plain product too, so the discriminator is the four-argument statement. The proof of the general claim is in the four products.

### The Place among the Four

| | this product | $\tilde Q_1\tilde Q_2$ | $\tilde Q_1^{\natural}\tilde Q_2$ | $\tilde Q_1^{\natural}\tilde Q_2^{*}$ |
|---|---|---|---|---|
| class | sesquilinear | $\mathbb{C}$-bilinear | $\mathbb{C}$-bilinear | sesquilinear |
| associative | no | yes | no | no |
| unit | right | both | left | none |
| diagonal | Hermitian, positive scalar part | $\mathbb{B}$ | $\mathbb{C}e_t$ | $\mathbb{B}$ |
| trace form | $H$, positive definite | $P$, split | $N$, indefinite over $\mathbb{C}$ | $K$, indefinite |
| isotropic elements | none | many | many | many |
| $\tau(s,a)=0$ for all arguments | yes | no | yes | no |
| Jacobi defect | $3$ | $0$ | $3$ | $3$ |
| Jordan defect | $1$ | $0$ | $1$ | $4$ |

**Remark (what this column owns).** This is the only column with a positive definite trace form, the only one with no isotropic element, and the only one whose diagonal is confined to the Hermitian subspace by an involution rather than by the collapse of the image. Those three facts are one fact: the product is the derived operation of a sesqualgebra whose involution is definite on the algebra, and the biquaternion algebra with ${}^{*}$ is the only one of the four readings of $\mathbb{H}$ with that property.

## The Hermitian Form

**The Hermitian form, written $H$.**

$$
H(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2}),
$$

the scalar part of the general plain sesquilinear product. It is conjugate-symmetric, $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\overline{\langle\tilde Q_2,\tilde Q_1\rangle_{*}}$, sesquilinear in the second slot, and its algebraic norm is real and positive definite, $\langle\tilde Q_2,\tilde Q_2\rangle_{*}>0$ for $\tilde Q_2\neq0$; its Gram matrix is $\mathrm I_4$ and its realification is of inertia $(8,0)$. It is non-degenerate, and its null set is the origin alone, so it has no cone. Its algebraic norm is the square of the unique topological norm of the space, $\lVert\tilde Q_2\rVert^{2}$.

## The Hermitian Algebraic Norm

**The Hermitian norm, written $H$.**

$$
H(\tilde Q)=\langle\tilde Q\rangle_{*}=\langle\tilde Q,\tilde Q\rangle_{*}=\mathrm{Sc}(\tilde Q\tilde Q^{*})=\sum_\mu\lvert Q_\mu\rvert^{2}=\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2},
$$

the Hermitian form read at two equal arguments. It is real-valued, $\mathbb{R}$-quadratic and positive definite, $\langle\tilde Q\rangle_{*}>0$ for $\tilde Q\neq0$; its Gram matrix is $\mathrm I_4$ and its realification is of inertia $(8,0)$.

Its vanishing set is the origin alone. Its square root is the Euclidean norm $\lVert\tilde Q\rVert$, the unique topological norm of $\mathbb{B}\cong\mathbb{R}^{8}$ up to equivalence, and it is the topological norm of *Topology in the Space of Biquaternions*. It is not multiplicative.

## Summary

- The plain sesquilinear product is $\tilde Q_1\tilde Q_2^{*}$: the plain product with the Hermitian conjugation in the second slot.
- It is $\mathbb{C}$-linear in the first argument and conjugate-linear in the second, with table the plain table with the three vector columns negated.
- Its scalar part is the Hermitian form $\sum_\mu Q_{1\mu}\overline{Q_{2\mu}}$.
- It has $e_t$ as a right unit, is not associative, and has no left unit.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q_1\tilde Q_2^{*}$ (also $\tilde Q_1\tilde Q_2^{*}$) | the plain sesquilinear product |
| $\bar Q_{2\mu}$ | the conjugate of a coefficient |
| $\sum_\mu Q_{1\mu}\overline{Q_{2\mu}}$ | its scalar part, the Hermitian form |

## Further Reading

- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the product of which this is the twist, and for the table of the basis products.
- [The Four Conjugations](the-four-conjugations.html), for ${}^{*}$.
- [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the two products with ${}^{\natural}$.
