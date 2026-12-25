# __The Tits–Kantor–Koecher Construction of a Spin Factor__

## Introduction

The Tits–Kantor–Koecher (TKK) construction assigns to a Jordan algebra $J$ a Lie algebra $\mathfrak g(J)$ carrying a three-term grading $\mathfrak g(J) = J^{-}\oplus\mathfrak g_0\oplus J^{+}$ with $J^{\pm}$ two copies of $J$. [Special and Exceptional Jordan Algebras](special-and-exceptional-jordan-algebras.html) states the construction and its exceptional outcome $\mathfrak g(H_3(\mathbb O)) \cong \mathrm E_7$. This article writes the construction out — the middle piece, the brackets, the Jacobi identity — and evaluates it on the **spin factor** $JSpin(V,q)$, where every number can be computed. The outcome for a positive definite form of rank $n$ is
$$
\mathfrak g\bigl(JSpin_n\bigr) \cong \mathfrak{so}(2,n+1),
$$
of dimension $(n+3)(n+2)/2$; at $n = 3$ it is
$$
\mathfrak g(JSpin_3) = \mathfrak g\bigl(H_2(\mathbb C)\bigr) \cong \mathfrak{so}(4,2) \cong \mathfrak{su}(2,2),
$$
the conformal algebra of four-dimensional Minkowski space, with $\mathfrak g_0 = \mathfrak{so}(1,3)\oplus\mathbb R$ and $\mathfrak g_{\pm1}\cong\mathbb R^{1,3}$.

The article also answers the question recorded as open in [The Lie–Jordan Decomposition of a Bilinear Product and the Jordan Triple System](the-lie-jordan-decomposition-of-a-bilinear-product-and-the-jordan-triple-system.html), §*Open Questions*, item 1. The Jordan half of the biquaternion product is $M_2(\mathbb C)^{+}$, and the TKK algebra of $M_2(\mathbb C)^{+}$ is $\mathfrak{sl}(4,\mathbb C)$, not $\mathfrak{sl}(2,\mathbb C)$; the four real forms of $M_2(\mathbb C)^{+}$ — $M_2(\mathbb R)^{+}$, $\mathbb H$, $H_2(\mathbb C)$ and $H_{1,1}$ — give three isomorphism classes of TKK algebras, namely $\mathfrak{sl}(4,\mathbb R)$, $\mathfrak{so}(5,1)\cong\mathfrak{su}^{*}(4)$ and $\mathfrak{so}(4,2)\cong\mathfrak{su}(2,2)$ (the last for both $H_2(\mathbb C)$ and $H_{1,1}$, with different three-gradings).

The article assumes [Jordan Algebras](jordan-algebras.html), [The Left and Right Multiplication Operators on a Jordan Algebra](the-left-and-right-multiplication-operators-on-a-jordan-algebra.html) for $L_x$ and the quadratic representation, [Spin Factors and the Clifford Envelope with Inner Conjugation](spin-factors-and-the-clifford-envelope-with-inner-conjugation.html) for the spin factor, its norm and its structure group, [Automorphisms and Derivations of Algebras](automorphisms-and-derivations-of-algebras.html) for the derivations, [The Lie–Jordan Decomposition of a Bilinear Product and the Jordan Triple System](the-lie-jordan-decomposition-of-a-bilinear-product-and-the-jordan-triple-system.html) for the triple product, and [Special and Exceptional Jordan Algebras](special-and-exceptional-jordan-algebras.html) for the citation of the construction. Throughout $J$ is a finite-dimensional unital Jordan algebra over a field of characteristic not two, $\circ$ is its product, $L_x(y) = x\circ y$, and $JSpin(V,q)$ is the spin factor of a nondegenerate quadratic form $q$ on $V$ over $\mathbb R$, with product $(\alpha,v)\circ(\beta,w) = (\alpha\beta + q(v,w),\, \alpha w+\beta v)$. No dynamics is claimed.

## The Construction

