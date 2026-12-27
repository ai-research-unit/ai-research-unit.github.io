# __Jordan Superalgebras__

## Introduction

A Jordan superalgebra is the $\mathbb Z/2$-graded form of a Jordan algebra: a supercommutative algebra whose **Grassmann envelope** is a Jordan algebra. The sign rule of *Superalgebras and Graded Structures* enters in one place, the commutativity of the product, $x\cdot y = (-1)^{\lvert x\rvert\lvert y\rvert}\,y\cdot x$, and with it the odd square vanishes and the odd part becomes a module for the even part. Nothing here is physics; the physics reading of the odd extension of the biquaternion algebra is named at the end and its claims are not proved here.

The subject is the exact counterpart, one layer up, of the pair a single associative algebra supplies: $A^{+}$ with the symmetrised product and $A^{-}$ with the commutator. An associative superalgebra supplies the same pair, and the Jordan half of it is the subject of this article. The biquaternion algebra's own sector split $\mathbb B_{\Psi}\oplus\mathbb B_{\Phi}$ is **not** a grading, and the count of the sections below ends by saying so: the Jordan superalgebra that contains the informational sector is the odd extension, not the sector decomposition.

The definition is by the envelope; the homogeneous identities are then the coefficient conditions of one display, four of them, and each is verified below by computation on the models. The classification of the simple Jordan superalgebras is quoted and the place of the models in it is recorded. The super Tits–Kantor–Koecher construction is then developed — bracket, derivation superalgebras, dimension formula, super-Jacobi identity verified on the models — and the graded triple product with its symmetry, unit identity, tripotents and graded Jordan triple identity. The question of a $\ast$-structure of $\mathrm{Cl}(1,3)^+$ whose fixed even part is the informational sector is answered negatively: no parity-preserving involutive automorphism of the Jordan superalgebra has fixed even part $H_2(\mathbb C)$.

## The Grassmann Envelope and the Definition

Throughout, the base is $\mathbb R$, $J = J_0\oplus J_1$ is a supercommutative algebra ($x\cdot y = (-1)^{\lvert x\rvert\lvert y\rvert}y\cdot x$), and $\Lambda = \Lambda(\xi,\eta)$ is the Grassmann algebra on two odd generators. The **Grassmann envelope** is

$$
G(J) = J_0\otimes\Lambda_{\mathrm{ev}}\ \oplus\ J_1\otimes\Lambda_{\mathrm{odd}},
$$

with the product $(x\otimes u)(y\otimes v) = (x\cdot y)\otimes(uv)$. Two odd generators are used in the definition and the four conditions derived from them are the homogeneous form; the numerical check of the definition itself is made on random elements of the whole envelope, all four Grassmann slots of each.

**Definition.** $J$ is a **Jordan superalgebra** if $G(J)$ is a Jordan algebra, that is if $(X^2 Y)X = X^2(YX)$ holds in $G(J)$ for all $X, Y$. This is the definition of Kac, in the form that uses the envelope rather than a displayed polynomial identity; the equivalence with the homogeneous form is the expansion of the next section.

**Proposition (consequences).** In a Jordan superalgebra: (a) $x\cdot x = 0$ for $x\in J_1$; (b) $J_0$ is a Jordan algebra for $\cdot$; (c) the identities (i)–(iv) of the next section hold for $a,c\in J_0$ and $b,d\in J_1$; (d) $J_1$ is a module for the Jordan algebra $J_0$, in the sense of (ii) there.

**Proof.** (a) is supercommutativity with $x = y$ odd, $2x\cdot x = 0$. (b) With $X = a$, $Y = c$ in $J_0$, the envelope identity is the Jordan identity of $J_0$. (c) is the expansion. (d) is (ii): $(a^2\cdot d)\cdot a = a^2\cdot(a\cdot d)$ is the Jordan identity read with one odd argument. ∎

## The Super Jordan Identities

Substitute $X = a + b\xi$ and $Y = c + d\eta$ with $a, c\in J_0$ and $b, d\in J_1$, and expand $(X^2Y)X - X^2(YX)$ in the four Grassmann monomials. The coefficient of $1$, of $\xi$, of $\eta$ and of $\xi\eta$ are four elements of $J$, and their vanishing, together with supercommutativity, is the frame in which the four identities of the super Jordan algebra are read; in the models of this article both sides are checked, the four identities on random homogeneous elements and the envelope identity on random elements of the whole envelope:

$$\begin{aligned}
\text{(i)}\quad & (a^2\cdot c)\cdot a = a^2\cdot(a\cdot c),\\
\text{(ii)}\quad & (a^2\cdot d)\cdot a = a^2\cdot(a\cdot d),\\
\text{(iii)}\quad & (a^2\cdot c)\cdot b + 2\bigl((a\cdot b)\cdot c\bigr)\cdot a = a^2\cdot(b\cdot c) + 2\,(a\cdot b)\cdot(a\cdot c),\\
\text{(iv)}\quad & 2\bigl((a\cdot b)\cdot d\bigr)\cdot a = a^2\cdot(b\cdot d) + 2\,(a\cdot b)\cdot(a\cdot d) + (a^2\cdot d)\cdot b.
\end{aligned}$$

(i) is the Jordan identity of the even part; (ii) its form with one odd argument, which is the statement that the odd part is a Jordan module; (iii) and (iv) are the linearisations in which two odd compositions and two even ones meet. Note that (ii), (iii), (iv) carry **no** sign beyond those already in supercommutativity: every sign of the expansion comes from $\eta\xi = -\xi\eta$, from $b\cdot d = -d\cdot b$, and from $b\xi$ being even.

**Remark (odd squares are zero, and this is not enough).** Supercommutativity forces $x^2 = 0$ on $J_1$; it does not force (ii)–(iv), and (i) on the even part does not either. Take $J_0 = \mathbb R^2$ with the componentwise product (commutative and associative, so a Jordan algebra), $J_1 = \mathbb R^2$, odd-odd product zero, and $a\cdot v = (a_1 N + a_2 M)v$ with $N = \begin{pmatrix}0&1\\0&0\end{pmatrix}$ and $M = \begin{pmatrix}0&0\\1&0\end{pmatrix}$. Then $x\cdot y = (-1)^{\lvert x\rvert\lvert y\rvert}y\cdot x$, all odd squares vanish, (i) holds ($1.8\times10^{-15}$), and (ii), (iii), (iv) **fail** with residuals $5.2$, $8.9$, $3.2$; the envelope fails the Jordan identity by $11.1$, against $10^{-14}$ for the models of the next section. The gap between "supercommutative with odd part squaring to zero" and *Jordan superalgebra* is exactly the module condition (ii) together with its linearisations (iii) and (iv).

## The Super-Symmetrised Product

**Theorem.** Let $A = A_0\oplus A_1$ be an associative superalgebra. Then $A$ with the product

$$
x\cdot y = \tfrac12\bigl(xy + (-1)^{\lvert x\rvert\lvert y\rvert}\,yx\bigr)
$$

is a Jordan superalgebra, written $A^+$. It is supercommutative, its even part is the Jordan algebra $A_0^+$ of the even associative subalgebra, and its even-odd product is the symmetrised one, $\tfrac12(xy+yx)$.

**Proof.** $G(A)$ with the product $(x\otimes u)(y\otimes v) = xy\otimes uv$ is associative, hence $G(A)^+$ is a Jordan algebra. And $G(A^+) = G(A)^+$: for homogeneous $x,x'\in A$ and $u,v\in\Lambda$ of the matching parity,

$$
\tfrac12\bigl[(x\otimes u)(x'\otimes v) + (x'\otimes v)(x\otimes u)\bigr]
= \tfrac12\bigl(xx'\otimes uv + x'x\otimes vu\bigr)
= \tfrac12\bigl(xx' + (-1)^{\lvert x\rvert\lvert x'\rvert}x'x\bigr)\otimes uv,
$$

using $vu = (-1)^{\lvert u\rvert\lvert v\rvert}uv$ with $\lvert u\rvert\equiv\lvert x\rvert$ and $\lvert v\rvert\equiv\lvert x'\rvert$. ∎

**Corollary (the pair an associative superalgebra supplies).** The same $A$ with the graded commutator $[x,y]_{\mathrm{gr}} = xy - (-1)^{\lvert x\rvert\lvert y\rvert}yx$ is a Lie superalgebra, $A^-$. The pair $(A^+, A^-)$ is the graded form of the pair $(A^{+}, A^{-})$ of a single associative algebra, and the even part of $A^-$ is $A_0^-$. Both products are read from one associative product and one grading; neither is a consequence of the other.

**Example (the trivially graded case).** For $J_1 = 0$, $G(J) = J\otimes\Lambda$ for a commutative associative $\Lambda$ and the definition is the ordinary Jordan identity: the trivially graded Jordan superalgebras are the Jordan algebras.

**Example (the square-zero odd part).** $J_0 = \mathbb R1$, $J_1 = V$ arbitrary, $1\cdot v = v$, $V\cdot V = 0$. Its envelope is $\mathbb R1\oplus(V\otimes\Lambda_{\mathrm{odd}})$ with square-zero odd ideal, a commutative associative algebra, hence a Jordan algebra; the superdimension is $(1\mid\dim V)$. This is the family that the physics series reaches by adjoining an odd mode with no odd-odd composition.

**Example (the symplectic odd-odd product).** $J_0 = \mathbb R1$, $J_1 = V$, $1\cdot v = v$, $v\cdot w = \omega(v,w)\,1$ with $\omega$ an alternating bilinear form. This is a Jordan superalgebra for every $V$ and every $\omega$: with the even part one-dimensional the four identities are scalar identities, (iii) reducing on both sides to $3\lambda^2\mu\,b$ and (iv) to $2\lambda^2\omega(b,d)\,1$. The $(1\mid2)$ member with $\omega = \begin{pmatrix}0&1\\-1&0\end{pmatrix}$ has envelope defect $3.6\times10^{-15}$. It is the graded form of the spin factor: in a Jordan algebra the spin factor has $v\circ w = \langle v,w\rangle 1$ for a symmetric form, and here the symmetric form is replaced by an alternating one, which is how the odd part squares to zero element by element.

## The Computed Models

The identity in the envelope was evaluated on random pairs $X, Y$ of the full envelope (all four Grassmann slots each) and the four identities (i)–(iv) on random homogeneous elements; the residuals are the largest entries.

| model | superdimension | $\dim G(J)$ | envelope Jordan defect | identity residuals (i)–(iv) |
|---|---|---|---|---|
| $(1\mid1)$, odd product zero | $1\mid1$ | $4$ | $3.6\times10^{-15}$ | $8.9\times10^{-16}$, $1.8\times10^{-15}$, $4.4\times10^{-16}$, $0$ |
| $(1\mid2)$, odd product zero | $1\mid2$ | $6$ | $3.6\times10^{-15}$ | $4.4\times10^{-16}$, $2.2\times10^{-16}$, $1.8\times10^{-15}$, $0$ |
| $(1\mid2)$, odd-odd $= v w'-w v'$ | $1\mid2$ | $6$ | $3.6\times10^{-15}$ | $3.6\times10^{-15}$, $8.9\times10^{-16}$, $8.9\times10^{-16}$, $3.6\times10^{-15}$ |
| $M_2(\mathbb R)^+$, checkerboard grading | $2\mid2$ | $8$ | $2.8\times10^{-14}$ | $1.4\times10^{-14}$, $1.1\times10^{-14}$, $8.9\times10^{-15}$, $2.1\times10^{-14}$ |
| $\mathrm{Cl}(1,3)^+$, the odd extension | $8\mid8$ | $32$ | $1.4\times10^{-13}$ | $9.8\times10^{-14}$, $6.1\times10^{-14}$, $9.6\times10^{-14}$, $1.6\times10^{-13}$ |
| $(2\mid2)$, $a\cdot v = (a_1N + a_2M)v$ of the Remark | $2\mid2$ | $8$ | $1.1\times10^{1}$ | $1.8\times10^{-15}$, (ii) $5.2$, (iii) $8.9$, (iv) $3.2$ |

In every model the odd-odd product is alternating and the odd square vanishes exactly (residual $0$): $b\cdot b = 0$ and $b\cdot d + d\cdot b = 0$. The checkerboard grading of $M_2(\mathbb R)$ is even $=$ diagonal, odd $=$ off-diagonal, and $M_2(\mathbb R)^+$ with it is a $(2\mid2)$ Jordan superalgebra whose even part is $\mathbb RI\oplus\mathbb R\sigma_z$ with the Jordan product, that is the Jordan algebra of the diagonal matrices.

## The Odd Extension of the Biquaternion Algebra

Let $A = \mathrm{Cl}(1,3)$, the Clifford algebra of signature $(1,3)$, with its $\mathbb Z/2$-grading by the number of vector factors. The even part is the biquaternion algebra $\mathbb B = M_2(\mathbb C)$ — the eight-dimensional algebra carries a central element $\omega = \gamma_0\gamma_1\gamma_2\gamma_3$ with $\omega^2 = -I$, so it is a complex algebra of complex dimension four — and the odd part has dimension eight and equals $\mathbb Bu$ for any vector $u$ of the generating space. This is the ambient algebra $A = \mathbb B\oplus\mathbb Bu$ of the odd extension of the physics series, with $u^2 = -e_t$ for a spacelike $u$.

**Proposition.** $A^+ = \mathrm{Cl}(1,3)^+$ is a Jordan superalgebra of superdimension $(8\mid8)$. Its even part is $A_0^+ = \mathbb B^+$, the complexification of the informational sector $H_2(\mathbb C)$; its odd part is $\mathbb Bu$; and the product of two odd elements is the alternating product $\tfrac12[s u, t u]$, which lies in the even part.

**Proof.** $A$ is an associative superalgebra, so $A^+$ is a Jordan superalgebra by the theorem. The even part of $A^+$ is $A_0^+$ with the symmetrised product of $\mathbb B$; as a real algebra $\mathbb B = M_2(\mathbb C)$ with its complex scalars, and the complex-bilinear extension of the symmetrised product on $H_2(\mathbb C)$ is the same product on the same space, so $\mathbb B^+ \cong H_2(\mathbb C)\otimes_{\mathbb R}\mathbb C$. For odd $su, tu$ the super-symmetrised product is $\tfrac12(sut u - tu s u)$ because the sign is $(-1)^{1\cdot1} = -1$. ∎

**Remark (dimensions are the check, not the proof).** $(8\mid8)$ is the superdimension of $A$ itself: the even part has the real dimension eight of $\mathbb B$, the odd part the real dimension eight of $\mathbb Bu$, and $G(A^+)$ has real dimension $2\cdot8 + 2\cdot8 = 32$. The envelope defect $1.4\times10^{-13}$ and the four identity residuals of the table are the computed part.

