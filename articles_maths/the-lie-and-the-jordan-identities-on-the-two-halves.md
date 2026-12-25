# __The Lie and the Jordan Identities on the Two Halves__

## Introduction

The reference product of the biquaternion algebra $\mathbb{B}$ is the plain product $\tilde Q_1\tilde Q_2$ of [The Plain Bilinear Product](the-plain-bilinear-product.html). It splits under the interchange of its two arguments into a symmetric half and an antisymmetric half,
$$
\tilde Q_1\bullet\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1\bigr),\qquad
\tilde Q_1\wedge\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1\bigr),
$$
and the two halves add back to the product, $\tilde Q_1\tilde Q_2=\tilde Q_1\bullet\tilde Q_2+\tilde Q_1\wedge\tilde Q_2$; the split and the exchange are *Introduction to the Products, Their Forms and Their Halves*, §*The Exchange and the Two Halves*. The words **symmetric** and **antisymmetric** describe the exchange alone: the symmetric half is fixed by it and the antisymmetric half is negated, and neither word asserts an identity. Two identities make the halves into the two standard structures of algebra. The **Jacobi identity** on the antisymmetric half makes it a **Lie bracket**, and the **Jordan identity** on the symmetric half makes it a **Jordan product**. The general theories are [Lie Algebras: A General Introduction](lie-algebras-a-general-introduction.html) and [Jordan Algebras](jordan-algebras.html); the two admissibility conditions, their independence and the passage from an associative algebra to its two halves are [The Symmetric and Antisymmetric Parts of an Algebra Product](the-symmetric-and-antisymmetric-parts-of-an-algebra-product.html), and the version of the construction for a product conjugate-linear in one slot is [The Symmetric and Antisymmetric Parts of a Sesqualgebra Product](the-symmetric-and-antisymmetric-parts-of-a-sesqualgebra-product.html). This article builds the two halves of the plain product, states the two axioms and their admissibility conditions, and reads them on the four products of the section.

**The results.**

- The plain product splits into the symmetric plain product $\tilde Q_1\bullet\tilde Q_2$ and the antisymmetric plain product $\tilde Q_1\wedge\tilde Q_2$, the Jordan half and the Lie half of the reference product. §*The Two Halves of the Plain Product*.
- A **Lie algebra** is a vector space with a bilinear, antisymmetric bracket satisfying the Jacobi identity, and a **Jordan algebra** is a vector space with a commutative bilinear product satisfying the Jordan identity. §*The Lie Algebra Axioms*, §*The Jordan Algebra Axioms*.
- The antisymmetric half of an associative algebra is a Lie bracket and the symmetric half is a Jordan product. The two conditions are independent: neither implies the other, neither implies associativity, and both together do not imply associativity. §*The Two Conditions Compared*.
- Of the four products of the biquaternion algebra only the plain product is associative, and only it is Lie-admissible and Jordan-admissible at once. The three products with a conjugation in a slot fail both identities, with Jacobi defects $3,3,3$ and Jordan defects $1,1,4$ in the order quaternionic bilinear, plain sesquilinear, quaternionic sesquilinear. §*The Four Products of the Biquaternion Algebra*.
- The two halves close on the two subspaces: the bracket closes on the anti-Hermitian subspace, which is the Lie algebra $\mathfrak{u}(2)$, and the symmetrisation closes on the Hermitian subspace, which is the Jordan algebra $H_2(\mathbb{C})$; neither half closes on the other subspace. §*The Two Subspaces and the Two Halves*.

The article is algebraic. The words *Lie* and *Jordan* name the two admissibility conditions and import no interpretation.

## The Two Halves of the Plain Product

**Definition (the two halves).** The plain product $\tilde Q_1\tilde Q_2$ is the reference product of $\mathbb{B}$. Its **symmetric plain product** and **antisymmetric plain product** are
$$
\tilde Q_1\bullet\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1\bigr),\qquad
\tilde Q_1\wedge\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1\bigr).
$$
The first is the **Jordan half** and the second the **Lie half** of the reference product, once the identities of §§*The Lie Algebra Axioms* and *The Jordan Algebra Axioms* are imposed; the definitions are *The Plain Bilinear Product*, §*The Two Halves of This Product*.