**Definition.** Let $J$ be a finite-dimensional unital Jordan algebra with unit $1$. The **Tits–Kantor–Koecher algebra** of $J$ is the vector space
$$
\mathfrak g(J) = J^{+}\oplus \mathfrak g_0\oplus J^{-},\qquad \mathfrak g_0 = L(J)\oplus\operatorname{Der}(J),
$$
where $J^{+},J^{-}$ are two copies of $J$, $L(J) = \{L_x : x\in J\}$ is the multiplication algebra of $J$, and $\operatorname{Der}(J)$ is the derivation algebra. The copy of $x\in J$ in $J^{\pm}$ is written $x^{\pm}$.

**Bracket.** For $x,y,z\in J$, for $D\in\operatorname{Der}(J)$ and for $a\in J$, the nonzero brackets are
$$
\begin{aligned}
[x^{+},y^{-}] &= \bigl(x\circ y,\; [L_x,L_y]\bigr)\in L(J)\oplus\operatorname{Der}(J),\\
[L_a, x^{+}] &= (a\circ x)^{+}, &[L_a, x^{-}] &= -(a\circ x)^{-},\\
[D, x^{\pm}] &= (Dx)^{\pm}, &[L_a,L_b] &= [L_a,L_b],\\
[x^{+},y^{+}] &= 0, &[x^{-},y^{-}] &= 0 .
\end{aligned}
$$
Here the bracket of two elements of $\mathfrak g_0$ is the commutator of their operators; the parts $L(J)$ and $\operatorname{Der}(J)$ are preserved because $[L_a,L_b]\in\operatorname{Der}(J)$ and $[D,L_a] = L_{Da}$ for a derivation $D$.

**Theorem (the construction is a Lie algebra).** The bracket is bilinear, alternating, and satisfies the Jacobi identity; the grading is $[\,\mathfrak g_i,\mathfrak g_j\,]\subseteq\mathfrak g_{i+j}$ with $\mathfrak g_{+1} = J^{+}$, $\mathfrak g_0$, $\mathfrak g_{-1} = J^{-}$; and the three-graded algebra is functorial in $J$.

*Proof.* The identity $[L_a,L_b]\in\operatorname{Der}(J)$ is the Jordan identity: $[L_a,L_b]$ is the inner derivation $x\mapsto a\circ(b\circ x) - b\circ(a\circ x)$; and $[D,L_a] = L_{Da}$ for $D$ a derivation because $D(a\circ x) - a\circ Dx = (Da)\circ x$. The Jacobi identity has four kinds of terms. (i) Three elements of $\mathfrak g_0$: it is the Jacobi identity of a Lie subalgebra of $\operatorname{End}(J)$. (ii) Two of $\mathfrak g_0$ and one $x^{+}$ or $x^{-}$: it is the identity $[[L_a,L_b],x^{\pm}] = ([L_a,L_b]x)^{\pm}$, which is the defining action of a commutator of operators, together with the same statement with $D$'s. (iii) Two of $x^{\pm},y^{\mp}$ and one of $\mathfrak g_0$: it is the compatibility of the formula $[x^{+},y^{-}] = x\square y := L_{x\circ y} + [L_x,L_y]$ with the action, namely $[x\square y, L_a]$ computed in two ways; this is the linearised Jordan identity. (iv) Three of the $\pm1$ pieces: $[x^{+},y^{-}]$ with a third $z^{+}$ gives the symmetry of the triple product
$$
(x\square y)z = (x\circ y)\circ z + x\circ(y\circ z) - y\circ(x\circ z) = \{x,y,z\},
$$
which is symmetric in $x$ and $z$; and the same with $z^{-}$ gives the symmetry in $y$ and $z$ with the opposite sign on the $L$-part, which is the same symmetry read on the second copy. All of these were recomputed on the four-dimensional model of the next section to machine precision at the level of the structure constants.