**Remark (not a grading: the sector split).** The two sectors $\mathbb B_\Psi\oplus\mathbb B_\Phi$ of the biquaternion algebra are not a $\mathbb Z/2$-grading of the associative product. A product of two Hermitian elements is Hermitian exactly when the two commute, and on random Hermitian pairs the anti-Hermitian part of the product is of size $2.2$; a product of two anti-Hermitian elements $(i h_1)(i h_2) = -h_1h_2$ has both a Hermitian and an anti-Hermitian part, of sizes $1.5$ and $1.0$ on random pairs. The sector decomposition is a Jordan/Lie decomposition of the same space, not a parity. The parity that makes a Jordan superalgebra of the biquaternions is the Clifford parity of the odd extension.

## The Place of the Models in the Classification

The classification of the simple finite-dimensional Jordan superalgebras over an algebraically closed field of characteristic zero is Kac's: the matrix superalgebras $M_{m,n}^+$, the superalgebras $Q(n)$, the superalgebras $J(n)$ and $JP(n)$ of a nondegenerate and of a degenerate bilinear form, the one-parameter family $D(t)$, and a finite exceptional series whose smallest member is the Kaplansky superalgebra $K_3$. The list is quoted, not verified; what is verified here is where the computed models sit.

**The matrix family.** For a graded space of even dimension $m$ and odd dimension $n$, the matrix superalgebra $M_{m,n}$ has even part $M_m(\mathbb R)\oplus M_n(\mathbb R)$ and odd part the two rectangular blocks. The super-symmetrised product $M_{m,n}^+$ has superdimension $(m^2+n^2\mid 2mn)$: $M_{1,1}^+$ is the checkerboard-graded $M_2(\mathbb R)$ of the table, and $M_{2,1}^+$, $M_{2,2}^+$ have superdimensions $(5\mid4)$ and $(8\mid8)$. The four identities hold on all three to $2.2\times10^{-15}$ and the envelope identity to $3.6\times10^{-15}$, $1.4\times10^{-14}$, $1.4\times10^{-14}$.

**The Kaplansky superalgebra.** The $(1\mid2)$ model with the alternating odd-odd product is $K_3$: $J_0 = \mathbb R1$, $J_1 = V$ of dimension two, $1\cdot v = v$, $v\cdot w = \omega(v,w)1$ with $\omega$ the nondegenerate alternating form; the total dimension is three, which is the index. It is simple by the definition: the even part is $\mathbb R1$, so a graded ideal containing a nonzero even element contains $1$, and a graded ideal containing a nonzero odd $v$ contains $v\cdot w = \omega(v,w)1\neq0$ for a suitable $w$ and then $1$.

**The alternating family in every dimension.** The $(1\mid n)$ model with an alternating form $\omega$ is a Jordan superalgebra in every dimension $n$: $J_0 = \mathbb R1$, $J_1 = V$ of dimension $n$, $1\cdot v = v$, $v\cdot w = \omega(v,w)1$; the four identities hold to $1.1\times10^{-14}$ on $n=2,4,6$ and the Grassmann envelope satisfies the Jordan identity to $7.1\times10^{-15}$ there. A graded ideal is $0$, the line $\mathbb R1$, a subspace $I_1\subseteq V$, or all of $J$; the line $\mathbb R1$ is not an ideal because $1\cdot v = v$, and $I_1$ is an ideal exactly when $\omega(I_1,V)=0$: for $v\in I_1$ and any $w\in V$ the product $v\cdot w = \omega(v,w)1$ must lie in $I_1$, hence in $I_1\cap\mathbb R1 = 0$, so $\omega(v,w)=0$. So the model is simple exactly when $\omega$ is nondegenerate, which forces $n$ even: the alternating members are the simple Jordan superalgebras of superdimension $(1\mid n)$ carried by the bilinear-form family of the quoted list, $K_3$ being the member $n=2$. For odd $n$ every alternating form degenerates, its radical is a graded ideal, and the model is not simple. The derivation algebra is $\mathfrak{sp}(V,\omega)$, of dimension $n(n+1)/2$ — computed $3$, $10$, $21$ for $n=2,4,6$ — and there are no odd derivations: $D(1)=0$, because $Dv = D(v\cdot1) = Dv\cdot1+v\cdot D1$ gives $v\cdot D1 = 0$ for all $v$, and $D\lvert_V$ preserves $\omega$, because $D(v\cdot w) = \omega(Dv,w)+\omega(v,Dw)$.

**A symmetric form is not a Jordan superalgebra.** The same family with a nondegenerate *symmetric* form $g$ in place of $\omega$ is not a Jordan superalgebra: $v\cdot w = w\cdot v$ violates supercommutativity in the odd part, and the homogeneous identity (iv) is violated as well, by a quantity of size $27$ on random homogeneous elements, while (i)–(iii) hold to $3.6\times10^{-15}$. A graded spin factor needs the alternating form; the ungraded one has the symmetric form.

**The degenerate member.** The square-zero $(1\mid n)$ family is the same with $\omega = 0$; it is not simple, since $J_1$ is a graded ideal with $J_1\cdot J_1=0$.

**The families beyond the matrix one.** Models for the remaining entries of the quoted list were built and computed. Each is defined here, so the table is readable without the reference. The bilinear-form model $(m,n)^+$ has $J_0 = \mathbb R1\oplus V_0$ with $V_0$ of dimension $m$ carrying a symmetric form $b$, and $J_1 = V_1$ of dimension $n$ carrying an alternating form $\omega$, with $1\cdot x = x$, $v\cdot v' = b(v,v')1$, $w\cdot w' = \omega(w,w')1$ and $V_0\cdot V_1 = 0$; its superdimension is $(1+m\mid n)$, and $m=0$ is the alternating family of the previous paragraph, $K_3$ at $n=2$. The model $q(n)^+$ has $J_0 = J_1 = M_n$ with $x\cdot y = \tfrac12(xy + (-1)^{\lvert x\rvert\lvert y\rvert}yx)$; the model $p(n)^+$ is the subalgebra of $M_{n,n}^+$ with $J_0 = \{\operatorname{diag}(A,A^{T})\}$ and $J_1$ the off-diagonal blocks with the upper block symmetric and the lower block skew; the model $D(t)$ has $J_0 = \mathbb Re_1\oplus\mathbb Re_2$ and $J_1 = \mathbb Ru_1\oplus\mathbb Ru_2$ with $e_i\cdot e_i = e_i$, $e_i\cdot u_j = \tfrac12u_j$, $u_1\cdot u_2 = e_1 + te_2$, $u_i\cdot u_i = 0$; the non-unital Kaplansky model $K$ is the one of the previous paragraph ($a^2 = a$, $a\cdot\xi_i = \tfrac12\xi_i$, $\xi_1\cdot\xi_2 = a$); and the degenerate-form model $JP(0,n)$ lives on the exterior algebra, $J = \Lambda(\mathbb R^n)\oplus\eta\Lambda(\mathbb R^n)$ with $(a+\eta b)\cdot(c+\eta e) = a\wedge c + \sum_i\partial_i b\,\partial_i e + \eta\bigl(b\wedge c + (-1)^{\lvert a\rvert}a\wedge e\bigr)$, of superdimension $2^n\mid2^n$.

**Proposition (the Kac families, computed).** On the models below the four identities hold to at most $1.4\times10^{-13}$, the derivation superalgebra is computed by the linearized derivation equations and the super TKK algebra by the formula of the next section; the last column is the largest of the six residuals of the graded Jacobi identity, and the column before it is the fixed superdimension of the sign star $\sigma(x)=(-1)^{\lvert x\rvert}x$, an automorphism of every model with residual $0$ ($J^{\sigma}=J_0$); the other stars of the models are in §*Involutions and Fixed Subalgebras*.

| model | $\operatorname{sdim}J$ | $\operatorname{sdim}\operatorname{Der}(J)$ | $\operatorname{sdim}\mathfrak g(J)$ | $\dim\mathfrak g(J)$ | $J^{\sigma}$ (sign star) | Jacobi |
|---|---|---|---|---|---|---|
| $(0,2)^+ = K_3$ | $1\mid2$ | $3\mid0$ | $6\mid6$ | $12$ | $1\mid0$ | $5.3\times10^{-15}$ |
| $(0,4)^+$ | $1\mid4$ | $10\mid0$ | $13\mid12$ | $25$ | $1\mid0$ | $2.1\times10^{-14}$ |
| $(1,2)^+$ | $2\mid2$ | $3\mid2$ | $9\mid8$ | $17$ | $2\mid0$ | $5.6\times10^{-15}$ |
| $(2,2)^+$ | $3\mid2$ | $4\mid4$ | $13\mid10$ | $23$ | $3\mid0$ | $1.6\times10^{-13}$ |
| $(1,4)^+$ | $2\mid4$ | $10\mid4$ | $16\mid16$ | $32$ | $2\mid0$ | $2.0\times10^{-14}$ |
| $(2,4)^+$ | $3\mid4$ | $11\mid8$ | $20\mid20$ | $40$ | $3\mid0$ | $7.5\times10^{-14}$ |
| $p(2)^+$ | $4\mid4$ | $4\mid4$ | $16\mid16$ | $32$ | $4\mid0$ | $7.1\times10^{-15}$ |
| $q(2)^+$ | $4\mid4$ | $3\mid4$ | $15\mid16$ | $31$ | $4\mid0$ | $1.5\times10^{-14}$ |
| $p(3)^+$ | $9\mid9$ | $9\mid9$ | $36\mid36$ | $72$ | $9\mid0$ | $1.3\times10^{-13}$ |
| $q(3)^+$ | $9\mid9$ | $8\mid9$ | $35\mid36$ | $71$ | $9\mid0$ | $9.1\times10^{-14}$ |
| $D(1)$ | $2\mid2$ | $3\mid2$ | $9\mid8$ | $17$ | $2\mid0$ | $3.0\times10^{-14}$ |
| $D(2)$ | $2\mid2$ | $3\mid2$ | $9\mid8$ | $17$ | $2\mid0$ | $1.1\times10^{-13}$ |
| $D(-1)$ | $2\mid2$ | $3\mid2$ | $9\mid8$ | $17$ | $2\mid0$ | $5.3\times10^{-15}$ |
| $K$ | $1\mid2$ | $3\mid2$ | $6\mid8$ | $14$ | $1\mid0$ | $1.4\times10^{-14}$ |
| $JP(0,1)$ | $2\mid2$ | $3\mid2$ | $9\mid8$ | $17$ | $2\mid0$ | $8.0\times10^{-15}$ |
| $JP(0,2)$ | $4\mid4$ | $4\mid4$ | $16\mid16$ | $32$ | $4\mid0$ | $1.4\times10^{-13}$ |

Every line satisfies $\operatorname{sdim}\mathfrak g(J) = 3\operatorname{sdim}J + \operatorname{sdim}\operatorname{Der}(J)$. The superdimension of $K_3$ is $(1\mid2)$ and its derivation algebra is purely even of dimension $\dim\mathfrak{sp}_2 = 3$, as for the alternating family at $n=2$; the two models $K$ and $K_3$ differ in the action of the even part ($a\cdot\xi_i = \tfrac12\xi_i$ against $1\cdot v = v$) and in the odd derivations ($3\mid2$ against $3\mid0$). The exceptional member is realized. On $K_{10}=\mathbb R1\oplus(K_3\otimes K_3)$ with
$$
1\cdot(x\otimes y)=x\otimes y,\qquad (x\otimes y)\cdot(z\otimes t)=(-1)^{\lvert y\rvert\lvert z\rvert}\Bigl(xz\otimes yt-\tfrac34(x\mid z)(y\mid t)\,1\Bigr),
$$
where $(\,\mid\,)$ is the supersymmetric form of $K_3$ with $(a\mid a)=\tfrac12$ and $(v\mid w)$ the skew form on the odd part, the superalgebra has superdimension $6\mid4$ and is the ten-dimensional Kac superalgebra. The four identities hold to $1.4\times10^{-14}$, the envelope identity to $2.8\times10^{-14}$, $\operatorname{sdim}\operatorname{Der}(K_{10})=6\mid4$, $\operatorname{sdim}\mathfrak g(K_{10})=24\mid16$, $\dim\mathfrak g(K_{10})=40$, the fixed superdimension of the sign star is $6\mid0$ and the super-Jacobi residual is $1.4\times10^{-14}$. The trace term $-\tfrac34(x\mid z)(y\mid t)$ is the whole difference from the attempt of the third pass, which had the same space without it and violated (i), (iii) and (iv) by $45.3$, $14.0$ and $22.4$.

**The matrix family, computed up to $m+n=6$.**

| model | $\operatorname{sdim}J$ | $\operatorname{sdim}\operatorname{Der}(J)$ | $\operatorname{sdim}\mathfrak g(J)$ | $\dim\mathfrak g(J)$ | $J^{\sigma}$ (sign star) | Jacobi |
|---|---|---|---|---|---|---|
| $M_{1,1}^+$ | $2\mid2$ | $3\mid2$ | $9\mid8$ | $17$ | $2\mid0$ | $3.1\times10^{-14}$ |
| $M_{2,1}^+$ | $5\mid4$ | $4\mid4$ | $19\mid16$ | $35$ | $5\mid0$ | $1.1\times10^{-14}$ |
| $M_{2,2}^+$ | $8\mid8$ | $7\mid8$ | $31\mid32$ | $63$ | $8\mid0$ | $2.6\times10^{-14}$ |
| $M_{3,1}^+$ | $10\mid6$ | $9\mid6$ | $39\mid24$ | $63$ | $10\mid0$ | $1.5\times10^{-14}$ |
| $M_{1,4}^+$ | $17\mid8$ | $16\mid8$ | $67\mid32$ | $99$ | $17\mid0$ | $5.3\times10^{-14}$ |
| $M_{2,3}^+$ | $13\mid12$ | $12\mid12$ | $51\mid48$ | $99$ | $13\mid0$ | $8.2\times10^{-14}$ |
| $M_{3,2}^+$ | $13\mid12$ | $12\mid12$ | $51\mid48$ | $99$ | $13\mid0$ | $9.5\times10^{-14}$ |
| $M_{3,3}^+$ | $18\mid18$ | $17\mid18$ | $71\mid72$ | $143$ | $18\mid0$ | $8.2\times10^{-14}$ |

Every line satisfies $\operatorname{sdim}\mathfrak g=3\operatorname{sdim}J+\operatorname{sdim}\operatorname{Der}$, and the derivation superdimension follows $\operatorname{sdim}\operatorname{Der}(M_{m,n}^+)=(m^2+n^2-1\mid 2mn)$ for $(m,n)\ne(1,1)$, with $3\mid2$ at $(1,1)$; the sign star fixes $m^2+n^2\mid0$ and the supertranspose (an automorphism of order four with square the sign star) fixes $\tfrac{m(m+1)}2+\tfrac{n(n+1)}2\mid0$ (§*Involutions and Fixed Subalgebras*).