**Theorem (the reconstruction and the two coordinate rules).** For all $\tilde Q_1,\tilde Q_2\in\mathbb{B}$,
$$
\boxed{\;\tilde Q_1\tilde Q_2=\tilde Q_1\bullet\tilde Q_2+\tilde Q_1\wedge\tilde Q_2\;}
$$
with
$$
\tilde Q_1\bullet\tilde Q_2=\bigl(Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)\bigr)+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1,\qquad
\tilde Q_1\wedge\tilde Q_2=\vec Q_1\times\vec Q_2 .
$$
*Proof.* Adding and subtracting the two orders of the plain product, whose scalar parts and mixed terms agree and whose cross terms are opposite. Verified on general elements.

**Remark (what each half carries).** The symmetric half carries the scalar–scalar product, the vector inner product and the two mixed terms, and it is commutative and unital with $e_t$ on both sides. The antisymmetric half carries the cross term alone, it is alternating, it has zero diagonal, it has no unit, and it lands in the vector subspace. The two halves of the other three products are defined by the same exchange, applied with the conjugation of a slot where there is one; their properties and their comparison with these two are [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html).

**Remark (an example in the coordinates).** For the two basis pairs $(\vec e_x,\vec e_y)$ and $(e_t,\vec e_x)$,
$$
\vec e_x\bullet\vec e_y=0,\qquad \vec e_x\wedge\vec e_y=\vec e_z;\qquad
e_t\bullet\vec e_x=\vec e_x,\qquad e_t\wedge\vec e_x=0 .
$$
The symmetric half of the first pair vanishes and its antisymmetric half does not; the two halves of the second pair are carried by the unit and the bracket on it vanishes. Every statement of this article about the plain halves can be read on these two pairs.

## The Lie Algebra Axioms

**Definition (Lie algebra).** A **Lie algebra** over $\mathbb{C}$ is a complex vector space $\mathfrak{g}$ with a bilinear product $[\cdot,\cdot]:\mathfrak{g}\times\mathfrak{g}\to\mathfrak{g}$ that is **antisymmetric**,
$$
[u,v]=-[v,u],
$$
and satisfies the **Jacobi identity**
$$
\boxed{\;[u,[v,w]]+[v,[w,u]]+[w,[u,v]]=0\;}
$$
for all $u,v,w\in\mathfrak{g}$. The product is the **Lie bracket**. Antisymmetry gives $[u,u]=0$, because $2$ is invertible over $\mathbb{C}$. The definition is [Lie Algebras: A General Introduction](lie-algebras-a-general-introduction.html), §*The Definition*. The identity has three equivalent readings: the cyclic sum written above, the statement that the adjoint action $\mathrm{ad}_u(v)=[u,v]$ is a derivation of the bracket, and the representation statement $\mathrm{ad}_{[u,v]}=[\mathrm{ad}_u,\mathrm{ad}_v]$; the last two are §*Why the Jacobi Identity?* of that article.

**Remark (the bracket of an antisymmetric half).** The antisymmetric half of a product $f$ is written $f^{\mathrm a}$; on the biquaternion space the wedge $\wedge$ and its subscript name the half, $\tilde Q_1\wedge\tilde Q_2=\tfrac12\bigl(f(\tilde Q_1,\tilde Q_2)-f(\tilde Q_2,\tilde Q_1)\bigr)$ in the bilinear case and with the conjugate-symmetric exchange in the sesquilinear one. The commutator is twice the wedge, $[x,y]=xy-yx=2(x\wedge y)$. The commutator and the wedge have the same vanishing Jacobi sum, since the cyclic sum of the commutator is four times the wedge sum; the definitions below are stated for the wedge and are unchanged for the commutator.

**Definition (Lie-admissible).** An algebra $A$ is **Lie-admissible** if its antisymmetric half is a Lie bracket, that is if the wedge is antisymmetric, which it always is, and satisfies the Jacobi identity. The algebra $A^{\wedge}$, the same space with the wedge product, is then a **Lie algebra**, the **antisymmetrised algebra** of $A$.