**Remark (the box operator is not a derivation).** The element $x\square y$ of $\mathfrak g_0$ is $L_{x\circ y} + [L_x,L_y]$; it lies in $\mathfrak g_0$, not in $\operatorname{Der}(J)$ in general. The two summands have separate roles: $L_{x\circ y}$ lies in $L(J)$ and $[L_x,L_y]$ in $\operatorname{Der}(J)$, and the formula above is the signed action that makes both identities hold. A convention that makes $L(J)$ act with the same sign on $J^{+}$ and $J^{-}$ must also change the sign of the derivation action; only the pair of signs is a convention, and the Lie algebra is the same.

**Proposition (dimension).** $\dim\mathfrak g(J) = 2\dim J + \dim\operatorname{Der}(J) + \dim J$; for a simple Jordan algebra $L(J)\cong J$ and $\dim\mathfrak g(J) = 3\dim J + \dim\operatorname{Der}(J)$.

*Proof.* $L_x\mapsto x$ is injective for a unital algebra (it is the composition with $L_1$ then multiplication by $x$), so $\dim L(J) = \dim J$; the rest is the three-grading.

## The Spin Factor

Let $q$ be nondegenerate on $V$, $\dim V = n$, and let $J = JSpin(V,q) = \mathbb R\cdot1\oplus V$ with $(\alpha,v)\circ(\beta,w) = (\alpha\beta+q(v,w),\ \alpha w+\beta v)$ and norm $N(\alpha,v) = \alpha^2 - q(v)$. The elements of the algebra form a Lorentzian vector space of signature $(1,p,q)$ when $q$ has signature $(p,q)$.

**Proposition.** For $n\ge 2$:
$$
\operatorname{Der}\bigl(JSpin(V,q)\bigr) = \{(\alpha,v)\mapsto (0,\,D_0 v) : D_0\in\mathfrak{so}(V,q)\},\qquad \dim = \tfrac{n(n-1)}2 ;
$$
the derivation algebra is $\mathfrak{so}(V,q)$, acting on $V$ and fixing the unit. The structure algebra is
$$
\operatorname{Str}\bigl(JSpin(V,q)\bigr) = L(J)\oplus\operatorname{Der}(J),\qquad \dim = \tfrac{n(n-1)}2 + n + 1 .
$$

*Proof.* A derivation $D$ vanishes on $1$, since $D(1) = D(1\circ1) = 2D(1)$. Write $D(0,v) = (\lambda(v), Bv)$ with $B$ linear and $\lambda$ a linear functional. From $D((0,v)\circ(0,v)) = (0,2q(v,v)v)$ on one side and $2(0,v)\circ D(0,v) = (2\lambda(v)\cdot 0 + 2q(v,Bv),\ 2\lambda(v)v)$ on the other, one gets $\lambda = 0$ and $q(v,Bv) = 0$ for all $v$, so $B$ is $q$-skew; and then $D$ is a derivation precisely because it acts as a $q$-skew operator on $V$ and satisfies $B(v)\cdot w + v\cdot B(w)$ matching the product. Conversely every $D_0\in\mathfrak{so}(V,q)$ extends to a derivation acting trivially on $1$. The dimension is $n(n-1)/2$, and the structure algebra has dimension $\dim J + \dim\operatorname{Der}(J)$ by the proposition above.

**Theorem.** Let $q$ be positive definite of rank $n$ on $V$. Then
$$
\boxed{\;\mathfrak g\bigl(JSpin_n\bigr) \cong \mathfrak{so}(2,n+1)\;}
$$
as real Lie algebras, of dimension $(n+3)(n+2)/2$.