**The names of the entries.** The superalgebra of a nondegenerate supersymmetric bilinear superform — $J_0=\mathbb R1\oplus V_0$ with a symmetric form, $J_1=V_1$ with an alternating form, $V_0\perp V_1$ — is the family $(m,n)^+$ with $m=\dim V_0$, $n=\dim V_1$; the symmetric form sits on the even slot and the alternating form on the odd slot, and a symmetric form on the odd slot is exactly the model that is not a Jordan superalgebra (supercommutativity fails; identity (iv) fails by $27$). The degenerate member $JP(0,n)=\Lambda(\mathbb R^n)\oplus\eta\Lambda(\mathbb R^n)$ is the Kantor superalgebra, the case missed in the quoted list and added by Kantor. The exceptional member is $K_{10}$. With these, every entry of the quoted list has a computed model.

## The Super Tits–Kantor–Koecher Construction

**Definition.** Let $J$ be a unital Jordan superalgebra and let $\operatorname{Der}(J)$ be its derivation superalgebra, the linear maps $D$ of parity $\epsilon$ with $D(x\cdot y) = Dx\cdot y + (-1)^{\epsilon\lvert x\rvert}x\cdot Dy$. The **super Tits–Kantor–Koecher algebra** is
$$
\mathfrak g(J) = J^+\oplus\mathfrak g_0\oplus J^-,\qquad \mathfrak g_0 = L(J)\oplus\operatorname{Der}(J),
$$
where $J^\pm$ are two copies of $J$ with $\lvert x^\pm\rvert = \lvert x\rvert$ and $L_x$ is the multiplication by $x$, of parity $\lvert x\rvert$. The three summands are the pieces of degree $+1$, $0$, $-1$ of a $\mathbb Z$-grading.

**Bracket.** With $[L_x,L_y]_s = L_xL_y - (-1)^{\lvert x\rvert\lvert y\rvert}L_yL_x$, the non-zero brackets are
$$\begin{aligned}
[x^+,y^-]_s &= \bigl(L_{x\cdot y},\ [L_x,L_y]_s\bigr), & [x^+,y^+]_s &= 0,\qquad [x^-,y^-]_s = 0,\\
[L_a,x^+]_s &= (a\cdot x)^+,\qquad [L_a,x^-]_s = -(a\cdot x)^-,\\
[D,x^\pm]_s &= (Dx)^\pm,\qquad [D,L_a]_s = L_{Da},
\end{aligned}$$
with $[D,E]_s$ the commutator of two derivations as operators. The two entries of $[x^+,y^-]_s$ carry the same sign: on the models the relative sign is forced (the opposite relative sign leaves a residual of $29$ on $K_3$ and $9$ on $M_{1,1}^+$), while the overall sign of the middle bracket is a convention, changed by $x^+\mapsto -x^+$.

**Proposition (closure).** $[L_a,L_b]_s\in\operatorname{Der}(J)$ and $[D,L_a]_s = L_{Da}$; so $\mathfrak g_0$ is a Lie superalgebra and $\mathfrak g(J)$ is closed under the bracket. The derivation property of $[L_a,L_b]_s$ was checked on the six models, residual $2.2\times10^{-16}$ on $K_3$ and at most $1.6\times10^{-14}$ on $\mathrm{Cl}(1,3)^+$.

**Theorem (the super-Jacobi identity).** On the six models the graded Jacobi identity
$$
(-1)^{\lvert X\rvert\lvert Z\rvert}[X,[Y,Z]_s]_s + (-1)^{\lvert X\rvert\lvert Y\rvert}[Y,[Z,X]_s]_s + (-1)^{\lvert Y\rvert\lvert Z\rvert}[Z,[X,Y]_s]_s = 0
$$
holds for homogeneous arguments in all eight parity triples:

| $J$ | $\operatorname{sdim}J$ | $\operatorname{sdim}\operatorname{Der}(J)$ | $\operatorname{sdim}\mathfrak g(J)$ | $\dim\mathfrak g(J)$ | super-Jacobi residual |
|---|---|---|---|---|---|
| $(1\mid2)$, square-zero | $1\mid2$ | $4\mid0$ | $7\mid6$ | $13$ | $1.8\times10^{-15}$ |
| $K_3$ | $1\mid2$ | $3\mid0$ | $6\mid6$ | $12$ | $3.6\times10^{-15}$ |
| $M_{1,1}^+$ | $2\mid2$ | $3\mid2$ | $9\mid8$ | $17$ | $3.3\times10^{-14}$ |
| $M_{2,1}^+$ | $5\mid4$ | $4\mid4$ | $19\mid16$ | $35$ | $8.9\times10^{-15}$ |
| $M_{2,2}^+$ | $8\mid8$ | $7\mid8$ | $31\mid32$ | $63$ | $2.2\times10^{-14}$ |
| $M_{3,1}^+$ | $10\mid6$ | $9\mid6$ | $39\mid24$ | $63$ | $1.5\times10^{-14}$ |
| $M_{1,4}^+$ | $17\mid8$ | $16\mid8$ | $67\mid32$ | $99$ | $5.3\times10^{-14}$ |
| $M_{2,3}^+$ | $13\mid12$ | $12\mid12$ | $51\mid48$ | $99$ | $8.2\times10^{-14}$ |
| $M_{3,3}^+$ | $18\mid18$ | $17\mid18$ | $71\mid72$ | $143$ | $8.2\times10^{-14}$ |
| $K_{10}$ | $6\mid4$ | $6\mid4$ | $24\mid16$ | $40$ | $1.4\times10^{-14}$ |
| $\mathrm{Cl}(1,3)^+$ | $8\mid8$ | $7\mid8$ | $31\mid32$ | $63$ | $1.6\times10^{-13}$ |

**Corollary (the dimension formula).** For a unital $J$ the map $x\mapsto L_x$ is injective, so $L(J)$ is a copy of $J$ and
$$
\operatorname{sdim}\mathfrak g(J) = 3\operatorname{sdim}J + \operatorname{sdim}\operatorname{Der}(J),\qquad \dim\mathfrak g(J) = 3\dim J + \dim\operatorname{Der}(J).
$$

**The small case $K_3$.** $\operatorname{Der}(K_3)$ is $\mathfrak{sl}_2$, purely even, of dimension three: $D(1)=0$ and $D\lvert_V$ preserves $\omega$, and there are no odd derivations. So the even part of $\mathfrak g(K_3)$ is six-dimensional: that $\mathfrak{sl}_2$, and the span of $L_1$, $1^+$, $1^-$, in which $[L_1,1^+]_s = 1^+$, $[L_1,1^-]_s = -1^-$ and $[1^+,1^-]_s = L_1$ — a second $\mathfrak{sl}_2$. The two commute: $[D,1^\pm]_s = (D1)^\pm = 0$ and $[D,L_1]_s = L_{D1} = 0$, since a derivation vanishes on $1$. Hence $\mathfrak g(K_3)_0\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$. Computed on the two factors: the Killing form of $\operatorname{Der}(K_3)$ in the derivation basis has inertia $(2,1)$, and that of $\operatorname{span}(L_1,1^+,1^-)$ has inertia $(2,1)$ as well, so both factors are the split form: $\mathfrak g(K_3)_0\cong\mathfrak{so}(2,1)\oplus\mathfrak{sp}(2,\mathbb R)$. The odd part is a module of type $3\otimes2$: under $\operatorname{Der}$ it is three copies of the doublet (the Casimir is $0.375$ on all six dimensions, and the Cartan $\sqrt2\,D_0$ has eigenvalues $\pm1$ three times), and under $\operatorname{span}(L_1,1^+,1^-)$ it is two copies of the triplet (Casimir $1$ on all six, $L_1$ eigenvalues $1,0,-1$ twice). The even part and the odd module are therefore those of $\mathfrak{osp}(3\mid2)$ over $\mathbb C$ and, over $\mathbb R$, those of the form with split even part, $\mathfrak{osp}(2,1\mid2)$; the bracket-level isomorphism over $\mathbb C$ is exhibited in the next proposition. For the square-zero model $\operatorname{Der}$ is $\mathfrak{gl}(V)$ with $\dim V = 2$, the even derivations acting on $V$ arbitrarily.

**Proposition (the isomorphism with $\mathfrak{osp}(3\mid2)$).** Over $\mathbb C$, $\mathfrak g(K_3)\cong\mathfrak{osp}(3\mid2)$ as graded Lie superalgebras. The map is read off the two weight decompositions, for the Cartan pairs $(H,L_1)$ and $(h_{\mathrm{sp}},h_{\mathrm{so}})$: the derivation $\mathfrak{sl}_2$, with Cartan $H$, is sent onto the symplectic factor $\mathfrak{sp}_2$, with Cartan $h_{\mathrm{sp}}$; the $\mathfrak{sl}_2 = \operatorname{span}(L_1,1^+,1^-)$ onto the orthogonal factor $\mathfrak{so}_3$, with Cartan $h_{\mathrm{so}}$; and each odd weight vector onto the odd weight vector of the same weight, so that the odd part is $3\otimes2$ with the doublet $V=J_1$ of $\operatorname{Der}(K_3)$. The two weight sets coincide: even $(\pm2,0)$, $(0,\pm1)$ and $(0,0)$ twice; odd $(\pm1,\pm1)$ and $(\pm1,0)$, each once. The scalings of the weight vectors are the nonzero complex numbers fixed by the structure constants; the resulting map is invertible on the even and on the odd part, $\det = -\tfrac{1}{\sqrt2}$ and $-1$, and $\digamma_{\mathrm{map}}([x,y]_s) = [\digamma_{\mathrm{map}} x,\digamma_{\mathrm{map}} y]_s$ on all $84$ non-zero structure constants to $5.1\times10^{-15}$ and on random homogeneous pairs to $1.9\times10^{-14}$; the super-Jacobi identity in the $\mathfrak{osp}(3\mid2)$ basis holds to $1.4\times10^{-14}$.

**Reduction.** For a trivially graded Jordan algebra the definition above is that of *The Tits–Kantor–Koecher Construction of a Spin Factor*: the brackets are its brackets, $\operatorname{Der}(J)$ is in degree zero, and the super-Jacobi identity is its Jacobi identity. The graded construction contains the ungraded one.

**Theorem (the super-Jacobi identity for an arbitrary Jordan superalgebra).** Let $J$ be a unital Jordan superalgebra over a field of characteristic $\ne2$. Then the bracket of $\mathfrak g(J)$ satisfies the graded Jacobi identity.

*Proof.* The identity reduces to four operator identities: (a) $[L_a,L_b]_s\in\operatorname{Der}(J)$; (b) the defining actions $[L_a,x^\pm]_s=\pm(a\cdot x)^\pm$, $[D,x^\pm]_s=(Dx)^\pm$ and $[D,L_a]_s=L_{Da}$; (c) the compatibility
$$
[L_a,x\square y]_s=(a\cdot x)\square y-(-1)^{\lvert a\rvert\lvert x\rvert}x\square(a\cdot y);
$$
and (d) the graded symmetry of the triple product,
$$
(y\square z)x=(-1)^{\lvert x\rvert\lvert y\rvert+\lvert y\rvert\lvert z\rvert+\lvert z\rvert\lvert x\rvert}(x\square z)y.
$$
(d) is a formal consequence of supercommutativity (checked on all eight parity triples, residual $0$); (b) is the definition of the actions and of a derivation; the case of three elements of $\mathfrak g_0$ is the Jacobi identity of $\operatorname{End}(J)$. The two identities (a) and (c) are degree-$4$ multilinear identities of the super Jordan algebra. They were verified in the free supercommutative nonassociative algebra: for each of the $16$ parity assignments the degree-$4$ multilinear component has dimension $15$; the four vectors obtained by choosing which of the four labels occupies the $Y$-slot in the Grassmann-envelope identity $(X^2\cdot Y)\cdot X=X^2\cdot(Y\cdot X)$ (with a distinct odd Grassmann generator for each odd label, the $X$-slots summed) span a $4$-dimensional subspace; and both (a) and (c) lie in that subspace exactly (rational arithmetic, residual $0$). The same computation modulo a prime: for $p=3,5,7$ and each of the $16$ parity assignments the four vectors still span a $4$-dimensional space and both (a) and (c) lie in it; modulo $2$ the span is zero in all sixteen cases (the linearised identity has even coefficients) while (a) and (c) do not lie in it, and the theorem fails in characteristic $2$: the commutative unital algebra over $\mathbb F_2$ with basis $1,x,y$, $x^2=1+x$, $y^2=y$, $xy=0$ satisfies the Jordan identity $(X^2\cdot Y)\cdot X=X^2\cdot(Y\cdot X)$ on all $64$ pairs but $[L_x,L_y]\notin\operatorname{Der}$ (at $x$: $[L_x,L_y]\cdot(1+x)=y$ while $[L_x,L_y]\cdot(x)\circ x+x\circ[L_x,L_y]\cdot(x)=0$); taken with zero odd part it is a Jordan superalgebra over $\mathbb F_2$ whose $\mathfrak g(J)$ is not a Lie superalgebra. Hence the residuals on the models above, at most $1.6\times10^{-13}$, are a check of the arithmetic, not the proof: the super-Jacobi identity holds for every unital Jordan superalgebra in characteristic $\ne2$. ∎

## The Super Jordan Triple Product and Tripotents

**Definition.** On a Jordan superalgebra the graded triple product is the coefficient operation of the Grassmann envelope: for homogeneous $x,y,z$ and Grassmann monomials $u,v,w$ of the matching parities (a fresh odd generator in each odd slot, so that $uvw\neq0$),
$$
\{x\otimes u,\ y\otimes v,\ z\otimes w\} = \{x,y,z\}\otimes uvw,
$$
where the bracket on the left is the ungraded triple product $(X\circ Y)\circ Z+(Y\circ Z)\circ X-(X\circ Z)\circ Y$ of the envelope. With $p=\lvert x\rvert$, $q=\lvert y\rvert$, $r=\lvert z\rvert$,
$$
\{x,y,z\} = (x\cdot y)\cdot z + (-1)^{p(q+r)}(y\cdot z)\cdot x - (-1)^{r(p+q)}(z\cdot x)\cdot y.
$$
By supercommutativity the right side equals the super TKK middle-element action $(x\square y)z = (x\cdot y)\cdot z + x\cdot(y\cdot z) - (-1)^{pq}y\cdot(x\cdot z)$ of the preceding section: the two collected forms differ by $0$ on $K_3$, $M_{1,1}^+$, $M_{2,1}^+$ and $M_{2,2}^+$ and by $7.1\times10^{-15}$ on $\mathrm{Cl}(1,3)^+$. For a trivially graded $J$ this is the Jordan triple product $\{x,y,z\} = (x\circ y)\circ z + (y\circ z)\circ x - (x\circ z)\circ y$ of *The Lie–Jordan Decomposition of a Bilinear Product and the Jordan Triple System*.