**Proposition (associativity is sufficient).** Every associative algebra is Lie-admissible.

*Proof.* Write the commutator $[x,y]=xy-yx$ and expand the first term of the cyclic sum in the associative product,
$$
[[x,y],z]=(xy)z-(yx)z-z(xy)+z(yx)=xyz-yxz-zxy+zyx,
$$
with cyclic companions $yzx-zyx-xyz+xzy$ and $zxy-xzy-yzx+yxz$. The twelve terms cancel in pairs, $xyz$ against $-xyz$ and so on, so the sum is zero and the bracket satisfies the Jacobi identity. Verified on the complex basis and on one hundred random triples.

**Remark (the converse fails).** Lie-admissibility does not imply associativity, and it is not a disguised form of associativity: a commutative algebra is Lie-admissible because its commutator vanishes, and the general article exhibits a non-associative algebra whose antisymmetric half is a Lie bracket. What associativity contributes to the Jacobi identity is measured exactly by the associator criterion of [The Symmetric and Antisymmetric Parts of an Algebra Product](the-symmetric-and-antisymmetric-parts-of-an-algebra-product.html), §*The Associator Criterion*.

## The Jordan Algebra Axioms

**Definition (Jordan algebra).** A **Jordan algebra** over $\mathbb{C}$ is a complex vector space $J$ with a bilinear product $\bullet$ that is **commutative**,
$$
x\bullet y=y\bullet x,
$$
and satisfies the **Jordan identity**
$$
\boxed{\;x^2\bullet(y\bullet x)=(x^2\bullet y)\bullet x\;}
$$
for all $x,y\in J$, where $x^2=x\bullet x$. The product is the **Jordan product**. No coefficient such as $\tfrac12$ appears in the axioms, whereas the symmetrisation of this corpus is written with $\tfrac12$, $x\bullet y=\tfrac12(xy+yx)$; the two conventions differ by the invertible scalar $2$. The definition is [Jordan Algebras](jordan-algebras.html), §*The Jordan Product*, where the linearised form, power associativity and the decomposition into the idempotent spaces are developed.

**Remark (the operator form).** With the multiplication operator $L_x(y)=x\bullet y$, the identity reads $[L_x,L_{x^2}]=0$: the two multiplication operators of $x$ and $x^2$ commute. The operator reading is [The Jordan Multiplication Operators](the-jordan-multiplication-operators.html), §*The Jordan Identity in Operator Form*, and is not used here.

**Definition (Jordan-admissible).** An algebra $A$ is **Jordan-admissible** if its symmetric half is a Jordan product, that is if the symmetrisation satisfies the Jordan identity; commutativity is automatic for a symmetrisation. The algebra $A^{\bullet}$, the same space with the symmetric product, is then a **Jordan algebra**, the **symmetrised algebra** of $A$.

**Proposition (associativity is sufficient).** Every associative algebra is Jordan-admissible.

*Proof.* Write the symmetrisation $x\bullet y=\tfrac12(xy+yx)$, so that the square in the symmetrisation is the associative square, $x\bullet x=x\cdot x$. The left side of the identity is
$$
x^2\bullet(y\bullet x)=\tfrac12\Bigl(x^2\tfrac12(yx+xy)+\tfrac12(yx+xy)x^2\Bigr)=\tfrac14\bigl(x^2yx+x^3y+yx^3+xyx^2\bigr),
$$
and the right side is
$$
(x^2\bullet y)\bullet x=\tfrac12\Bigl(\tfrac12(x^2y+yx^2)x+x\tfrac12(x^2y+yx^2)\Bigr)=\tfrac14\bigl(x^2yx+yx^3+x^3y+xyx^2\bigr).
$$
The two sides are the same four terms in a different order, so the identity holds. Verified on the complex basis and on one hundred random pairs.

**Remark (the square).** The symmetrisation is the only half that the square map sees. Polarisation gives $(x+y)^2-x^2-y^2=xy+yx=2(x\bullet y)$, so the squares determine the symmetrisation, while the antisymmetric half is invisible to them: a product and its opposite have the same squares and differ in the sign of the antisymmetric half. The identity is §*What the Squares See* of [The Symmetric and Antisymmetric Parts of an Algebra Product](the-symmetric-and-antisymmetric-parts-of-an-algebra-product.html).