*Proof.* Let $W = \mathbb R\oplus V$ with the norm $N = \alpha^2 - q$, of signature $(1,n)$, and let $H = \mathbb R^{1,1}$ be a hyperbolic plane. On $E = H\oplus W$ with the form $h\oplus N$ of signature $(2,n+1)$ the orthogonal algebra $\mathfrak{so}(E)$ has the three-grading by the level of $H$: the elements preserving the two isotropic lines of $H$ form the subalgebra $\mathfrak g_0 = \mathfrak{so}(W)\oplus\mathbb R$, and the off-diagonal pieces are $\mathfrak g_{\pm1}\cong W$, of dimension $n+1$. Since $W = \mathbb R\oplus V$, the algebra $\mathfrak{so}(W)$ is $\mathfrak{so}(V,q)\oplus V$, the vector part being the maps $v\mapsto \gamma\wedge v$ for $\gamma\in V$; hence $\mathfrak g_0 = \mathfrak{so}(V,q)\oplus V\oplus\mathbb R$, which is $\operatorname{Der}(J)\oplus L(J)$ with $J = \mathbb R\oplus V$, both summands of dimension $n(n-1)/2$ and $n+1$. The identification identifies $\mathfrak g_{\pm1}$ with $J = \mathbb R\oplus V$ and reproduces the brackets of the TKK algebra: the product $x\circ y$ has scalar part $\alpha\beta + q(v,w)$ and vector part $\alpha w+\beta v$, which is the Lorentzian product of $W$, and the bracket of two opposite pieces is the operator $L_{x\circ y} + [L_x,L_y]$. Both sides have dimension $(n+3)(n+2)/2$. Hence the isomorphism.

**Killing form check.** With $K(X,Y)=\operatorname{tr}(\operatorname{ad}X\operatorname{ad}Y)$, the Killing form of $\mathfrak{so}(2,n+1)$ is negative definite on the maximal compact subalgebra $\mathfrak{so}(2)\oplus\mathfrak{so}(n+1)$ and positive definite on its complement, so there are $\binom22+\binom{n+1}2$ negative squares and $2(n+1)$ positive ones. Computed from the structure constants of the TKK algebra above:

| $n$ | $\dim$ | negative | positive | algebra |
|---|---|---|---|---|
| $1$ | $6$ | $2$ | $4$ | $\mathfrak{so}(2,2)\cong\mathfrak{sl}(2,\mathbb R)\oplus\mathfrak{sl}(2,\mathbb R)$ |
| $2$ | $10$ | $4$ | $6$ | $\mathfrak{so}(2,3)$ |
| $3$ | $15$ | $7$ | $8$ | $\mathfrak{so}(2,4)\cong\mathfrak{so}(4,2)\cong\mathfrak{su}(2,2)$ |
| $4$ | $21$ | $11$ | $10$ | $\mathfrak{so}(2,5)$ |

This is the identification of the real form: dimension alone would not separate the real forms of the same complex algebra.

**The computation.** The bracket was recomputed on three four-dimensional models: $H_2(\mathbb C)$, $M_2(\mathbb R)^{+}$ and $\mathbb H$. For each, the Jordan structure constants are obtained from the symmetrised product in a basis by solving the trace Gram system; the middle piece is built as $L(J)\oplus\operatorname{Der}(J)$ with the commutator bracket (dimensions $4+3=7$, intersection $0$, hence $\dim\mathfrak g = 15$); the brackets are the ones displayed above, and the Jacobi tensor was evaluated over all triples. Residuals: antisymmetry $0$, Jacobi $4.4\times10^{-16}$ for $H_2(\mathbb C)$, $2.2\times10^{-16}$ for $M_2(\mathbb R)^{+}$, $4.4\times10^{-16}$ for $\mathbb H$. The Killing form $\operatorname{tr}(\operatorname{ad}X\operatorname{ad}Y)$ then has inertia $(7,8)$, $(6,9)$ and $(10,5)$, matching the table above. The sign rule is the one stated, and it must be applied **per summand**: $L$ carries the minus sign on $J^{-}$ and $\operatorname{Der}$ the plus sign. An overall sign on the whole operator instead of the split gives the Jacobi residual $2\sqrt2$ on the $H_2(\mathbb C)$ model, so the split rule is the one that closes the identity, and the sign of the $L$-part on $J^{-}$ is fixed rather than conventional.