**Proposition (graded symmetry).** $\{x,y,z\} = (-1)^{pq+qr+rp}\{z,y,x\}$. Residuals over the eight parity triples: $0$ on the square-zero model and on $M_{1,1}^+$, $M_{2,1}^+$, $M_{2,2}^+$; $2.2\times10^{-16}$ on $K_3$ and $8.9\times10^{-15}$ on $\mathrm{Cl}(1,3)^+$.

**Proposition (the unit).** For a unit $1\in J_0$ and homogeneous $x,y$,
$$
\{x,1,y\} = x\cdot y
$$
for every parity pair. Residual $0$ on the square-zero model and on $M_{1,1}^+$, $M_{2,1}^+$, $M_{2,2}^+$; $2.2\times10^{-16}$ on $K_3$ and $1.8\times10^{-15}$ on $\mathrm{Cl}(1,3)^+$.

**Remark (odd elements are never tripotents).** For odd $x$ the three terms of the definition are $(x\cdot x)\cdot x$ with signs $+1,+1,-1$, so $\{x,x,x\} = (x\cdot x)\cdot x = 0$ because $x\cdot x = 0$ by supercommutativity; an odd element is a tripotent only if it is $0$. Every tripotent lies in the even part, and an even idempotent satisfies $\{e,e,e\} = e$.

**Example ($K_3$).** For $e = \lambda 1$ in the even part, $\{e,e,e\} = \lambda^3 1$: $\{1,1,1\} = 1$, $\{-1,-1,-1\} = -1$, $\{2,2,2\} = 8\neq 2$, $\{0,0,0\} = 0$. The tripotents of $K_3$ are $0$, $1$, $-1$.

**Theorem (the graded Jordan triple identity).** For homogeneous $x,y,u,v,w$ of parities $p,q,s,t,h$,
$$
\{x,y,\{u,v,w\}\} = \{\{x,y,u\},v,w\} - (-1)^{pq+s(p+q)}\{u,\{y,x,v\},w\} + (-1)^{(p+q)(s+t)}\{u,v,\{x,y,w\}\}.
$$
The identity is the coefficient form of the ungraded triple identity of the envelope; for even arguments the three signs are $+,-,+$, the ungraded identity. Residuals on the six models: $8.9\times10^{-16}$ (square-zero), $1.1\times10^{-14}$ ($K_3$), $6.7\times10^{-16}$ ($M_{1,1}^+$), $4.6\times10^{-15}$ ($M_{2,1}^+$), $4.0\times10^{-15}$ ($M_{2,2}^+$), $1.7\times10^{-13}$ ($\mathrm{Cl}(1,3)^+$). The signs are fixed by the envelope: the product with the signs collected differently, $(x\cdot y)\cdot z + (-1)^{(p+q)r}(y\cdot z)\cdot x - (z\cdot x)\cdot y$, which agrees with the envelope product on even triples, fails the identity by $19$ on $K_3$ and $3.7$ on $M_{1,1}^+$.

## Involutions and Fixed Subalgebras

**Definition.** A $\ast$-structure of a Jordan superalgebra is a parity-preserving involution $\sigma$ which is an automorphism; by supercommutativity this is the same as $\sigma(x\cdot y) = (-1)^{\lvert x\rvert\lvert y\rvert}\sigma y\cdot\sigma x$, the star condition of a superalgebra. The fixed subspace $J^\sigma$ is a subalgebra, hence a Jordan superalgebra.

**Proposition (anti-automorphisms are not stars).** Let $A$ be an associative superalgebra and $\sigma$ a parity-preserving anti-automorphism of $A$, $\sigma(xy) = \sigma(y)\sigma(x)$. Then $\sigma$ is an automorphism of $A^+$ on the even part and reverses the sign of the odd-odd product: for odd $x,y$, $\sigma(x\cdot y) = -\sigma x\cdot\sigma y$. So $\sigma$ is a $\ast$-structure of $A^+$ only when the odd-odd product vanishes. Verified: the transpose on $M_{m,n}^+$ has residual $0$ on the even part and on the mixed pairs and $2.0$, $6.4$, $7.4$ on the odd-odd pairs for $M_{1,1}^+$, $M_{2,1}^+$, $M_{2,2}^+$; the reversion and the Clifford conjugation on $\mathrm{Cl}(1,3)^+$ have residual $8.9\times10^{-16}$ and $4.4\times10^{-16}$ on the pairs with an even argument and $7.7$, $8.3$ on the odd-odd pairs.

**The supertranspose.** Let $\sigma$ be the transpose of $M_{m,n}$ with the sign $-1$ on one of the two odd blocks: on block matrices, $\sigma\begin{pmatrix}a&b\\c&d\end{pmatrix} = \begin{pmatrix}a^T&c^T\\-b^T&d^T\end{pmatrix}$. Then $\sigma$ is an automorphism of $M_{m,n}^+$, with residual $0$ on all parity pairs for $M_{1,1}^+$, $M_{2,1}^+$, $M_{2,2}^+$, $M_{3,1}^+$; it is **not** an involution: $\sigma^2=\varepsilon$ is the sign star, $\sigma$ has order four, and its eigenvalues on the odd part are $\pm i$, all of them (computed for $M_{1,1}^+$, $M_{2,1}^+$, $M_{2,2}^+$, $M_{3,1}^+$). Its fixed subalgebra (the $+1$ eigenspace) has superdimension $\bigl(\tfrac{m(m+1)}{2}+\tfrac{n(n+1)}{2}\mid 0\bigr)$: $(2\mid0)$, $(4\mid0)$, $(6\mid0)$; the even part is the block-diagonal symmetric matrices and no odd element is fixed. The same holds for $\varepsilon\sigma=\sigma^3$; no product of the supertranspose with the sign star is an involution, while products with general inner maps are treated below.

**The inner involutions of $M_{m,n}^+$.** Let $H=(\operatorname{GL}_m\times\operatorname{GL}_n)/\mathbb C^*$, the pairs $(g,h)$ modulo simultaneous scalar multiplication; the inner automorphisms are $\digamma_{\mathrm{map}}_{g,h}(a,d,b,c)=(gag^{-1},hdh^{-1},gbh^{-1},hcg^{-1})$. The pairs $(\lambda I_m,I_n)$ are a one-parameter subgroup of $H$ (not trivial: the class of $(\lambda I_m,I_n)$ is trivial only at $\lambda=1$); they act trivially on the even part and by $(b,c)\mapsto(\lambda b,\lambda^{-1}c)$ on the odd part, which preserves both products because $\lambda\lambda^{-1}=1$. This scalar subgroup is used in the orbit computation of [Jordan Real Forms and the Descent](jordan-real-forms-and-the-descent.html), §*The Star of the Odd Extension and Its Fixed Even Part* — the stabilizer of an even conjugation acts on the odd extensions through it and through the supertranspose. An element $\digamma_{\mathrm{map}}_{g,h}$ is an involution iff there is a scalar $\lambda$ with $g^{2}=\lambda I_m$ and $h^{2}=\lambda I_n$ (the scalar is the same because the quotient is by simultaneous scalars). Scaling $(g,h)$ changes $\lambda$ by $\mu^{2}$, so only the sign of $\lambda$ matters.

- $\lambda=+1$: $g$ and $h$ are involutions; after conjugation they are diagonal with $k$, $l$ eigenvalues $+1$ and the rest $-1$, and the fixed superdimension is
$$
\bigl(k^{2}+(m-k)^{2}+l^{2}+(n-l)^{2}\ \big|\ 2\bigl(kl+(m-k)(n-l)\bigr)\bigr),
$$
with the classes $(k,l)\sim(m-k,n-l)$ (simultaneous multiplication by $-1$). The identity is $(m,n)$ (equivalently $(0,0)$) with $(m^{2}+n^{2}\mid2mn)$; the sign star is $(m,0)$ with $(m^{2}+n^{2}\mid0)$, so the sign star is inner, $\varepsilon=\digamma_{\mathrm{map}}_{I,-I}$.
- $\lambda=-1$: $g^{2}=-I_m$, $h^{2}=-I_n$, possible only when $m$ and $n$ are even; all complex structures are conjugate in $\operatorname{GL}$, so there is one class, with fixed superdimension
$$
\bigl(\tfrac{m^{2}+n^{2}}2\ \big|\ mn\bigr).
$$
The values computed with automorphism residual $0$ on $M_{1,1}^+$, $M_{2,1}^+$, $M_{2,2}^+$, $M_{3,1}^+$ are $(2\mid2)$, $(2\mid0)$; $(5\mid4)$, $(5\mid0)$, $(3\mid2)$; $(8\mid8)$, $(6\mid4)$, $(4\mid4)$, $(8\mid0)$; $(10\mid6)$, $(10\mid0)$, $(6\mid4)$, $(6\mid2)$, matching the formula.

**The full automorphism group and the outer involutions.** For $(m,n)\ne(1,1)$ the group is $\operatorname{Aut}(M_{m,n}^+)=K\cup K\sigma$, with $\sigma$ the supertranspose and $K=H$ when $m\ne n$, $K=H\cup\operatorname{Ad}_P H$ when $m=n$, where $P=\begin{pmatrix}0&I_n\\I_n&0\end{pmatrix}$ is an invertible odd matrix (odd invertible matrices exist only when $m=n$). Indeed the even part is $M_m^+\oplus M_n^+$: when $m\ne n$ the two factors are distinguished by dimension; when $m=n$ they may also be interchanged, which is conjugation by $P$.

**Why the automorphism group has this structure.** (i) *Even part, proved.* An automorphism of $M_k^+$ preserves the unit, orthogonal idempotents ($e\circ f=0$) and minimal idempotents, minimality of an idempotent being the absence of a decomposition $e=e_1+e_2$ into nonzero orthogonal idempotents. The minimal idempotents are the rank-one idempotents $uv^{T}$ with $v^{T}u=1$: an idempotent of rank $r\ge2$ is the sum of its rank-one spectral idempotents, which are orthogonal for $\circ$, and a rank-one idempotent admits no such decomposition because ranks add for orthogonal idempotents. A *frame* is a set of $k$ pairwise orthogonal minimal idempotents summing to $I$; it is $\{u_iv_i^{T}\}$ for a basis $(u_i)$ and its dual $(v_i)$, and $\operatorname{Ad}_g$ ($g\in GL_k$) acts transitively on the frames, since $gE_{ii}g^{-1}=(ge_i)(e_i^{T}g^{-1})$ and the column vectors of $g$ with the rows of $g^{-1}$ run over all pairs of dual bases. Hence, composing $\digamma_{\mathrm{map}}\in\operatorname{Aut}(M_k^+)$ with an inner automorphism, one may assume $\digamma_{\mathrm{map}}(E_{ii})=E_{ii}$.

The Peirce spaces of the frame, $U_{ii}=\{x: e_i\circ x=x,\ e_l\circ x=0\ (l\ne i)\}=Ce_i$ and $U_{ij}=\{x: e_i\circ x=e_j\circ x=\tfrac12x,\ e_l\circ x=0\ (l\ne i,j)\}=\operatorname{span}\{E_{ij},E_{ji}\}$ for $i\ne j$, are defined from the product, so $\digamma_{\mathrm{map}}$ preserves them. For $u=aE_{ij}+bE_{ji}$ and $v=\alpha E_{jk}+\beta E_{kj}$ with $i,j,k$ distinct,
$$
u^2=ab\,(e_i+e_j),\qquad u\circ v=\tfrac12\,a\alpha\,E_{ik}+\tfrac12\,b\beta\,E_{ki}.
$$
Write $\digamma_{\mathrm{map}}(aE_{ij}+bE_{ji})=(p_{ij}a+q_{ij}b)E_{ij}+(r_{ij}a+s_{ij}b)E_{ji}$. The square relation gives $p_{ij}r_{ij}=q_{ij}s_{ij}=0$ and $p_{ij}s_{ij}+q_{ij}r_{ij}=1$, so every pair $\{i,j\}$ is of **diagonal type** ($p_{ij}\ne0$, hence $q_{ij}=r_{ij}=0$, $s_{ij}=p_{ij}^{-1}$) or **anti type** ($p_{ij}=s_{ij}=0$, $q_{ij}r_{ij}=1$). The triple relation, read in its two coordinates, is, for distinct $i,j,k$,
$$
p_{ik}=p_{ij}p_{jk},\quad q_{ik}=q_{ij}q_{jk},\quad r_{ik}=r_{ij}r_{jk},\quad s_{ik}=s_{ij}s_{jk},\qquad p_{ij}q_{jk}=q_{ij}p_{jk}=r_{ij}s_{jk}=s_{ij}r_{jk}=0 .
$$
*A diagonal pair forces the other two pairs to be diagonal:* $q_{jk}=p_{ij}^{-1}(p_{ij}q_{jk})=0$ and $r_{jk}=s_{ij}^{-1}(s_{ij}r_{jk})=0$, hence $p_{jk}s_{jk}=1$ and $p_{jk}\ne0$; and likewise $q_{ik}=q_{ij}q_{jk}=0$, $r_{ik}=r_{ij}r_{jk}=0$. *An anti pair forces the other two pairs to be anti:* $p_{jk}=q_{ij}^{-1}(q_{ij}p_{jk})=0$ and $s_{jk}=r_{ij}^{-1}(r_{ij}s_{jk})=0$, and $p_{ik}=p_{ij}p_{jk}=0$, $s_{ik}=s_{ij}s_{jk}=0$. So all pairs have the same type. All diagonal: $p_{ij}p_{jk}=p_{ik}$ and $p_{ij}p_{ji}=1$, so $p_{ij}=g_i/g_j$ with $g_i=p_{1i}^{-1}$ ($g_1=1$), and $\digamma_{\mathrm{map}}=\operatorname{Ad}_{\operatorname{diag}(g)}$ on every $U_{ij}$ and on $Ce_i$, hence on $M_k^+$. All anti: $q_{ij}q_{jk}=q_{ik}$ and $r_{ij}=q_{ij}^{-1}$, so $q_{ij}=h_i/h_j$ with $h_i=q_{1i}^{-1}$, $r_{ij}=h_j/h_i$, and $\digamma_{\mathrm{map}}=\operatorname{Ad}_{\operatorname{diag}(h)}\circ\mathsf T$. This settles $k\ge3$. For $k=2$ the frame has only one pair and the triple relation is empty; there $x^2-\operatorname{tr}(x)\,x+\det(x)\,I=0$ expresses the product as a polynomial in the norm $\det$ and the unit ($x\circ y=\tfrac12((x+y)^2-x^2-y^2)$), so an automorphism is exactly a linear map fixing $I$ and preserving $\det$ (conversely, $\operatorname{tr}(x)=\det(x+I)-\det(x)-1$, so such a map preserves squares and hence the product), i.e. an isometry of the restriction of the polar form of $\det$ to $I^{\perp}=\{x:\operatorname{tr}(x)=0\}$, which is $-\operatorname{tr}(xy)$; that group is $O_3(\mathbb C)=SO_3(\mathbb C)\times\langle s\rangle$, $\operatorname{Ad}(PGL_2(\mathbb C))=SO_3(\mathbb C)$ (faithful, both $3$-dimensional), and $\mathsf T$ is the reflection $s$ (it fixes $\operatorname{diag}(1,-1)$ and exchanges $E_{12},E_{21}$). And $\mathsf T$ is an automorphism of the symmetrised product in every size, being an anti-automorphism of the associative one, and is not inner. Hence
$$
\operatorname{Aut}(M_k^+)=PGL_k(\mathbb C)\rtimes\langle\mathsf T\rangle\quad(k\ge2),\qquad \operatorname{Aut}(M_1^+)=1,
$$
with no quoted ingredient: the collineation-or-correlation step is replaced by the frame argument above. *Computed support.* For $k=2,3,4$ the derivation equations give $\operatorname{Der}(M_k^+)=\operatorname{ad}(\mathfrak{sl}_k)$ exactly (dimension $k^2-1$; containment residual $6\times10^{-15}$), so the identity component is $PGL_k$; and $\mathsf T$ is not inner ($gE_{ij}=E_{ji}g$ has only the zero solution, rank $k^2$, for $k=2,3$). (ii) *Extension to the odd part.* Write an odd element as $(B,C)\in M_{m,n}\oplus M_{n,m}$ and an even one as $(A,D)$; the product is $(A,D)\cdot(B,C)=\tfrac12(AB+BD,\ DC+CA)$. With $\digamma_{\mathrm{map},0}=(\alpha,\beta)$, the equations for an extension $\digamma_{\mathrm{map},1}$ read $Q_B(AB+BD)=\alpha(A)Q_B(B)+Q_B(B)\beta(D)$ and $Q_C(DC+CA)=\beta(D)Q_C(C)+Q_C(C)\alpha(A)$. The pairs $(\alpha,\beta)=(\operatorname{Ad}_g,\operatorname{Ad}_h)$ are solved by $\digamma_{\mathrm{map},1}(B,C)=(\lambda gBh^{-1},\ \mu hCg^{-1})$, and $(\operatorname{Ad}_g\mathsf T,\operatorname{Ad}_h\mathsf T)$ by the block-swapping $\digamma_{\mathrm{map},1}(B,C)=(\lambda gC^{T}h^{-1},\ \mu hB^{T}g^{-1})$ (the supertranspose is $\lambda=\mu=1$ up to the sign star); the two mixed pairs have no solution when $m,n\ge2$: the linear systems on $M_{2,2}^+$ and $M_{3,2}^+$ have solution dimension $2$ for $(\mathrm{id},\mathrm{id})$ and $(\mathsf T,\mathsf T)$ and dimension $0$ for $(\mathsf T,\mathrm{id})$ and $(\mathrm{id},\mathsf T)$. (When one index is $1$, $\mathsf T$ on $M_1$ is the identity, so the mixed pairs reduce to the two solved cases; for $(1,1)$ the solution dimension is $4$.) Thus the pairs that extend are exactly those of equal outer parity. When $m=n$ the swap $(B,C)\mapsto(C,B)$ extends the factor interchange $(A,D)\mapsto(D,A)$, which is $\operatorname{Ad}_P$. Thus the automorphisms are $H$, $H\sigma$, and for $m=n$ also $\operatorname{Ad}_PH$ and $\operatorname{Ad}_PH\sigma$, as stated.