## The Two Conditions Compared

**The halves are independent.** For any symmetric $s$ and any antisymmetric $t$ the product $m=s+t$ has symmetric half $s$ and antisymmetric half $t$. A condition on one half therefore places no condition on the other, and the classes of Lie-admissible and of Jordan-admissible algebras overlap without containing one another: there is a Lie-admissible algebra that is not Jordan-admissible and a Jordan-admissible algebra that is not Lie-admissible. The witnesses are §*The Two Conditions Are Independent* of [The Symmetric and Antisymmetric Parts of an Algebra Product](the-symmetric-and-antisymmetric-parts-of-an-algebra-product.html).

**Both conditions are weaker than associativity.** An algebra can be Lie-admissible and Jordan-admissible and still not associative; the same section gives the witness. Admissibility of both halves is therefore strictly weaker than associativity, and the two conditions do not imply one another either.

**The derivation identity is a third condition.** In an associative algebra the commutator is a derivation of the symmetrisation,
$$
[x,y\bullet z]=[x,y]\bullet z+y\bullet[x,z],
$$
an identity with one argument in each half. It is not a consequence of the two admissibility conditions, and it is the compatibility of the two halves; the general account is §*Where the Corpus Uses the Split* of [The Symmetric and Antisymmetric Parts of an Algebra Product](the-symmetric-and-antisymmetric-parts-of-an-algebra-product.html), and the biquaternion instance is [The Lie–Jordan Decomposition of a Bilinear Product and the Jordan Triple System](the-lie-jordan-decomposition-of-a-bilinear-product-and-the-jordan-triple-system.html), which also treats the ternary product that the symmetrisation generates.

**Remark (the two identities on a subspace).** A subspace $U$ is a **Lie algebra** for the bracket when the bracket stays in $U$ and the Jacobi identity holds there, and a **Jordan algebra** for the symmetrisation when the symmetrisation stays in $U$ and the Jordan identity holds there. For the plain product closure decides both cases, because the bracket of an associative product satisfies Jacobi and the symmetrisation inherits the Jordan identity from the associative algebra. For the other three products the identity fails on the whole algebra, and a subspace must be tested in each case. The test is [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html), §*The product, the symmetrisation and the bracket*.

## The Four Products of the Biquaternion Algebra

**Definition (the defect).** Let $I$ be an identity in a product on a finite-dimensional complex space, and let $I(x_1,\dots,x_r)$ be its left side. The **defect** of the identity is the complex dimension of the span of the values of $I$ over all $r$-tuples of the space. The identity holds exactly when the defect is zero. The **Jacobi defect** of a bracket is the defect of
$$
J(x,y,z)=(x\wedge y)\wedge z+(y\wedge z)\wedge x+(z\wedge x)\wedge y,
$$
and the **Jordan defect** of a symmetrisation is the defect of
$$
D(x,y)=x^2\bullet(y\bullet x)-(x^2\bullet y)\bullet x,\qquad x^2=x\bullet x .
$$
A zero defect is the identity; a nonzero defect is the dimension of the span of the values that fail.

**Theorem (the two identities on the four products).** The plain product is the only one of the four that is Lie-admissible and Jordan-admissible. In the order plain, quaternionic bilinear, plain sesquilinear, quaternionic sesquilinear, the Jacobi defects of the four brackets are $0,3,3,3$ and the Jordan defects of the four symmetrisations are $0,1,1,4$.

| | $\tilde Q_1\tilde Q_2$ | $\tilde Q_1^{\natural}\tilde Q_2$ | $\tilde Q_1\tilde Q_2^{*}$ | $\tilde Q_1^{\natural}\tilde Q_2^{*}$ |
|---|---|---|---|---|
| associative | yes | no | no | no |
| Jacobi defect of the bracket | $0$ | $3$ | $3$ | $3$ |
| Jordan defect of the symmetrisation | $0$ | $1$ | $1$ | $4$ |