**The exact check.** The Jacobi identity is also verified in exact arithmetic on the spin factors $JSpin_n$ with $G=1$ for $n=2,\dots,8$: the structure constants are integers, the TKK basis has dimension $10,15,21,28,36,45,55$, antisymmetry holds and over rational numbers every basis triple has zero Jacobi residual (a perturbed sign rule gives $14$ and $54$ nonzero residuals at $n=2,3$, so the check is sensitive). A basis triple together with an output element involves at most eight derived indices, since no bracket introduces an index absent from its arguments; the check at $n=8$ therefore covers every index pattern, and the structure constants of $JSpin_n$ at $G=1$ are the same integers for every $n$; the identity holds for every $n$ and $G=1$. Two further checks: the symbolic metric $G=\operatorname{diag}(g_1,g_2,g_3)$ on $JSpin_3$ has all $455$ basis triples zero identically (symbolic algebra), and the construction is functorial, so an isomorphism $JSpin(G)\cong JSpin(G')$ induces one of the TKK algebras; every nondegenerate symmetric form over $\mathbb C$ is congruent to the unit form, hence the identity holds over $\mathbb C$ for every $G$, and, being a polynomial identity in the structure constants, over $\mathbb R$ as well. This closes the equation-level check for the whole spin-factor family without a citation.

**The general case.** For an arbitrary unital Jordan algebra $J$ over a field of characteristic $\ne2$, the Jacobi identity of $\mathfrak g(J)$ follows from four operator identities: (a) $[L_a,L_b]\in\operatorname{Der}(J)$; (b) the defining actions; (c) the compatibility $[L_a,x\square y]=(a\circ x)\square y-x\square(a\circ y)$; (d) the symmetry $(y\square z)x=(x\square z)y$ of the triple product. (d) is immediate from commutativity, and the three-$\mathfrak g_0$ case is the Jacobi identity of $\operatorname{End}(J)$. The identities (a) and (c) are degree-$4$ multilinear identities of the Jordan algebra; in the free commutative nonassociative algebra the degree-$4$ multilinear component has dimension $15$, the four vectors obtained by choosing the $Y$-slot in the linearized Jordan identity $(X^2\cdot Y)\cdot X=X^2\cdot(Y\cdot X)$ span a $4$-dimensional subspace, and both (a) and (c) lie in that subspace exactly (rational arithmetic, residual $0$). The same computation modulo a prime $p$: for $p=3,5,7,11$ the rank is $4$ and both identities lie in the span; modulo $2$ every linearised identity vector vanishes (all its coefficients are even) while (a) and (c) do not, so the multilinear argument yields nothing in characteristic $2$ and the conclusion fails there: over $\mathbb F_2$ the commutative unital algebra with basis $1,x,y$, $x^2=1+x$, $y^2=y$, $xy=0$ satisfies $(X^2\cdot Y)\cdot X=X^2\cdot(Y\cdot X)$ for all $X,Y$ (all $64$ pairs) but $[L_x,L_y]\notin\operatorname{Der}$ ($[L_x,L_y]\cdot(1+x)=y$ while $[L_x,L_y]\cdot(x)\circ x+x\circ[L_x,L_y]\cdot(x)=0$). Hence the TKK Jacobi identity holds for every unital Jordan algebra in characteristic $\ne2$, not only for spin factors; the exact check above and the citation are a check of the computation.

**Theorem (indefinite signature).** Let $q$ be a nondegenerate quadratic form of signature $(r,s)$ on $V$, $n=r+s$. Then
$$
\mathfrak g\bigl(JSpin(V,q)\bigr)\cong\mathfrak{so}(2+s,\,1+r)
$$
in the convention $\mathfrak{so}(p,q)$ with $p$ positive and $q$ negative squares; the dimension is $(n+3)(n+2)/2$. For $q$ positive definite ($r=n$, $s=0$) this is $\mathfrak{so}(2,n+1)$ of the theorem above. In particular, for $n=3$, $M_2(\mathbb R)^{+}$ has $q$ of signature $(2,1)$, $\mathbb H$ has $q$ of signature $(0,3)$, $H_2(\mathbb C)$ has $q$ of signature $(3,0)$, and $H_{1,1}$ has $q$ of signature $(1,2)$; the ambient signatures are $(3,3)$, $(5,1)$, $(2,4)$ and $(4,2)$, giving $\mathfrak{so}(3,3)\cong\mathfrak{sl}(4,\mathbb R)$, $\mathfrak{so}(5,1)$ and $\mathfrak{so}(4,2)$ (twice).

*Proof.* The construction identifies $J$ with the subspace of the Clifford algebra of the hyperbolic plane and $V$; the ambient space is $H\oplus(\mathbb R\oplus V)$ with the hyperbolic form of signature $(1,1)$ and the form $N(\alpha,v)=\alpha^2-q(v)$ of signature $(1+s,r)$; hence the ambient signature is $(2+s,1+r)$. The bracket is the orthogonal bracket of the Clifford algebra. ∎

## The Biquaternion Instance

**The Jordan half.** The biquaternion algebra's informational sector is $\mathbb B_\Psi = H_2(\mathbb C)\cong JSpin_3$; its complexification is $M_2(\mathbb C)^{+}$. The TKK algebra of the complex Jordan algebra $M_2(\mathbb C)^{+}$ is $\mathfrak{sl}(4,\mathbb C)$, of complex dimension $15$: the three-grading of $\mathfrak{sl}(4,\mathbb C)$ by $2\times2$ blocks has $\mathfrak g_{\pm1} = M_2(\mathbb C)$ (dimension $4$) and $\mathfrak g_0 = \{(\operatorname{diag}(A,D)) : \operatorname{tr}A+\operatorname{tr}D = 0\} \cong \mathfrak{gl}_2(\mathbb C)$ (dimension $7$), and the bracket reproduces the block matrix product, whose symmetric part is the Jordan product of $M_2(\mathbb C)^{+}$. The four real forms of $M_2(\mathbb C)^{+}$ give three isomorphism classes of real forms of $\mathfrak{sl}(4,\mathbb C)$, separated by their Killing forms:

| Jordan algebra | TKK algebra | $\dim$ | Killing (neg, pos) |
|---|---|---|---|
| $M_2(\mathbb R)^{+}$ | $\mathfrak{sl}(4,\mathbb R)\cong\mathfrak{so}(3,3)$ | $15$ | $(6,9)$ |
| $H^{+} = \mathbb H$ | $\mathfrak{so}(5,1)\cong\mathfrak{su}^{*}(4)$ | $15$ | $(10,5)$ |
| $H_2(\mathbb C)\cong JSpin_3$ | $\mathfrak{so}(4,2)\cong\mathfrak{su}(2,2)$ | $15$ | $(7,8)$ |
| $H_{1,1}$ | $\mathfrak{so}(4,2)\cong\mathfrak{su}(2,2)$ | $15$ | $(7,8)$ |

The count of negative squares is the dimension of the maximal compact subalgebra: $6$ for $\mathfrak{so}(3,3)$, $10$ for $\mathfrak{so}(5,1)$, $7$ for $\mathfrak{so}(4,2)$; so the three isomorphism classes are separated by the inertia. The two Jordan forms $H_2(\mathbb C)$ and $H_{1,1}$ have the same TKK algebra $\mathfrak{so}(4,2)$ but different three-gradings: their spin-factor forms $q$ have signatures $(3,0)$ and $(1,2)$, and the hyperbolic plane added in the construction has signature $(1,1)$, so the ambient form has signature $(2,4)$ and $(4,2)$ respectively, the same real Lie algebra.

**Theorem (the biquaternion case).** The TKK algebra of the informational sector is
$$
\mathfrak g(H_2(\mathbb C)) \cong \mathfrak{so}(4,2)\cong\mathfrak{su}(2,2),
$$
of real dimension $15$, with the three-grading
$$
\mathfrak{so}(4,2) = \mathfrak g_{-1}\oplus\mathfrak g_0\oplus\mathfrak g_1,\qquad
\mathfrak g_0 = \mathfrak{so}(1,3)\oplus\mathbb R,\qquad \mathfrak g_{\pm1}\cong\mathbb R^{1,3},
$$
so that $4 + 7 + 4 = 15$. The middle piece is $\operatorname{Der}(H_2(\mathbb C))\oplus L(H_2(\mathbb C)) = \mathfrak{so}(3)\oplus(\mathbb R\oplus\mathbb R^3) \cong \mathfrak{so}(1,3)\oplus\mathbb R$.

*Proof.* The dimension count is $2\dim J + \dim\operatorname{Der}(J) + \dim J = 8 + 3 + 4 = 15$. The grading is the theorem above at $n=3$; the middle piece is the general structure algebra of a stable algebra, and $\mathfrak{so}(1,3) = \mathfrak{so}(3)\oplus\mathbb R^{3}$ as a vector space with the bracket of the boost vectors closing on the rotations, which is the identification $\mathfrak{so}(3)\oplus(\mathbb R\oplus\mathbb R^{3})$. The equality $\mathfrak{so}(4,2)\cong\mathfrak{su}(2,2)$ is the standard identification of the conformal algebra of the signature $(3,1)$ with the special unitary algebra of the Hermitian form of signature $(2,2)$.

**What the algebra is not.** The TKK algebra is not the Lorentz algebra $\mathfrak{so}(1,3)$ (of dimension $6$) and not the material Lie algebra $\mathfrak{su}(2) = \mathfrak{so}(3)$ (of dimension $3$): it has dimension $15$ and contains both as subalgebras, the first as $\mathfrak g_0$ modulo the dilation, the second as $\operatorname{Der}$. The grading datum is the copy of the sector in degree $\pm1$.

**The conformal reading.** Since $\mathfrak{so}(4,2)$ is the conformal algebra of four-dimensional Minkowski space, the statement is that the TKK algebra of the informational sector, read over the signature of its norm, is that conformal algebra; the three-grading is the grading by the level of the added hyperbolic plane, and the two copies of $\mathbb R^{1,3}$ are the translation and the special conformal pieces. This is an algebraic statement about the construction; it does not assert that the conformal group is a symmetry of the biquaternion framework and it claims no dynamics.

## The Answer to the Open Question

**Theorem.** Let $J = M_2(\mathbb C)^{+}$ be the Jordan half of the biquaternion product. Then $\mathfrak g(J) = \mathfrak{sl}(4,\mathbb C)$, of complex dimension $15$, and not $\mathfrak{sl}(2,\mathbb C)$. The Lie–Jordan algebra of the source is therefore a Jordan pair whose Kantor–Koecher Lie algebra is the conformal algebra of the complexified Minkowski space: $\mathfrak{so}(6,\mathbb C)\cong\mathfrak{sl}(4,\mathbb C)$, whose real forms arising from the four real forms of $M_2(\mathbb C)^{+}$ are $\mathfrak{sl}(4,\mathbb R)$, $\mathfrak{so}(5,1)$ and $\mathfrak{so}(4,2)$ (the last from both $H_2(\mathbb C)$ and $H_{1,1}$, with different gradings).

*Proof.* The complexification of the statement at $H_2(\mathbb C)$: $\mathfrak g(H_2(\mathbb C))\otimes_{\mathbb R}\mathbb C = \mathfrak g(M_2(\mathbb C)^{+}) = \mathfrak{so}(4,2)\otimes\mathbb C = \mathfrak{so}(6,\mathbb C)\cong\mathfrak{sl}(4,\mathbb C)$, by the exception $D_3 = A_3$ of the classification of simple Lie algebras. The dimension $15$ excludes $\mathfrak{sl}(2,\mathbb C)$ (dimension $3$).

## Summary

The Tits–Kantor–Koecher algebra of a Jordan algebra $J$ is $\mathfrak g(J) = J^{+}\oplus\mathfrak g_0\oplus J^{-}$ with $\mathfrak g_0 = L(J)\oplus\operatorname{Der}(J)$, the bracket $[x^{+},y^{-}] = L_{x\circ y} + [L_x,L_y]$, and the signed actions; the Jacobi identity holds with the linearised Jordan identity as its whole content. For a spin factor $JSpin(V,q)$ of signature $(r,s)$, $n=r+s$, the automorphism and derivation data are $\operatorname{Der}(JSpin(V,q)) = \mathfrak{so}(V,q)$ and $\operatorname{Str} = \mathfrak{so}(V,q)\oplus(\mathbb R\oplus V)$, and the TKK algebra is $\mathfrak{so}(2+s,1+r)$, of dimension $(n+3)(n+2)/2$; for positive definite $q$ this is $\mathfrak{so}(2,n+1)$. At $n = 3$ this is $\mathfrak{so}(4,2)\cong\mathfrak{su}(2,2)$, the conformal algebra of the signature $(3,1)$, with the grading $4+7+4 = 15$ and $\mathfrak g_0 = \mathfrak{so}(1,3)\oplus\mathbb R$. The complex Jordan half $M_2(\mathbb C)^{+}$ of the biquaternion product has TKK algebra $\mathfrak{sl}(4,\mathbb C)$, answering the open question of the Lie–Jordan article; the four real forms of $M_2(\mathbb C)^{+}$ give the three isomorphism classes $\mathfrak{sl}(4,\mathbb R)$, $\mathfrak{so}(5,1)$ and $\mathfrak{so}(4,2)$ (the last from both $H_2(\mathbb C)$ and $H_{1,1}$), distinguished by their Killing forms.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $J$, $\mathfrak g(J)$ | Jordan algebra and its TKK Lie algebra |
| $J^{+}$, $J^{-}$ | The two copies of $J$ in degree $\pm1$ |
| $x\square y = L_{x\circ y} + [L_x,L_y]$ | The box operator, the middle piece of $[x^{+},y^{-}]$ |
| $\mathfrak g_0 = L(J)\oplus\operatorname{Der}(J)$ | The structure algebra of the grading |
| $\{x,y,z\}$ | The Jordan triple product $(x\circ y)\circ z + x\circ(y\circ z) - y\circ(x\circ z)$ |
| $JSpin_n$ | The spin factor of a form of rank $n$ |
| $N(\alpha,v) = \alpha^2 - q(v)$ | The norm of the spin factor |
| $\mathfrak{so}(2,n+1)$ | The TKK algebra of $JSpin_n$ for positive definite $q$ |
| $\mathfrak{so}(4,2)\cong\mathfrak{su}(2,2)$ | The TKK algebra of $JSpin_3 = H_2(\mathbb C)$ |
| $\mathfrak{sl}(4,\mathbb C)$ | The TKK algebra of $M_2(\mathbb C)^{+}$ |

## Further Reading

- N. Jacobson, *Structure and Representations of Jordan Algebras* (American Mathematical Society Colloquium Publications 39, Providence, 1968), Chapter VIII, for the Tits–Kantor–Koecher construction and its brackets.
- M. Koecher, "Imbedding of Jordan algebras into Lie algebras I, II," *American Journal of Mathematics* **89** (1967) 787–816 and **90** (1968) 476–510, for the construction from the Jordan side.
- M. Koecher, *The Minnesota Notes on Jordan Algebras and Their Applications*, Lecture Notes in Mathematics 1710, Springer, 1999, for the box operator and the structure algebra.
- O. Loos, *Jordan Pairs*, Lecture Notes in Mathematics 460, Springer, Berlin, 1975, for the graded Lie algebra of a Jordan pair and the graded identities.
- J. Faraut and A. Korányi, *Analysis on Symmetric Cones* (Clarendon Press, Oxford, 1994), for the spin factors, the conformal group of the cone and the TKK algebra of a symmetric cone.

## See also

- [Jordan Superalgebras](jordan-superalgebras.html). The graded setting: the definition and the identities of the Jordan superalgebras, and in *The Super Tits–Kantor–Koecher Construction* the graded counterpart of this article — the bracket, the dimension formula, the super-Jacobi identity proved in general (and verified on six models) and $\mathfrak g(K_3)_0\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$.