**Involutions in $H\sigma$.** Since $(\digamma_{\mathrm{map}}_{g,h}\sigma)^{2}=\digamma_{\mathrm{map}}_{g g^{-T},\,-h h^{-T}}$, the map $\digamma_{\mathrm{map}}_{g,h}\sigma$ is an involution iff $g g^{-T}=\lambda I_m$ and $-h h^{-T}=\lambda I_n$.

- $\lambda=+1$: $g$ is symmetric nondegenerate (signature $(p,m-p)$) and $h$ is skew nondegenerate ($n$ even); the fixed superdimension is
$$
\bigl(\tfrac{m(m+1)}2+\tfrac{n(n-1)}2\ \big|\ mn\bigr),
$$
with the classes $p\sim m-p$, so $\lfloor m/2\rfloor+1$ classes.
- $\lambda=-1$: $g$ is skew ($m$ even) and $h$ is symmetric (signature $(q,n-q)$); the fixed superdimension is
$$
\bigl(\tfrac{m(m-1)}2+\tfrac{n(n+1)}2\ \big|\ mn\bigr),
$$
with the classes $q\sim n-q$, so $\lfloor n/2\rfloor+1$ classes.

When $m=n$ is even these all have fixed superdimension $(n^{2}\mid n^{2})$; when $m=n$ is odd none exists.

**Involutions in $\operatorname{Ad}_P H$ and $\operatorname{Ad}_P H\sigma$ ($m=n$).** An element $\operatorname{Ad}_P\digamma_{\mathrm{map}}_{g,h}$ is an involution iff $h=\lambda g^{-1}$, i.e. it is $\operatorname{Ad}_P\digamma_{\mathrm{map}}_{g,g^{-1}}$ up to the sign of $g$, and its fixed superdimension is $(n^{2}\mid n^{2})$ for every $g$. An element $\operatorname{Ad}_P\digamma_{\mathrm{map}}_{g,h}\sigma$ is an involution iff $h=\pm g^{T}$, and its fixed superdimension is $(n^{2}\mid n^{2})$ for every $g$ and both signs. Thus for $m=n\ge2$ every involution outside $H$ has fixed superdimension $(n^{2}\mid n^{2})$.