*Proof.* The plain product is associative, so its antisymmetric half is a commutator in an associative algebra and its symmetric half is the symmetrisation of one; the two propositions of §*The Lie Algebra Axioms* and §*The Jordan Algebra Axioms* give both identities. The other three products have a conjugation in a slot and are not associative, and the three product articles compute the defects and the witnesses: [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html), §*The Lie Structure of the Antisymmetric Quaternionic Product* and §*The Jordan Structure of the Symmetric Quaternionic Product*, [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html), §*The Lie Structure of the Antisymmetric Plain Sesquilinear Product* and §*The Jordan Structure of the Symmetric Plain Sesquilinear Product*, and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), §*The Lie Structure of the Antisymmetric Quaternionic Sesquilinear Product* and §*The Jordan Structure of the Symmetric Quaternionic Sesquilinear Product*. The row of defects is collected in [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html).

**Remark (the plain column).** The plain bracket is the commutator of the associative product, the cross product on the vector subspace and the zero bracket on the scalar line; the plain symmetrisation is the Jordan product of $H_2(\mathbb{C})$ on the Hermitian subspace and the special Jordan algebra $M_2(\mathbb{C})^{+}$ on the whole space. It is the only column of the four whose bracket satisfies the Jacobi identity and the only column whose symmetrisation satisfies the Jordan identity. [The Plain Bilinear Product](the-plain-bilinear-product.html), §*The Lie Structure of the Antisymmetric Plain Product* and §*The Jordan Structure of the Symmetric Plain Product*, carries the witnesses and the two identifications.

**Remark (the three decorated columns).** Each insertion of a conjugation destroys associativity and both identities fail. The failures have two mechanisms. The quaternionic bilinear and plain sesquilinear brackets fail through their mixed part, on a triple of real elements, the witness $(e_t,\vec e_x,\vec e_y)$ giving $-\vec e_z$ and $+\vec e_z$ respectively; their symmetrisations fail on the scalar witness $(\vec e_x,\vec e_x)$. The quaternionic sesquilinear bracket fails through the conjugation of its second slot, only on a triple that contains $i$: the witness $(\vec e_x,\vec e_x,i\vec e_y)$ gives $-2i\vec e_y$, and the defect vanishes on the real vector subspace. Its symmetrisation has the largest defect, four, spanning the whole algebra, with a scalar face at equal arguments and a vector face off the diagonal.

**Remark (the class of the sesquilinear brackets).** A sesquilinear product is $\mathbb{C}$-linear in one slot and conjugate-linear in the other. Its antisymmetric half is therefore not a complex Lie bracket: it is conjugate-linear in the second argument, so it is a real-bilinear bracket only, and the complex Lie axioms do not apply to it. The Jacobi identity is still an identity of the bracket and is read as a real identity; it fails, with the defect recorded in the table. The general treatment of the sesquilinear class is [The Symmetric and Antisymmetric Parts of a Sesqualgebra Product](the-symmetric-and-antisymmetric-parts-of-a-sesqualgebra-product.html).

## The Two Subspaces and the Two Halves

**The two subspaces.** The Hermitian subspace and the anti-Hermitian subspace are the fixed set and the reversed set of Hermitian conjugation,
$$
\mathbb{B}_\Psi=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=\tilde Q\}=\{q_te_t+i\vec q':q_t\in\mathbb{R},\ \vec q'\in\mathbb{R}^3\},\qquad
\mathbb{B}_\Phi=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\}=\{iq'_te_t+\vec q:q'_t\in\mathbb{R},\ \vec q\in\mathbb{R}^3\},
$$
with $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$; the subspaces and their bases are [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). In the informational-material theory they are the informational sector $A^{+}=\mathbb{B}_\Psi$ and the material sector $A^{-}=\mathbb{B}_\Phi$ ([The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html)).