**Conjugacy classes in the two odd cosets.** Write $\tau_g=\operatorname{Ad}_P\digamma_{\mathrm{map}}_{g,g^{-1}}$ and $\digamma_{\mathrm{map},g,\varepsilon}=\operatorname{Ad}_P\digamma_{\mathrm{map}}_{g,\varepsilon g^{T}}\sigma$, $\varepsilon=\pm1$. Conjugation by $H$ acts by
$$
\digamma_{\mathrm{map}}_{a,b}\tau_g\digamma_{\mathrm{map}}_{a,b}^{-1}=\tau_{bga^{-1}},\qquad
\digamma_{\mathrm{map}}_{a,b}\digamma_{\mathrm{map},g,\varepsilon}\digamma_{\mathrm{map}}_{a,b}^{-1}=\digamma_{\mathrm{map}}_{bga^{T},\varepsilon},
$$
using $\digamma_{\mathrm{map}}_{a,b}\operatorname{Ad}_P=\operatorname{Ad}_P\digamma_{\mathrm{map}}_{b,a}$ and $\sigma\digamma_{\mathrm{map}}_{a,b}=\digamma_{\mathrm{map}}_{a^{-T},b^{-T}}\sigma$. Hence each family is a single $H$-orbit: with $a=I$ and $b=g'g^{-1}$ one reaches $\tau_{g'}$, and with $a=I$, $b=g'g^{-1}$ one reaches $\digamma_{\mathrm{map}}_{g',\varepsilon}$. Conjugation by $\sigma$ (or by $\operatorname{Ad}_P$) sends $\digamma_{\mathrm{map},g,\varepsilon}$ to $\digamma_{\mathrm{map}}_{g',-\varepsilon}$, so the two signs are fused (computed on $M_{2,2}^+$ and $M_{3,3}^+$, residual $10^{-14}$). The quotient $(K\cup K\sigma)/H$ is $C_2\times C_2$ (the images of $\operatorname{Ad}_P$ and $\sigma$ commute), hence abelian, and $H$ is normal in $K\cup K\sigma$; therefore conjugation preserves every coset, in particular $\operatorname{Ad}_PH$ and $\operatorname{Ad}_PH\sigma$; therefore the odd-coset involutions of $M_{n,n}^+$ form exactly two conjugacy classes, $\operatorname{Ad}_PH$ and $\operatorname{Ad}_PH\sigma$, both of fixed superdimension $(n^{2}\mid n^{2})$.

**The exceptional size $M_{1,1}^+$.** Here $J_0=\mathbb R1\oplus\mathbb Re$ with $e=(1,-1)$, $e^{2}=1$, and $J_1=V$ with $v\cdot w=\tfrac12\omega(v,w)e$, $\omega$ the area form. The automorphism group is $\{(S,\varepsilon):S\in\operatorname{GL}(V),\ \det S=\varepsilon,\ \varepsilon=\pm1\}$, where $\varepsilon$ is the action on $e$; it has dimension $3$ and two components (a double cover of $PGL_2(\mathbb R)$). Indeed an automorphism fixes $1$ and sends the idempotents $\tfrac12(1\pm e)$ to each other or to themselves, so $e\mapsto\varepsilon e$; on $V$ it is a linear $S$ with $S(v)\cdot S(w)=\varepsilon\,v\cdot w$, i.e. $\omega(Sv,Sw)=\varepsilon\,\omega(v,w)$, hence $\det S=\varepsilon$. Its involutions up to conjugacy are the identity, fixed $(2\mid2)$; the sign star, $S=-I$ with $\varepsilon=+1$, fixed $(2\mid0)$; and the reflection, $\det S=-1$ with $e\mapsto-e$, fixed $(1\mid1)$. The supertranspose is the rotation $(b,c)\mapsto(c,-b)$ in $SL_2$, of order four with square the sign star.

**The involution of $K_3$.** $\sigma = +1$ on $1$ and $-1$ on $V$ is an automorphism of $K_3$ (residual $0$) with fixed subalgebra $\mathbb R1$; the fixed superdimension of the identity is $(1\mid2)$.

**The star of every model: the sign star.** For any supercommutative superalgebra the sign character $\sigma(x)=(-1)^{\lvert x\rvert}x$ is an automorphism, $\sigma(x\cdot y)=(-1)^{\lvert x\rvert+\lvert y\rvert}x\cdot y=\sigma x\cdot\sigma y$, and an involution; so every model has the sign star, the identity on $J_0$ and minus the identity on $J_1$, with fixed superdimension $(\dim J_0\mid0)$ and residual $0$. The other stars of the models of §*The Place of the Models in the Classification* are the orthogonal and symplectic involutions of the bilinear-form family, the transpositions of $D(\pm1)$, the reflections and sign characters of $JP(0,n)$, and the supertranspose of $M_{m,n}^+$ (an automorphism with square the sign star, not an involution). On each, the residual of $\sigma(x\cdot y)=\sigma x\cdot\sigma y$ on the basis pairs is $0$ unless a failure is named.

**The bilinear-form family $(m,n)^+$.** The automorphism group contains the orthogonal maps of $V_0$ fixing $1$ and the symplectic maps of $V_1$ carrying $\omega$; among its involutions are the orthogonal involutions of $V_0$ times the symplectic involutions of $V_1$. The fixed even dimension is $1+m_0$ with $m_0$ the fixed dimension of $\sigma_0$ in $V_0$ (any integer $0\le m_0\le m$: in the definite model a reflection in $k$ coordinates has $m_0=m-k$), and the fixed odd dimension is $n_0$, the dimension of a symplectic subspace of $V_1$, hence any even integer $0\le n_0\le n$. The fixed superdimensions are therefore
$$
(1+m_0\mid n_0),\qquad m_0=0,\dots,m,\quad n_0\equiv0\bmod2,
$$
with residual $0$: $(1\mid2),(1\mid0)$ for $(0,2)^+=K_3$; $(1\mid4),(1\mid2),(1\mid0)$ for $(0,4)^+$; $(2\mid4),\dots,(2\mid0)$ for $(1,4)^+$; $(3\mid4),\dots,(3\mid0)$ for $(2,4)^+$. A sign change on $V_1$ that is not symplectic, for instance $\operatorname{diag}(1,-1,1,-1)$ on a four-dimensional $V_1$, is not an automorphism: residual $2$.

**The family $D(t)$.** For $t\ne\pm1$ (computed at $t=2$) the involutive automorphisms are the identity and the sign $-1$ on $J_1$: fixed superdimensions $(2\mid2)$ and $(2\mid0)$. For $t=1$ the transposition $e_1\leftrightarrow e_2$ is also an automorphism, with $\sigma\lvert_{J_1}$ of determinant $1$, hence $\pm\mathrm{id}$: $(1\mid2)$, $(1\mid0)$, $(2\mid2)$, $(2\mid0)$. For $t=-1$ the transposition is an automorphism with $\sigma\lvert_{J_1}$ of determinant $-1$, its involutions being $\operatorname{diag}(1,-1)$, $\operatorname{diag}(-1,1)$ and the transposition on $J_1$, each with fixed dimension one on $J_1$: $(1\mid1)$ besides $(2\mid2)$ and $(2\mid0)$. The wrong determinant fails by residual $2$.

**The non-unital model $K$.** The involutive automorphisms are the identity and $-1$ on $J_1$: $(1\mid2)$ and $(1\mid0)$.

**The exceptional superalgebra $K_{10}$.** With $K_{10}=\mathbb R1\oplus(K_3\otimes K_3)$ and the trace term of §*The Place of the Models in the Classification*, the automorphisms from a pair $(g,h)$ of automorphisms of $K_3$ (each fixing $1$ and acting on the odd part $V$ in $SL_2$), and the Koszul-signed factor swap $x\otimes y\mapsto(-1)^{\lvert x\rvert\lvert y\rvert}y\otimes x$, are computed: the inner involutions $(I,I)$, $(R,I)$, $(I,R)$, $(R,R)$ with $R$ the rotation by $\pi$ on $V$ have fixed superdimensions $(6\mid4)$, $(2\mid2)$, $(2\mid2)$, $(6\mid0)$; the swap has $(3\mid2)$, $\varepsilon$ times the swap also $(3\mid2)$, and the sign star $\varepsilon$ has $(6\mid0)$; every residual of $\sigma(x\cdot y)=\sigma x\cdot\sigma y$ is at most $9\times10^{-16}$ and every map is involutive. **The complete list of involutions of $K_{10}$.** In $\operatorname{Aut}(K_{10})\cong(SL_2\times SL_2)\rtimes C_2$ (proved below), an involution in the inner part is a pair $(g,h)$ with $g^{2}=h^{2}=I$. An involution of $SL_2(\mathbb R)$ is $\pm I$ (its eigenvalues are $\pm1$, and determinant $1$ forbids $(1,-1)$), so the inner involutions are $(I,I)$, $(-I,I)$, $(I,-I)$ and $(-I,-I)$. The swap conjugates $(g,h)$ to $(h,g)$, hence $(-I,I)$ and $(I,-I)$ are conjugate; $(-I,-I)$ is the sign star $\varepsilon$. A swap-type element $(g,h)\tau$ has square $(gh,hg)$; it is an involution exactly when $h=g^{-1}$, and then it is conjugate to $\tau$ by $(g^{-1},I)$. Elements with $g^{2}=h^{2}=-I$ have square $\varepsilon$ and order four; in particular $(R,I)\tau$ has order four with square $\varepsilon$, while $(R,R)\tau$ has $h=g^{-1}$ and is conjugate to $\tau$. Hence there are four conjugacy classes of involutions: $(I,I)$ with fixed superdimension $(6\mid4)$; $\{(-I,I),(I,-I)\}$ with $(2\mid2)$; $(-I,-I)=\varepsilon$ with $(6\mid0)$; and the swap class with $(3\mid2)$.

**The group of $K_{10}$, proved.** Write $J_0=\mathbb R1\oplus\mathbb Rt\oplus W$ with $t=1\otimes1$ and $W$ four-dimensional (the four products of odd elements of the two factors), and $J_1=A\oplus B$ with $A=V\otimes1$ and $B=1\otimes V$. The structure needed is the following, all computed.

(i) *The even action on $J_1$.* The element $t$ acts on $J_1$ as the identity, so $1-t\in\ker\rho$, where $\rho(x)(v)=x\cdot v$; and $\rho(J_0)=\operatorname{span}\{\mathrm{id}\}\oplus\mathcal W$ with $\mathcal W=\rho(W)$ of dimension $4$, of trace $0$ (against the trace $4$ of $\mathrm{id}$). The space $\mathcal W\subset\operatorname{End}(J_1)$, the traceless part of the image of $\rho$, is therefore intrinsic.

(ii) *The operators of $\mathcal W$.* In the splitting $J_1=A\oplus B$ the four operators have zero $A\to A$ and $B\to B$ blocks, and the $B\to A$ block $T$ and the $A\to B$ block $S$ satisfy $S=T^{*}$, the adjoint with respect to the forms of (iii); $T$ runs over all of $\operatorname{Hom}(B,A)$. Thus $\mathcal W=\{(T,T^{*}):T\in\operatorname{Hom}(B,A)\}$ (residual $10^{-16}$ on the four basis operators).

(iii) *The product of two odd elements.* $v\cdot w=\omega(v,w)\,(t-\tfrac38 1)$, with $\omega=\omega_A\oplus\omega_B$ nondegenerate alternating, the standard forms on $A$ and $B$; in a basis the coefficient forms of $1$ and of $t$ in odd-odd products are proportional, $-8/3$.

(iv) *The two planes are intrinsic.* For $v=a+b\in J_1$, $\dim(\mathcal W\cdot v)=2$ if $v\in A$ or $v\in B$ and $3$ if both components are nonzero (the map $T\mapsto(Tb,T^{*}a)$ has a one-dimensional kernel for $a,b\ne0$). So $\{v\in J_1:\dim(\mathcal W\cdot v)=2\}=A\cup B$ is defined by the algebra, and every automorphism permutes $\{A,B\}$.

Let $\digamma_{\mathrm{map}}\in\operatorname{Aut}(K_{10})$. By (iv) and (ii) its restriction $g$ to $J_1$ lies in $\{g\in\operatorname{GL}(A)\times\operatorname{GL}(B): g\mathcal W g^{-1}=\mathcal W\}$ up to the swap; write $g_A,g_B$ for the two blocks and $\lambda_A,\lambda_B$ for their symplectic scalings. By (iii) $\omega(gv,gw)=\lambda\,\omega(v,w)$ and $\digamma_{\mathrm{map}}(e)=\lambda e$ with $e=t-\tfrac38 1$; by (ii) the preservation of $\mathcal W$ forces $\lambda_A=\lambda_B=\lambda$. Now $\digamma_{\mathrm{map}}(t)\cdot\digamma_{\mathrm{map}}(v)=\digamma_{\mathrm{map}}(v)$ for all $v\in J_1$: writing $\digamma_{\mathrm{map}}(t)=\alpha 1+\beta t+w$, the operator $w\in W$ would have to act as $(1-\alpha-\beta)\mathrm{id}$, impossible since the operators of $W$ are nilpotent and traceless; so $w=0$ and $\alpha+\beta=1$, and $\digamma_{\mathrm{map}}(t)^2=\digamma_{\mathrm{map}}(t)$ leaves $\digamma_{\mathrm{map}}(t)=t$ or $\digamma_{\mathrm{map}}(t)=1$. The second is excluded because then $\digamma_{\mathrm{map}}(e)=\tfrac58$ would be a scalar, not a multiple of $e$; hence $\digamma_{\mathrm{map}}(t)=t$, $\digamma_{\mathrm{map}}(e)=e$ and $\lambda=1$. So $g_A,g_B$ are symplectic, i.e. in $SL_2(\mathbb R)$, possibly with the sign $-1$ absorbed since $\det(-h)=\det h$ in dimension $2$. Conversely every pair $(h_A,h_B)\in SL_2(\mathbb R)\times SL_2(\mathbb R)$ extends: with $\digamma_{\mathrm{map}}$ acting by $\operatorname{Ad}_{h_A\oplus h_B}$ on $\mathcal W$, fixing $1,t$ and by $h_A\oplus h_B$ on $J_1$, the product is preserved to residual $0$ on random pairs, for $c=1$ and $c=-1$. The swap is an automorphism with fixed superdimension $(3\mid2)$. Therefore
$$
\operatorname{Aut}(K_{10})\cong\bigl(SL_2(\mathbb R)\times SL_2(\mathbb R)\bigr)\rtimes C_2 ,
$$
with exactly two components. The Lie algebra agrees: $\dim\operatorname{Der}(K_{10})_0=6$, its Killing form has inertia $(4,2)$ and a generic element is split ($\operatorname{ad}$ eigenvalues $3.23$, $-3.23$, $0.54$, $-0.54$, $0$, $0$), so $\operatorname{Der}(K_{10})_0\cong\mathfrak{sl}_2(\mathbb R)\oplus\mathfrak{sl}_2(\mathbb R)$; and the stabilizer in $\mathfrak{gl}(J_1)$ of the pair $(\omega,\mathcal W)$ has dimension $7$, the scalar direction being exactly the one that fails at the product (the scaled maps give residual $3.75$ at $c=2$ and $0.75$ at $c=1/2$).

**The degenerate-form family $JP(0,n)$.** The automorphisms include the orthogonal maps of $V=\mathbb R^n$ extended to $\Lambda(V)$ and to $\eta\Lambda(V)$, and the sign characters $\eta\mapsto-\eta$ and the degree sign $a+\eta b\mapsto(-1)^{\deg}a+(-1)^{\deg}\eta b$, which is $-I_V$. The diagonal sign stars have fixed superdimensions, for $n=1$: $(2\mid2)$ (the identity), $(2\mid0)$ (the sign star) and $(1\mid1)$ (the reflection, the degree sign, the $\eta$ sign); for $n=2$: $(4\mid4)$, $(4\mid0)$ and $(2\mid2)$ (six of the eight diagonal signs); the Koszul-signed transposition of the two coordinates gives $(1\mid1)$. Residual $0$ on all; the transposition without the sign of the reordering of $\Lambda^{2}$ is not an automorphism (residual $2$).

**The stars collected.**

| model | stars (fixed superdimension) |
|---|---|
| $(m,n)^+$ | $(1+m_0\mid n_0)$, $0\le m_0\le m$, $n_0\equiv0\bmod2$; includes the identity $(1+m\mid n)$ and the sign star $(1+m\mid0)$ |
| $D(1)$ | $(2\mid2),(2\mid0),(1\mid2),(1\mid0)$ |
| $D(t)$, $t\ne\pm1$ | $(2\mid2),(2\mid0)$ |
| $D(-1)$ | $(2\mid2),(2\mid0),(1\mid1)$ |
| $K$ | $(1\mid2),(1\mid0)$ |
| $JP(0,1)$ | $(2\mid2),(2\mid0),(1\mid1)$ |
| $JP(0,2)$ | $(4\mid4),(4\mid0),(2\mid2),(1\mid1)$ |
| $K_3$ | $(1\mid2),(1\mid0)$ |
| $K_{10}$ | $(6\mid4)$ identity, $(6\mid0)$ sign star, $(2\mid2)$ inner $(-I,I)$, $(3\mid2)$ swap (the complete list) |
| $M_{m,n}^+$ | the complete list: inner $\digamma_{\mathrm{map}}_{g,h}$ of the two types above, with $(k^2+(m-k)^2+l^2+(n-l)^2\mid2(kl+(m-k)(n-l)))$ and $(\tfrac{m^2+n^2}2\mid mn)$ for $m,n$ even; the $H\sigma$ classes with $(\tfrac{m(m+1)}2+\tfrac{n(n-1)}2\mid mn)$ ($n$ even) and $(\tfrac{m(m-1)}2+\tfrac{n(n+1)}2\mid mn)$ ($m$ even); for $m=n$ the odd cosets with $(n^2\mid n^2)$; for $(1,1)$ also the reflection $(1\mid1)$ |

**The monomial obstruction.** No degree-sign twist of the reversion or of the Clifford conjugation is a super-anti-automorphism of the graded Clifford algebra: of the eight twists $\sigma(e_m) = \epsilon_{\deg m\bmod 4}\,\tau(e_m)$ and the eight $\epsilon_{\deg m\bmod4}\,\bar e_m$, with $\epsilon_0 = 1$, none satisfies $\sigma(xy) = (-1)^{\lvert x\rvert\lvert y\rvert}\sigma(y)\sigma(x)$ on all basis products. Hence no degree-sign twist of the reversion or of the conjugation gives a $\ast$-structure of $\mathrm{Cl}(1,3)^+$: the reversion and the conjugation fix an even part of dimension two, the fixed superdimension being $(2\mid4)$ in both cases. The non-monomial even part that is wanted is the star of the biquaternion algebra, and it does extend; that is the next proposition.

**What the odd part forces.** Of the eight monomial maps on the even part, only those with $\epsilon_2 = +1$ are anti-automorphisms of $\mathrm{Cl}^0(1,3)$; reversion and conjugation agree on the even part, so they give two distinct maps: the identity and the map fixing $\Lambda^2V$ and sending $\omega\mapsto-\omega$, with fixed even dimensions $8$ and $7$, not the four of $H_2(\mathbb C)$. For each sign choice of $(\epsilon_2,\epsilon_4)$ the equations $\sigma(xy) = (-1)^{\lvert x\rvert\lvert y\rvert}\sigma(y)\sigma(x)$ on the pairs with an even argument are linear in $\sigma\lvert_{\mathrm{Cl}_1}$ and have a sixteen-dimensional solution space; inside that space the odd-odd equations $\sigma(xy) = -\sigma(x)\sigma(y)$ have no solution: the least-squares minimum of the residual over the space is $7.99$, the same on every sign choice, from four random starts each. So no super-anti-automorphism of $\mathrm{Cl}(1,3)$ with $\sigma(1)=1$ has a monomial even part. The degree-one part of $\sigma$ also cannot vanish: for $x,y\in V$ the two conditions give $\sigma(x)\sigma(y)+\sigma(y)\sigma(x) = -2\langle x,y\rangle$, and if $\sigma(V)\subset\Lambda^3V$, writing $\sigma v = (Sv)\omega$, this is $2\langle Sx,Sy\rangle = -2\langle x,y\rangle$ — the identity $ww'+w'w = 2\langle v,v'\rangle$ for $w = v\omega$ holds exactly — which would be a real anti-isometry of a form of signature $(1,3)$, and none exists since the signature of $-q$ is $(3,1)$. A map with a monomial even part must therefore move the degree-one part into degrees one and three together, and none does. The even part that does extend is not a monomial one: it is the star of the biquaternion algebra, and it is the subject of the next proposition.

**Proposition (the star of the biquaternion algebra extends to the graded Clifford algebra).** Let $\sigma_0$ be the star of the biquaternion algebra, the composition of quaternion conjugation and coefficient conjugation, with fixed space $\mathbb B_\Psi$. Then there is a parity-preserving involution $\sigma$ of $\mathrm{Cl}(1,3)$ with $\sigma(1)=1$, extending $\sigma_0$, and satisfying the plain anti-automorphism identity $\sigma(xy)=\sigma(y)\sigma(x)$ on every pair. It is
$$
\sigma=\alpha_0\circ\tau,\qquad \sigma(e_m)=(-1)^{[v_0\in m]+\frac{k(k-1)}2}\,e_m\quad(k=\deg m),
$$
with $\tau$ the reversion and $\alpha_0$ the automorphism of the generating space that sends $v_0\mapsto-v_0$ and fixes $v_1,v_2,v_3$. On the frame $\sigma(v_0)=-v_0$ and $\sigma(v_i)=v_i$; on the trivectors $\sigma(v_0v_iv_j)=+v_0v_iv_j$ and $\sigma(v_1v_2v_3)=-v_1v_2v_3$; on the even part it fixes $1,v_0v_1,v_0v_2,v_0v_3$ and negates $v_1v_2,v_1v_3,v_2v_3,\omega$. Equivalently $\sigma(su)=u^{*}s^{*}=-us^{*}$ for the odd unit $u=v_0$ (timelike, $u^2=1$) and $s\in\mathbb B$. The fixed space has superdimension $(4\mid6)$: its even part is $\mathbb B_\Psi$ and its odd part is $\operatorname{span}\{v_1,v_2,v_3,v_0v_1v_2,v_0v_1v_3,v_0v_2v_3\}$; the anti-fixed space has superdimension $(4\mid2)$. The other extension is $\varepsilon\sigma$, with $v_0\mapsto-v_0$, $v_i\mapsto v_i$ on the frame and fixed superdimension $(4\mid2)$; it is the reversion of the positive-definite Clifford structure whose orthonormal frame is $v_0$ and the boosts $v_0v_i$, and it agrees with $\sigma$ on the even part and differs by the sign on the whole odd part.

**Proof.** $\alpha_0$ is an automorphism of the graded Clifford algebra and $\tau$ an anti-automorphism, so their composition is an anti-automorphism; both are involutions, so $\sigma^2=1$; both preserve parity, and on the basis monomial $e_m$ the composition multiplies by the product of the signs $(-1)^{k(k-1)/2}$ of $\tau$ and $(-1)^{[v_0\in m]}$ of $\alpha_0$, which is the displayed formula. The sign is $+1$ exactly for the monomials listed. The verification is exact on all $256$ basis products and on the $16$ basis elements: residual $0$ for $\sigma(xy)=\sigma(y)\sigma(x)$ and for $\sigma^2=1$. ∎

**Remark (where the extensions live, and the Koszul sign).** The star $\sigma_0$ is not a degree-sign twist — on $\mathrm{Cl}^0$ it fixes $\{1,v_0v_1,v_0v_2,v_0v_3\}$ and negates $\{v_1v_2,v_1v_3,v_2v_3,\omega\}$ — so the obstruction above, which concerns the monomial even parts only and the Koszul-signed convention of that paragraph, does not touch it: the plain rule is used below, as in the physics series. For $\sigma_0$ the equations $\sigma(xy)=\sigma(y)\sigma(x)$ on the pairs with an even argument are linear in $\sigma\lvert_{\mathrm{Cl}_1}$ and have a two-dimensional solution space (rank $62$ of the $64$ entries of the system); on that space the odd-odd equations define a one-parameter family of solutions, a circle of radius $\sqrt8$ in an orthonormal basis of the null space, and exactly two members of the circle are involutions: $\sigma$ and $\varepsilon\sigma$, where $\varepsilon$ is the grade involution. Since $\varepsilon$ is an automorphism commuting with $\sigma$, $\varepsilon\sigma$ is again an anti-automorphism, with the same even part and the opposite sign on the whole odd part. With the Koszul sign, $\sigma(xy)=(-1)^{\lvert x\rvert\lvert y\rvert}\sigma(y)\sigma(x)$, the odd-odd equations have no real solution on that two-dimensional space: the least residual is $8$. The unit identity and the parity are those of the plain rule; a right multiplicand $\omega$ is a complex structure, and $\sigma$ is $\mathbb C$-antilinear against it on the even part and $\mathbb C$-linear on the odd part, on both sides: $\sigma(x\omega)=-\omega\sigma(x)=\sigma(\omega x)$ for even $x$ and $\sigma(x\omega)=+\omega\sigma(x)=\sigma(\omega x)$ for odd $x$. Both members of the pair extend $\sigma_0$; the computations of this article use $\sigma=\alpha_0\circ\tau$, and the physics series of the companion corpus uses the other member, $\varepsilon\sigma$, as the star of the odd extension, with $v_0^{*}=+v_0$, $v_i^{*}=-v_i$ and fixed superdimension $(4\mid2)$. The two agree on the even part, on the sector split and on the graded bracket identity, so the statements of this article about those do not depend on the choice; what depends on it is which odd elements are Hermitian.

**Remark (an anti-automorphism is not a star of the Jordan superalgebra).** By the Proposition above an anti-automorphism of $A$ reverses the odd-odd product, so $\sigma(x\cdot y)=-\sigma(x)\cdot\sigma(y)$ for odd $x,y$. The fixed subspace is therefore not a subalgebra: among the $36$ ordered pairs of fixed odd basis elements, $18$ have a nonzero product, and each of those products is anti-fixed, $\sigma(x\cdot y)=-x\cdot y$. So $\sigma$ is the star of the ambient **associative** graded algebra — the Hermitian conjugation and the dagger of the physics series — and not a $\ast$-structure of the Jordan superalgebra $\mathrm{Cl}(1,3)^+$ in the automorphism sense of the definition above. No such $\ast$-structure with even fixed part $H_2(\mathbb C)$ exists: the next proposition.

**Proposition (no $\ast$-structure of $\mathrm{Cl}(1,3)^+$ has even fixed part $H_2(\mathbb C)$).** Let $\digamma_{\mathrm{map}}$ be a parity-preserving involutive automorphism of the Jordan superalgebra $\mathrm{Cl}(1,3)^+$. Then its even fixed part $(\mathbb B^+)^{\digamma_{\mathrm{map}}}$ is not isomorphic to $H_2(\mathbb C)$.

**Proof.** Write $\digamma_{\mathrm{map},0}=\digamma_{\mathrm{map}}\lvert_{\mathbb B^+}$ and $\digamma_{\mathrm{map},1}=\digamma_{\mathrm{map}}\lvert_{J_1}$, and identify $J_1=\mathbb B u$ with $\mathbb B$ by $s\mapsto su$. Then $\digamma_{\mathrm{map},1}$ is a linear endomorphism of $\mathbb B$ satisfying
$$
\digamma_{\mathrm{map},1}\rho(s)=\rho(\digamma_{\mathrm{map},0}(s))\digamma_{\mathrm{map},1}\ \ (s\in\mathbb B),\qquad \digamma_{\mathrm{map},1}(x)\cdot\digamma_{\mathrm{map},1}(y)=\digamma_{\mathrm{map},0}(x\cdot y)\ \ (x,y\ \text{odd}),
$$
with $\rho(s)(tu)=(s\circ t)u$ the action of the even part on the odd slot. The even part $\digamma_{\mathrm{map},0}$ is an involutive automorphism of $\mathbb B^+=M_2(\mathbb C)$, the complexification of $H_2(\mathbb C)$, i.e. it lies in one of the four cosets of $\operatorname{Aut}(\mathbb B^+)/PGL_2(\mathbb C)$. The trace form $K(x,y)=\operatorname{tr}(L_xL_y)$ has inertia $(4,4)$ on $\mathbb B^+$ and $(4,0)$ on $H_2(\mathbb C)$. Computed on the cosets: for $\digamma_{\mathrm{map},0}=\operatorname{Ad}_S\circ\sigma_0$ with $S\in\mathbb B_\Psi$ the fixed space has dimension $4$ and $K$-inertia $(4,0)$ when $S$ is definite and $(2,2)$ when $S$ is indefinite — the Hermitian $2\times2$ algebra of the Hermitian form of signature $(1,1)$, the third real form, whose trace form has inertia $(2,2)$ against $(4,0)$ for $H_2(\mathbb C)$ and $(3,1)$ for $M_2(\mathbb R)^+$; the inner involutions $\operatorname{Ad}_e$ ($e$ of degree two, $e^2=\pm1$) have fixed dimension $4$ and inertia $(2,2)$ (checked on all six degree-two basis elements; the fixed algebra is the centralizer of $e$, isomorphic to $\mathbb C\oplus\mathbb C$); the grade involution fixes all of $\mathbb B^+$ ($(4,4)$); the Clifford conjugation fixes two dimensions ($(1,1)$) and $\sigma_0\circ c$ four dimensions ($(1,3)$). So the only candidates are $\digamma_{\mathrm{map},0}=\operatorname{Ad}_S\circ\sigma_0$, $S\in\mathbb B_\Psi$ definite (a four-parameter family, $\pm S$ giving the same involution). For each such $S$ the linear system $\digamma_{\mathrm{map},1}\rho(s)=\rho(\digamma_{\mathrm{map},0}(s))\digamma_{\mathrm{map},1}$ has a two-dimensional solution space $\operatorname{span}\{Q_1,Q_2\}$. In a Frobenius-orthonormal basis of it, put $\digamma_{\mathrm{map},1}=uQ_1+vQ_2$ and
$$
A_{ij}\in\mathbb B^{64},\quad (A_{ij})_{ab}=(Q_ie_a)\cdot(Q_je_b),\qquad L\in\mathbb B^{64},\quad L_{ab}=\digamma_{\mathrm{map},0}(e_a\cdot e_b),\qquad (a,b)\ \text{odd basis pairs}.
$$
Then the odd-odd condition is the three-tensor equation $u^2A_{11}+uv(A_{12}+A_{21})+v^2A_{22}=L$, and the computation gives $A_{12}+A_{21}=0$ and $A_{22}=A_{11}$ (to $2.3\times10^{-14}$), so that the whole system reduces to the single scalar
$$
u^2+v^2=c(S),
$$
with $c(S)$ negative for every $S\in\mathbb B_\Psi$: $c(S)=-8$ for $S=\pm1$ and for $S=ie_x$; $-22.22$ for $S=1+\tfrac12ie_x$; $-246.0$ for $S=1+1.2\,ie_x$; and $-8.11,-9.72,-13.57,-15.50,-30.52,-105.48,-309.99,-491.47$ for eight random $S\in\mathbb B_\Psi$; each value from the linear system in $(u^2,uv,v^2)$, with consistency residual at most $2.7\times10^{-14}$. Hence $u^2+v^2=c(S)<0$ has no real solution and $\digamma_{\mathrm{map},1}$ does not exist. Over $\mathbb C$ the solutions form the circle $u^2+v^2=c(S)$ of imaginary coefficients, which is the complex, not real, $\ast$-structure. ∎

**Remark (what the obstruction is).** It is a sign: the real intertwiners satisfy $Q_i(x)\cdot Q_i(y)=c(S)^{-1}\digamma_{\mathrm{map},0}(x\cdot y)$ — a real odd map multiplies the odd-odd product by the negative scalar $c(S)^{-1}$ — the same global minus that kills every anti-automorphism of an associative superalgebra (§*Proposition (anti-automorphisms are not stars)*). The structure that the odd slot of $\mathrm{Cl}(1,3)^+$ carries is the anti-linear Hermitian conjugation with respect to the graded form of §*The Graded Hermitian Form*, not an automorphism $\digamma_{\mathrm{map},1}$. The $\ast$-structure in the automorphism sense lives on the ambient associative algebra as $\sigma=\alpha_0\circ\tau$ of the Proposition above, with fixed space of superdimension $4\mid6$.

**Remark (the Clifford conjugation is a different anti-automorphism).** The conjugation $c(x)=(-1)^{k(k+1)/2}x$ satisfies $c(v)=-v$ on every vector, $c(\text{trivector})=+$, $c(\omega)=+\omega$, and it is $\mathbb C$-linear; its even fixed space is $\operatorname{span}\{1,\omega\}$ of dimension two. It is a plain involutive anti-automorphism of $\mathrm{Cl}(1,3)$, but it does not extend $\sigma_0$: the description "a vector changes sign under the star and a trivector does not" characterizes $c$, not the star $\sigma$ of the biquaternion algebra.

## The Graded Hermitian Form

**Definition.** Let $\sigma$ be the parity-preserving involutive anti-automorphism of $\mathrm{Cl}(1,3)$ extending the star $\sigma_0$ of the biquaternion algebra and acting on the frame as $v_0\mapsto v_0$, $v_\imath\mapsto-v_\imath$ (the convention of the physics series; the other extension $\varepsilon\sigma$ negates the whole odd part). On $\mathrm{Cl}(1,3)$ put
$$
\langle x,y\rangle=\operatorname{Sc}(x^{*}y),
$$
with $\operatorname{Sc}$ the coefficient of the identity. The form is real and symmetric, $\langle y,x\rangle=\langle x,y\rangle$, because $\sigma$ is an involution fixing $1$ and $\operatorname{Sc}(z)=\operatorname{Sc}(\sigma z)$; and on the basis of the sixteen monomials $e_m$ the Gram matrix is the identity,
$$
\langle e_m,e_n\rangle=\delta_{mn},\qquad \langle x,y\rangle=\sum_m x_my_m,\qquad \langle x,x\rangle=\sum_m x_m^2,
$$
the sums over the sixteen monomials: on the basis the star acts as $\sigma(e_m)=(-1)^{[v_0\in m]+\frac{k(k+1)}2}e_m$ with $k=\deg m$, and $\operatorname{Sc}(e_me_n)=\delta_{mn}$. With the other extension $\varepsilon\sigma$ the Gram matrix is diagonal with $+1$ on the even monomials and $-1$ on the odd ones, the split form of signature $(8,8)$. The positivity of $\langle\cdot,\cdot\rangle$ is the property of the extension that fixes the timelike odd unit and negates the spatial ones.

**Proposition (parity orthogonality and the odd slot).** (i) $\langle x,y\rangle=0$ for homogeneous $x,y$ of different parity. (ii) For even $s,t$ and every generator $u$ of the frame,
$$
\langle su,tu\rangle=\langle s,t\rangle,\qquad \langle s,tu\rangle=0;
$$
the left multiplication $s\mapsto su$ is an isometry of the even part onto the odd part, for the timelike generator and the geometric ones alike, with no scalar factor. (iii) $\omega$ is anti-self-adjoint, $\langle\omega x,y\rangle=-\langle x,\omega y\rangle$, and $\sigma(\omega)=-\omega$.

*Proof.* The scalar part of the simple algebra $\mathrm{Cl}(1,3)\cong M_4(\mathbb R)$ is its normalised trace, which is cyclic, so $\operatorname{Sc}(ab)=\operatorname{Sc}(ba)$. (i) $x^{*}y$ is odd and the identity is even. (ii) $\langle su,tu\rangle=\operatorname{Sc}(u^{*}s^{*}tu)=\operatorname{Sc}(s^{*}t\,uu^{*})=\operatorname{Sc}(s^{*}t)$, since $u^{*}u=uu^{*}=q(u)^2=1$; and $\langle s,tu\rangle=\operatorname{Sc}(s^{*}tu)=\operatorname{Sc}(us^{*}t)=0$ because $us^{*}t$ is odd. (iii) $\sigma(\omega)=-\omega$ as the degree-four monomial containing $v_0$; then $\langle\omega x,y\rangle=\operatorname{Sc}(x^{*}\omega^{*}y)=-\operatorname{Sc}(x^{*}\omega y)=-\langle x,\omega y\rangle$. ∎

**The relation to the form of the TKK algebra.** On the spin factor $J_0=H_2(\mathbb C)$ in the basis $\{1,\sigma_\imath\}$ the trace form is $\tau(x,y)=\operatorname{tr}(L_{x\circ y})=4\,\langle x,y\rangle$, both diagonal in that basis with entries $4$ and $1$. The ungraded TKK algebra $\mathfrak g(J_0)\cong\mathfrak{so}(2,4)$ computed from the bracket has the invariant symmetric form $K(x^{+},y^{-})=2\tau(x,y)=8\,\langle x,y\rangle$: the Killing form $\operatorname{tr}(\operatorname{ad}_X\operatorname{ad}_Y)$ is $8$ on each pair $(e_i^{+},e_i^{-})$, $+8$ on the four $L$-directions, $-8$ on the three derivation directions, and zero otherwise; the Jacobi residual is $2.2\times10^{-16}$ and the invariance residual $8.9\times10^{-16}$. So on the even part the graded Hermitian form is the symmetric form of the TKK algebra up to the normalising scalars, $K=2\tau=8\langle\cdot,\cdot\rangle$.

**The supertrace does not see it.** For the Jordan superalgebra $J=\mathrm{Cl}(1,3)^+$ the supertrace trace form $\operatorname{str}(L_{x\cdot y})$ vanishes identically, the traces of the even and odd blocks of $L_{x\cdot y}$ cancelling because $\dim J_0=\dim J_1=8$; and the supertrace Killing form $K(X,Y)=\operatorname{str}(\operatorname{ad}_X\operatorname{ad}_Y)$ of $\mathfrak g(J)$ is degenerate: it is even (zero between blocks of opposite parity), symmetric to $1.3\times10^{-14}$ and invariant to $5.3\times10^{-13}$, and its rank is **one**, with the single nonzero eigenvalue $4$ carried by a combination of the even derivations; it vanishes on $J^{+}\times J^{-}$ and on $L(J)\times L(J)$ to $10^{-14}$. Hence the graded Hermitian form is not the supertrace Killing form of the super TKK algebra: it is a separate invariant of the associative envelope, positive definite on all of $\mathrm{Cl}(1,3)$, as against a form of rank one on the derived Lie superalgebra.

**The three structures on the odd slot, compared.** The odd slot $J_1=\mathbb Bu$ of $\mathrm{Cl}(1,3)^+$ carries the following, and they are not interchangeable:

| structure | what it is | on the odd slot | fixed part / value |
|---|---|---|---|
| the star $\sigma=\alpha_0\circ\tau$ | anti-automorphism of the associative graded algebra, $\sigma(v_0)=v_0$, $\sigma(v_\imath)=-v_\imath$ | reverses the odd-odd product, $\sigma(x\cdot y)=-\sigma x\cdot\sigma y$ | fixed superdimension $4\mid6$; not a Jordan subalgebra; not a $\ast$-structure of the Jordan superalgebra |
| the graded form $\langle x,y\rangle=\operatorname{Sc}(x^{*}y)$ | real symmetric bilinear form on $\mathrm{Cl}(1,3)$ | $\langle su,tu\rangle=\langle s,t\rangle$, $\langle s,tu\rangle=0$, no factor | positive definite; parity-orthogonal; $\omega$ anti-self-adjoint |
| the anti-linear conjugation | the parity-preserving map of $\mathrm{Cl}(1,3)$ conjugate-linear on the even and linear on the odd part (the physical dagger) | not an automorphism $\digamma_{\mathrm{map},1}$ of the Jordan superalgebra over $\mathbb R$ | $\mathbb R$: none (odd-slot equation $u^{2}+v^{2}=c(S)<0$); $\mathbb C$: the circle $u^{2}+v^{2}=c(S)$, $c(S)=-8$ at $S=1$ |
| the star $\sigma_0$ of the biquaternion algebra | involution of the even part, $\operatorname{Ad}_S\circ\sigma_0$ on $\mathbb B^+=M_2(\mathbb C)$ | — | fixed algebra $H_2(\mathbb C)$ ($K$-inertia $(4,0)$) at $S$ definite; $(2,2)$ at $S$ indefinite |

Only the first is an involutive anti-automorphism of the graded algebra, only the second is positive, and none of them is a $\ast$-structure of the Jordan superalgebra in the automorphism sense (Proposition above).

## Summary

A Jordan superalgebra is a supercommutative superalgebra whose Grassmann envelope is a Jordan algebra. The consequences are that odd elements square to zero, that the even part is a Jordan algebra and that the odd part is a module for it; the four coefficient identities (i)–(iv) of the display are the equivalent homogeneous form, and the model with $J_0 = \mathbb R^2$ componentwise and a non-commuting action on $J_1 = \mathbb R^2$ shows that supercommutativity plus $x^2 = 0$ on the odd part is not sufficient: (ii)–(iv) fail there by $5.2$, $8.9$ and $3.2$ and its envelope misses the Jordan identity by $11.1$. The super-symmetrised product $x\cdot y = \tfrac12(xy + (-1)^{\lvert x\rvert\lvert y\rvert}yx)$ makes $A^+$ of any associative superalgebra a Jordan superalgebra, and the same $A$ with the graded commutator is the Lie superalgebra $A^-$; this is the graded form of the pair $(A^{+}, A^{-})$. The computed models are the square-zero families, the checkerboard-graded $M_2(\mathbb R)$, and $\mathrm{Cl}(1,3)$, whose even part is the biquaternion algebra $\mathbb B = M_2(\mathbb C)$; $\mathrm{Cl}(1,3)^+$ is a Jordan superalgebra of superdimension $(8\mid8)$ whose even part is the complexification of the informational sector $H_2(\mathbb C)$ and whose odd part is $\mathbb Bu$, the odd extension of the physics series. The sector split of the biquaternion algebra is not a grading, so the Jordan superalgebra of the biquaternions is the odd extension and not the sectors. In the classification the models are the matrix superalgebras $M_{m,n}^+$ — $M_{1,1}^+$, $M_{2,1}^+$, $M_{2,2}^+$ of superdimensions $(2\mid2)$, $(5\mid4)$, $(8\mid8)$ — and the Kaplansky superalgebra $K_3$, which is the $(1\mid2)$ model with the alternating form and is simple; the same family with a symmetric form is not a Jordan superalgebra (supercommutativity fails and (iv) fails by $27$), and the square-zero family is not simple; the alternating $(1\mid n)$ family is a Jordan superalgebra for every $n$ and is simple exactly when the form is nondegenerate, that is for every even $n$, with $\operatorname{Der}=\mathfrak{sp}_n$ of dimension $n(n+1)/2$, and $K_3$ is the member $n=2$. The super Tits–Kantor–Koecher algebra $\mathfrak g(J) = J^+\oplus(L(J)\oplus\operatorname{Der}(J))\oplus J^-$ has $\operatorname{sdim}\mathfrak g(J) = 3\operatorname{sdim}J + \operatorname{sdim}\operatorname{Der}(J)$ and its super-Jacobi identity holds in general (degree-$4$ multilinear check in the free supercommutative algebra) and is verified to $10^{-13}$ on the models — superdimensions $(7\mid6)$, $(6\mid6)$, $(9\mid8)$, $(19\mid16)$, $(31\mid32)$, $(31\mid32)$ — with $\mathfrak g(K_3)_0\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ and the graded isomorphism $\mathfrak g(K_3)\cong\mathfrak{osp}(3\mid2)$ over $\mathbb C$ verified on all non-zero structure constants to $5.1\times10^{-15}$. The graded triple product $\{x,y,z\} = (x\cdot y)\cdot z + (-1)^{\lvert x\rvert(\lvert y\rvert+\lvert z\rvert)}(y\cdot z)\cdot x - (-1)^{\lvert z\rvert(\lvert x\rvert+\lvert y\rvert)}(z\cdot x)\cdot y$ is the envelope form of the ungraded triple product and equals the super TKK middle-element action; it has the symmetry $\{x,y,z\} = (-1)^{\lvert x\rvert\lvert y\rvert+\lvert y\rvert\lvert z\rvert+\lvert z\rvert\lvert x\rvert}\{z,y,x\}$, the unit identity $\{x,1,y\} = x\cdot y$, and the graded Jordan triple identity with signs $(-1)^{\lvert x\rvert\lvert y\rvert+\lvert u\rvert(\lvert x\rvert+\lvert y\rvert)}$ and $(-1)^{(\lvert x\rvert+\lvert y\rvert)(\lvert u\rvert+\lvert v\rvert)}$, residual at most $1.7\times10^{-13}$ on the six models; tripotents are even ($0$, $\pm1$ in $K_3$). An anti-automorphism of $A$ is not a $\ast$-structure of $A^+$ (it reverses the odd-odd sign); the supertranspose of $M_{m,n}^+$ is an automorphism with square the sign star (order four, not an involution), with fixed superdimension $\bigl(\tfrac{m(m+1)}{2}+\tfrac{n(n+1)}{2}\mid0\bigr)$; the star of the biquaternion algebra extends to the parity-preserving involutive anti-automorphism $\sigma=\alpha_0\circ\tau$ of $\mathrm{Cl}(1,3)$, the unique extension up to the grade involution, with $\sigma(v_0)=-v_0$, $\sigma(v_i)=v_i$, fixed superdimension $(4\mid6)$ and even fixed part $H_2(\mathbb C)$; the extension is an anti-automorphism of the associative graded algebra, so it reverses the odd-odd product and its fixed space is not a subalgebra; and a $\ast$-structure of the Jordan superalgebra in the automorphism sense with even fixed part $H_2(\mathbb C)$ does not exist — every even candidate $\operatorname{Ad}_S\circ\sigma_0$, $S\in\mathbb B_\Psi$ definite, gives the odd-slot equation $u^2+v^2=c(S)<0$. For the matrix family the derivation and TKK dimensions are tabulated for $M_{m,n}^+$ up to $m+n=6$, for $p(n)^+$, $q(n)^+$, $D(t)$, $K$ and $JP(0,n)$ with Jacobi residuals to $1.6\times10^{-13}$, and the exceptional member is realized as $K_{10}=\mathbb R1\oplus(K_3\otimes K_3)$ with the trace term $-\tfrac34(x\mid z)(y\mid t)$. The sign star is a $\ast$-structure of every model, with fixed superdimension $(\dim J_0\mid0)$, and the stars of $(m,n)^+$, $D(t)$, $K$, $JP(0,n)$, the complete list of involutions of $M_{m,n}^+$ and of $K_{10}$ realize the fixed superdimensions collected in §*Involutions and Fixed Subalgebras*. The graded Hermitian form $\langle x,y\rangle=\operatorname{Sc}(x^{*}y)$ on $\mathrm{Cl}(1,3)$ is positive definite, parity-orthogonal, isometric on the two slots with no scalar factor, agrees on the even part with the TKK form up to the scalars $K=2\tau=8\langle\cdot,\cdot\rangle$, and is not the supertrace Killing form, which has rank one.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $J = J_0\oplus J_1$ | A supercommutative superalgebra; the even and odd parts |
| $\lvert x\rvert$ | Parity, $0$ even and $1$ odd |
| $x\cdot y = (-1)^{\lvert x\rvert\lvert y\rvert}y\cdot x$ | Supercommutativity |
| $\Lambda = \Lambda(\xi,\eta)$, $\Lambda_{\mathrm{ev}}$, $\Lambda_{\mathrm{odd}}$ | Grassmann algebra on two odd generators and its parts |
| $G(J) = J_0\otimes\Lambda_{\mathrm{ev}}\oplus J_1\otimes\Lambda_{\mathrm{odd}}$ | The Grassmann envelope |
| $(x\otimes u)(y\otimes v) = (x\cdot y)\otimes uv$ | The product of the envelope |
| $(A^+, A^-)$ | The associative superalgebra $A$ with the super-symmetrised product and with the graded commutator |
| $\mathrm{Cl}(1,3)$ | The Clifford algebra of signature $(1,3)$, real dimension $16$ |
| $\mathbb B = M_2(\mathbb C)$ | The even part of $\mathrm{Cl}(1,3)$, the biquaternion algebra |
| $\omega = \gamma_0\gamma_1\gamma_2\gamma_3$ | Central element of $\mathbb B$ with $\omega^2 = -I$ |
| $L_x$, $[L_x,L_y]_s$ | Multiplication by $x$, and the graded commutator $L_xL_y - (-1)^{\lvert x\rvert\lvert y\rvert}L_yL_x$ |
| $\operatorname{Der}(J)$ | Derivation superalgebra of $J$: $D(x\cdot y) = Dx\cdot y + (-1)^{\lvert D\rvert\lvert x\rvert}x\cdot Dy$ |
| $\mathfrak g(J) = J^+\oplus\mathfrak g_0\oplus J^-$, $\mathfrak g_0 = L(J)\oplus\operatorname{Der}(J)$ | The super Tits–Kantor–Koecher algebra, three-graded |
| $\{x,y,z\}$ | The graded triple product |
| $\sigma$ | A $\ast$-structure: a parity-preserving involutive automorphism; also the star $\sigma=\alpha_0\circ\tau$ of the graded Clifford algebra, which is an anti-automorphism; and the extension $v_0\mapsto v_0$, $v_\imath\mapsto-v_\imath$ of the physics series |
| $\langle x,y\rangle=\operatorname{Sc}(x^{*}y)$ | The graded Hermitian form on $\mathrm{Cl}(1,3)$, positive definite in the convention that fixes $v_0$ and negates $v_\imath$ |
| $\alpha_0$, $\tau$, $\varepsilon$ | The automorphism $v_0\mapsto-v_0$, $v_i\mapsto v_i$; the reversion; the grade involution |

## Further Reading

- Victor G. Kac, *Classification of simple $\mathbb Z$-graded Lie superalgebras and simple Jordan superalgebras*, Communications in Algebra 5 (1977), 1375–1400, for the definition of a Jordan superalgebra, the super Jordan identity and the list of the simple algebras.
- Issai L. Kantor, *Connection between Poisson brackets and Jordan and Lie superalgebras*, in Lie Algebras, Mathematical Methods and the Structure of Physics (1990), for the Jordan superalgebras and their connection with the graded Lie theory.
- Clarence Tsung-Ting Wall, *Graded Brauer groups*, Journal für die reine und angewandte Mathematik 213 (1964), for the graded central simple algebras and the role of the sign rule.
- Nathan Jacobson, *Structure and Representations of Jordan Algebras*, American Mathematical Society Colloquium Publications 39 (1968), for the Jordan identity, the modules and the Peirce decomposition in the ungraded case.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups*, Cambridge Studies in Advanced Mathematics 50 (Cambridge University Press, 1995), for the graded Clifford algebra, its even part and the parity of its elements.
- Manfred Scheunert, *The Theory of Lie Superalgebras*, Lecture Notes in Mathematics 716 (Springer, 1979), for the graded bracket, the super-Jacobi identity and the theory that the second member of the pair $(A^+, A^-)$ belongs to.

## See also

- [Superalgebras and Graded Structures](superalgebras-and-graded-structures.html). The sign rule, the supercommutative algebras and the Grassmann envelope this article uses.
- [Graded Lie Algebras and Lie Superalgebras](graded-lie-algebras-and-lie-superalgebras.html). The other member of the pair $(A^+, A^-)$ and the graded bracket.
- [Jordan Algebras](jordan-algebras.html). The ungraded theory: the Jordan identity, the modules and the symmetrised product of an associative algebra.
- [The Lie–Jordan Decomposition of a Bilinear Product and the Jordan Triple System](the-lie-jordan-decomposition-of-a-bilinear-product-and-the-jordan-triple-system.html). The ungraded pair $(A^+, A^-)$ of a single associative algebra and the ungraded triple product; the graded triple product and its tripotents are in *The Super Jordan Triple Product and Tripotents* above.
- [The Tits–Kantor–Koecher Construction of a Spin Factor](the-tits-kantor-koecher-construction-of-a-spin-factor.html). The ungraded construction; the super Tits–Kantor–Koecher algebra, its dimension formula and the super-Jacobi identity are in *The Super Tits–Kantor–Koecher Construction* above.
- [The Superalgebra Reading and the Odd Extension in Biquaternionic Form](../articles_physics/the-superalgebra-reading-and-the-odd-extension-in-biquaternionic-form.html). The ambient algebra $\mathrm{Cl}(1,3)$, the graded bracket and the odd extension in the physics series.