**On the anti-Hermitian subspace.** For $\tilde Q_1=iq'_{1t}e_t+\vec q_1$ and $\tilde Q_2=iq'_{2t}e_t+\vec q_2$ in $\mathbb{B}_\Phi$,
$$
\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1=2\,\vec q_1\times\vec q_2\in\mathbb{B}_\Phi,
\qquad
\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1=-2\bigl(q'_{1t}q'_{2t}+(\vec q_1,\vec q_2)\bigr)e_t+2i\bigl(q'_{1t}\vec q_2+q'_{2t}\vec q_1\bigr)\in\mathbb{B}_\Psi .
$$
The bracket closes in $\mathbb{B}_\Phi$ and the symmetrisation lands in $\mathbb{B}_\Psi$; the product itself closes in neither. With the bracket, the centre is $i\mathbb{R}e_t$ and the derived algebra is the vector block with bracket $2\vec q_1\times\vec q_2$, so
$$
\mathbb{B}_\Phi\cong\mathfrak{u}(2)\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2).
$$

**On the Hermitian subspace.** For $\tilde Q_1=q_{1t}e_t+i\vec q'_1$ and $\tilde Q_2=q_{2t}e_t+i\vec q'_2$ in $\mathbb{B}_\Psi$,
$$
\tilde Q_1\bullet\tilde Q_2=\bigl(q_{1t}q_{2t}+(\vec q'_1,\vec q'_2)\bigr)e_t+i\bigl(q_{1t}\vec q'_2+q_{2t}\vec q'_1\bigr)\in\mathbb{B}_\Psi,
\qquad
\tilde Q_1\wedge\tilde Q_2=-\vec q'_1\times\vec q'_2\in\mathbb{B}_\Phi .
$$
The symmetrisation closes in $\mathbb{B}_\Psi$ and the bracket lands in $\mathbb{B}_\Phi$; the product closes in $\mathbb{B}_\Psi$ and the symmetrisation is its commutative product. With the symmetrisation, $\mathbb{B}_\Psi$ is the Jordan algebra $H_2(\mathbb{C})$, commutative and unital, with cone of squares $q_t\geq\lvert\vec q'\rvert$, as §*The Biquaternion Algebra as a JB-Algebra* of [The Plain Bilinear Product](the-plain-bilinear-product.html) establishes.

**Theorem (the two subspaces divide the two halves).** Under the plain product the bracket closes in $\mathbb{B}_\Phi$ and the symmetrisation in $\mathbb{B}_\Psi$: the symmetrisation maps $\mathbb{B}_\Phi\times\mathbb{B}_\Phi$ into $\mathbb{B}_\Psi$ and $\mathbb{B}_\Psi\times\mathbb{B}_\Psi$ into $\mathbb{B}_\Psi$, and the bracket maps $\mathbb{B}_\Psi\times\mathbb{B}_\Psi$ into $\mathbb{B}_\Phi$ and $\mathbb{B}_\Phi\times\mathbb{B}_\Phi$ into $\mathbb{B}_\Phi$. Neither subspace is closed under both halves, and the product is closed in neither.

*Proof.* The two displays above give the four inclusions. The bracket of $\mathbb{B}_\Phi$ is a Lie bracket with the Jacobi identity by the theorem of §*The Four Products of the Biquaternion Algebra*, and the symmetrisation of $\mathbb{B}_\Psi$ is a Jordan product by the same theorem. Neither subspace is closed under the product: the product of two elements of $\mathbb{B}_\Phi$ has a non-zero Hermitian part, and the product of two elements of $\mathbb{B}_\Psi$ has a non-zero anti-Hermitian part. Verified on the bases and on one hundred pairs. The general form is [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html), §*The product, the symmetrisation and the bracket*.

**Remark (the Jordan data lie on one side alone).** The Hermitian subspace, the domain of the Jordan half, carries the rank-one idempotents $\tilde\Pi=\tfrac12(e_t+i\vec u)$ with $\vec u$ a real unit vector, which are Hermitian and satisfy $\tilde\Pi\bullet\tilde\Pi=\tilde\Pi$. The anti-Hermitian subspace has no non-zero idempotent and no non-zero square-zero element: for $\tilde Q=iq'_te_t+\vec q\in\mathbb{B}_\Phi$, the square is $-\bigl(q'_t{}^2+\lvert\vec q\rvert^2\bigr)e_t+2iq'_t\vec q$, whose vector part $2iq'_t\vec q$ lies in $i\mathbb{B}_V$ against the real vector part $\vec q$ of $\tilde Q$, so $(2iq'_t-1)\vec q=0$ and $\vec q=0$, and then $-q'_t{}^2=iq'_t$ forces $q'_t=0$; and a zero scalar part forces $q'_t=\vec q=0$. The idempotents and the cone are the Jordan data; the bracket and the centre are the Lie data, and the two sets are carried by the two subspaces.

## Summary

The antisymmetric half of a product is a Lie bracket when it satisfies the Jacobi identity, and the symmetric half is a Jordan product when it satisfies the Jordan identity. A Lie algebra is a vector space with a bilinear, antisymmetric bracket satisfying the Jacobi identity; a Jordan algebra is a vector space with a commutative bilinear product satisfying the Jordan identity. Associativity implies both conditions; the converse fails, and the two conditions are independent: there are Lie-admissible algebras that are not Jordan-admissible, Jordan-admissible algebras that are not Lie-admissible, and algebras with both that are not associative. The derivation identity that links the two halves is a third condition.

Of the four products of the biquaternion algebra only the plain product is associative, and only its two halves carry the identities: the plain bracket is a Lie algebra and the plain symmetrisation is a Jordan algebra. The three products with a conjugation in a slot fail both, with Jacobi defects $3,3,3$ and Jordan defects $1,1,4$ in the order quaternionic bilinear, plain sesquilinear, quaternionic sesquilinear. The two subspaces divide the two halves: the plain bracket closes in the anti-Hermitian subspace, which is the Lie algebra $\mathfrak{u}(2)$, and the plain symmetrisation closes in the Hermitian subspace, which is the Jordan algebra $H_2(\mathbb{C})$; the symmetrisation of anti-Hermitian elements lands in the Hermitian subspace, the bracket of Hermitian elements lands in the anti-Hermitian subspace, and the anti-Hermitian subspace has no non-zero idempotent and no non-zero square-zero element.

## Summary of Notation

| symbol | meaning |
|---|---|
| $f^{\mathrm s}$, $f^{\mathrm a}$ | the symmetric and antisymmetric halves of a product $f$, the two projections of the exchange |
| $\wedge$, $\bullet$ | the antisymmetric half and the symmetric half, with the subscript of the slots |
| $[x,y]=xy-yx$ | the commutator, twice the wedge |
| $x\wedge y$ | the bracket, $\tfrac12(xy-yx)$ for the plain product |
| $x\bullet y$ | the Jordan product of the symmetrisation |
| $J(x,y,z)$ | the Jacobi defect, the cyclic sum of the bracket |
| $D(x,y)$ | the Jordan defect, $x^2\bullet(y\bullet x)-(x^2\bullet y)\bullet x$ |
| **defect** | the complex dimension of the span of the values of the identity |
| $A^{\wedge}$, $A^{\bullet}$ | the antisymmetrised and symmetrised algebras of $A$ |
| $\mathbb{B}_\Psi$, $\mathbb{B}_\Phi$ | the Hermitian subspace, the fixed set of ${}^{*}$; the anti-Hermitian subspace, the reversed set of ${}^{*}$ |

## Further Reading

- [Lie Algebras: A General Introduction](lie-algebras-a-general-introduction.html), for the Lie axioms, the Jacobi identity and its equivalent forms.
- [Jordan Algebras](jordan-algebras.html), for the Jordan axioms and the linearised identity.
- [The Symmetric and Antisymmetric Parts of an Algebra Product](the-symmetric-and-antisymmetric-parts-of-an-algebra-product.html), for the split, the two admissibility conditions and their independence.
- [The Symmetric and Antisymmetric Parts of a Sesqualgebra Product](the-symmetric-and-antisymmetric-parts-of-a-sesqualgebra-product.html), for the sesquilinear class.
- [The Lie–Jordan Decomposition of a Bilinear Product and the Jordan Triple System](the-lie-jordan-decomposition-of-a-bilinear-product-and-the-jordan-triple-system.html), for the compatibility of the two halves and the ternary product.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html), for the four products, the four defects and the subspaces.
- [The Plain Bilinear Product](the-plain-bilinear-product.html), [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html), [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the witnesses and the two structures of each product.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two subspaces on which the two halves close.
