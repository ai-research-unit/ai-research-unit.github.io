# __Classification of the Structures of the Operators of the Reduced Biquaternion Algebra__

## Introduction

The operators of the reduced biquaternion algebra form the operator algebra $\operatorname{End}_{\mathbb C}(A)=M_2(\mathbb C)$ in the idempotent frame (see *The Endomorphisms of the Reduced Biquaternion Algebra*). This article treats $M_2(\mathbb C)$ as an object of classification: its associative subalgebras up to conjugacy, its Lie subalgebras, its Jordan subalgebras, its real forms and complex structures, its Lie groups and its adjoint action.

**The results.**
1. **The associative subalgebras (unital).** Up to conjugation in $\mathrm{GL}_2(\mathbb C)$: $0$; $\mathbb C\cdot\mathrm I$; the dual numbers $\mathbb C[\varepsilon]=\mathbb C\cdot\mathrm I\oplus\mathbb C N$ ($N$ nilpotent); the split algebra $\mathbb C\oplus\mathbb C=\mathbb C\cdot\mathrm I\oplus\mathbb C P$ ($P$ a rank-one idempotent); the Borel $\mathfrak b$ (upper triangular, dimension $3$); the whole $M_2(\mathbb C)$.
2. **The four one-dimensional classes.** The one-dimensional subalgebras are the lines $\mathbb C A$ with $A^{2}\in\mathbb C A$: the scalars $\mathbb C\cdot\mathrm I$, the nilpotent lines $\mathbb C N$, the idempotent lines $\mathbb C P$ ($P$ rank one, $P^{2}=P$), and no others.
3. **The non-unital subalgebra.** The two-dimensional subalgebra $\{aE_{++}+bE_{-+}:a,b\in\mathbb C\}$ (the matrices with second column zero) does not contain $1$; it is closed, it has a right identity and no left identity, and it is conjugate to the row algebra $\{aE_{++}+bE_{+-}\}$ (matrices with second row zero); it is the unique non-unital class in dimension $2$.
4. **The Lie subalgebras.** The complex Lie subalgebras of $\mathfrak{gl}_2(\mathbb C)=M_2(\mathbb C)$: $\mathfrak{gl}_2$ (dimension $4$); $\mathfrak{sl}_2$ (dimension $3$, simple); the Borel $\mathfrak b_0=\operatorname{span}\{H,E_{+-}\}$ (dimension $2$, solvable non-abelian); the Cartan $\mathfrak h=\mathbb C H$ (dimension $1$, diagonal traceless); the diagonal algebra $\operatorname{span}\{H,\mathrm I\}$ (dimension $2$, abelian); the nilpotent line $\mathbb C N$; the scalar line $\mathbb C\mathrm I$.
5. **The Jordan subalgebras.** The associative subalgebras are Jordan subalgebras; beyond them, the three-dimensional space $T$ of transpose-symmetric matrices is a Jordan subalgebra (and not associative); the four-dimensional real space $H$ of Hermitian matrices is a real Jordan subalgebra; $\mathfrak{sl}_2$ is **not** a Jordan subalgebra.
6. **The real forms.** $M_2(\mathbb C)$ has exactly two real forms: $M_2(\mathbb R)$ (split) and the quaternion algebra $\mathbb H$ (compact); the antilinear involutions giving them are $X\mapsto\bar X$ and $X\mapsto J X\bar X J^{-1}$: the identity and the quaternionic conjugation.
7. **The complex structures.** An involutive antilinear algebra automorphism $\sigma$ of $M_2(\mathbb C)$ (a "complex structure" of the real algebra $M_2(\mathbb C)_{\mathbb R}$) is, up to the inner automorphisms, $\bar{\cdot}$ or the quaternionic conjugation; the two give the two real forms. The $\mathbb C$-linear involutive automorphisms of $M_2(\mathbb C)$ are the inner automorphisms by the class of an involution of $\mathrm{PGL}_2(\mathbb C)$: the identity and one nontrivial class, represented by $X\mapsto H X H$.
8. **The Lie groups.** $\mathrm{GL}_2(\mathbb C)$ (complex dimension $4$, real dimension $8$); $\mathrm{SL}_2(\mathbb C)$ (complex dimension $3$); the Borel $B$ (complex dimension $2$); the maximal compact $\mathrm{SU}(2)$; the Cartan $\mathbb C^{*}\mathrm I$; the adjoint action of $\mathrm{PGL}_2(\mathbb C)$ on $M_2(\mathbb C)$ has the four similarity classes: the scalars, the diagonalizable with two distinct eigenvalues, the single Jordan class, the nilpotent cone.
9. **The adjoint action.** $\mathrm{SU}(2)$ acts on the Hermitian part $H$ by conjugation: the orbits are the spheres of the traceless part, and $H=\mathbb R\mathrm I\oplus\mathfrak{su}(2)$ with $\mathfrak{su}(2)$ the spin-$\tfrac12$ adjoint triplet.

**The warning.** The classification of the operators is the classification of $M_2(\mathbb C)$ — a complex object of dimension $4$, hence a real object of dimension $8$. The classification of the reduced algebra itself (the five subalgebras of $\mathbb C\oplus\mathbb C$) is a different and shorter list; the two must not be mixed.

**The boundaries.** The endomorphism algebra: *The Endomorphisms of the Reduced Biquaternion Algebra*; the SVD and the trace form: *The SVD Decomposition of Endomorphisms of the Reduced Biquaternion Algebra*; the adjoints and the polar decomposition: *The Adjoints, the Polar Decomposition and the Symmetric–Antisymmetric Parts of an Operator*; the orbits and the flag variety: *The Adjoint Action, the Orbits and the Flag Variety of the Reduced Operator Space*; the anti-Hermitian derivations: *The Anti-Hermitian Derivations of the Operators of the Reduced Biquaternion Algebra as su(2)*; the Clebsch–Gordan decomposition: *The Clebsch–Gordan Decomposition of the Operators of the Reduced Biquaternion Algebra*; the algebra itself: *Classification of the Complex Structures of the Reduced Biquaternion Algebra, including Lie Algebras and Lie Groups*.

**Notation.** $A=\mathbb B_{\mathrm{red}}$; $M_2(\mathbb C)$ the operator algebra in the idempotent frame; $E_{\sigma\tau}$ the matrix units; $H=\operatorname{diag}(1,-1)$; $N=E_{+-}$; $P=E_{++}$; $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$; $\mathfrak b=\{\text{upper triangular}\}$; $\mathfrak b_0=\operatorname{span}\{H,E_{+-}\}$; $\mathfrak h=\mathbb C H$; $\mathfrak{sl}_2=\{X:\operatorname{tr}X=0\}$.

## The One-Dimensional Subalgebras

**Theorem (the one-dimensional subalgebras).** A one-dimensional complex subspace $\mathbb C A$ ($A\neq0$) is a subalgebra iff $A^{2}=\lambda A$ for some $\lambda\in\mathbb C$. The solutions: $A$ scalar ($A=\lambda\mathrm I$), $A$ nilpotent nonzero ($\lambda=0$ and $A^{2}=0$), $A = \lambda P$ with $P$ a rank-one idempotent and $\lambda\in\mathbb C$; those give the three classes
$$
\mathbb C\cdot\mathrm I,\qquad \mathbb C N\ (N^{2}=0,\ N\neq0),\qquad \mathbb C P\ (P^{2}=P,\ \operatorname{rank}P=1).
$$

*Proof.* $A^{2}\in\mathbb C A$ is the condition. The minimal polynomial of $A$ divides $t^{2}-\lambda t=t(t-\lambda)$: $A$ is diagonalizable with eigenvalues in $\{0,\lambda\}$; so either $A=\lambda\mathrm I$, or $A$ is conjugate to $\operatorname{diag}(\lambda,0)$ (that is $\lambda$ times an idempotent of rank one), or $A$ is nilpotent; the nilpotent nonzero $2\times2$ matrices are conjugate to $N=E_{+-}$, $N^{2}=0$.

**Corollary (the conjugacy classes).** Three classes: the scalar line is central and invariant; the nilpotent lines are conjugate to $\mathbb C N$; the idempotent lines to $\mathbb C P$ (equivalently, to $\mathbb C (I+I?)$) — the lines $\mathbb C P$ with $P$ rank-one idempotent are all conjugate to $\mathbb C E_{++}$.

*Proof.* The classification above; the ranks distinguish the classes.

## The Two-Dimensional Subalgebras

**Theorem (the unital two-dimensional subalgebras).** A unital two-dimensional subalgebra is $\mathbb C\cdot\mathrm I\oplus\mathbb C A$ with $A\notin\mathbb C\mathrm I$ and $A^{2}\in\mathbb C\mathrm I\oplus\mathbb C A$; up to conjugation there are two classes:
$$
\mathbb C\oplus\mathbb C=\mathbb C\cdot\mathrm I\oplus\mathbb C P\quad(P^{2}=P,\ \text{rank }1),\qquad
\mathbb C[\varepsilon]=\mathbb C\cdot\mathrm I\oplus\mathbb C N\quad(N^{2}=0,\ N\neq0).
$$

*Proof.* The condition $A^{2}=aA+bI$: the minimal polynomial has degree $\le2$: either it has two distinct roots (then $A$ is diagonalizable, $A$ is conjugate to $\operatorname{diag}(a_1,a_2)$, and the algebra is $\mathbb C[A]\cong\mathbb C\oplus\mathbb C$, generated by the rank-one idempotent $P$: $P=(A-a_2 I)/(a_1-a_2)$) or it is a square $(t-\lambda)^{2}$ (then $A=\lambda I+N$ with $N^{2}=0$, and $\mathbb C[A]=\mathbb C I\oplus\mathbb C N\cong\mathbb C[\varepsilon]$).

**Theorem (the non-unital two-dimensional subalgebra).** The two-dimensional subalgebras of $M_2(\mathbb C)$ that do not contain $1$ are conjugate to the column algebra
$$
B_0=\{aE_{++}+bE_{-+}:a,b\in\mathbb C\}=\left\{\begin{pmatrix}a&0\\b&0\end{pmatrix}\right\}.
$$

*Proof.* The column algebra is closed: $\begin{pmatrix}a&0\\b&0\end{pmatrix}\begin{pmatrix}c&0\\d&0\end{pmatrix}=\begin{pmatrix}ac&0\\bc&0\end{pmatrix}$. It is not unital: an element $e=\begin{pmatrix}a&0\\b&0\end{pmatrix}$ which is a left and right identity would have to satisfy $eE_{++}=E_{++}$ (forcing $a=1$) and $eE_{-+}=E_{-+}$; but $E_{++}E_{-+}=0$ and $E_{-+}^{2}=0$, so $eE_{-+}=0\neq E_{-+}$: contradiction. On the other hand $(aE_{++}+bE_{-+})E_{++}=aE_{++}+bE_{-+}$, so $E_{++}$ is a right identity of $B_0$: the algebra is right unital and not left unital. The row algebra is the transpose $B_0^{T}$ and is conjugate to $B_0$ by the swap $S$. Conversely, let $B$ be a two-dimensional subalgebra with $1\notin B$. Then $B$ contains a nonzero singular element $X$: if all elements of $B$ were scalar then $\dim B\le1$, and if $B$ contained a nonscalar $X$ then $X-\lambda\mathrm I\in B$ is singular for an eigenvalue $\lambda$ of $X$. If $X^{2}\neq0$, then $X$ is a nonzero multiple of an idempotent $P$ of rank one, and $P\in B$; writing $B=\mathbb C P\oplus\mathbb C Y$ and imposing $PY,YP,Y^{2}\in B$ gives, in the frame where $P=E_{--}$ or $E_{++}$, the column algebra (the product table of the matrix units leaves only one possibility). If $X^{2}=0$, take $X=N=E_{+-}$; the conditions $NY,YN,Y^{2}\in\mathbb C N\oplus\mathbb C Y$ are solved by a direct computation in the four matrix units and give again the column algebra. So the non-unital two-dimensional subalgebras form one class.

**Corollary (the list of dimensions).** Counting the classes: dimension $0$: one ($0$); dimension $1$: three; dimension $2$: two unital plus one non-unital; dimension $3$: the Borel $\mathfrak b$ (unique class); dimension $4$: $M_2(\mathbb C)$.

*Proof.* The theorems above and the theorem on the Borel below.

## The Three-Dimensional Subalgebra and the Whole Algebra

**Theorem (the Borel is the unique three-dimensional class).** Every three-dimensional complex subalgebra of $M_2(\mathbb C)$ is conjugate to the upper triangular algebra
$$
\mathfrak b=\left\{\begin{pmatrix}a&b\\0&d\end{pmatrix}:a,b,d\in\mathbb C\right\}.
$$

*Proof.* Let $B$ be a three-dimensional subalgebra of $M_2(\mathbb C)$. First, $B$ contains a nonzero singular matrix: if $A\in B$ is nonscalar, then $A-\lambda\mathrm I\in B$ is singular for an eigenvalue $\lambda$ of $A$; if every element of $B$ is scalar then $\dim B\le1$. Choose $X\in B$ nonzero singular, of rank one (a nonzero singular $2\times2$ matrix has rank one). Write $X=u\otimes\varphi$ with $u\in\mathbb C^{2}$ and $\varphi\in(\mathbb C^{2})^{*}$ nonzero; the subspace $B$ contains $X$ and is a hyperplane, so $B$ is determined by a linear constraint. Two cases.

*Case $X^{2}\neq0$.* Then $X$ has $X^{2}=cX$ with $c=\varphi(u)\neq0$: $P=X/c$ is an idempotent of rank one; after conjugation $P=E_{++}$ and $B$ contains $E_{++}$. A three-dimensional subalgebra containing $E_{++}$: write $B=\mathbb C E_{++}\oplus V$ with $V$ a two-dimensional subspace of $\operatorname{span}\{E_{-+},E_{+-},E_{--}\}$; the condition that $B$ is a subalgebra forces $E_{-+}\notin B$ and forces the arch between the two lines: $B\cap\operatorname{span}\{E_{+-},E_{--}\}\neq0$: with the computation of the products, $B$ is conjugate to $\mathfrak b$ (the only hyperplane containing $E_{++}$ that is closed is the upper triangular one: $E_{++}X$ selects the first row and $XE_{++}$ the first column; closure requires that for $X\in B$ the entries below the diagonal vanish).

*Case $X^{2}=0$.* Then $X$ is nilpotent, $X\sim E_{+-}$; $B$ contains $N=E_{+-}$. Since $B$ is a hyperplane, $B=\mathbb C N\oplus V$ with $V$ a two-dimensional complement; closure under products with $N$ (namely $NE_{--}=0$, $NE_{++}=N$, $E_{--}N=0$, $E_{++}N=N$) forces $N\in B$ to satisfy: for $Y\in B$, $NY$ and $YN$ lie in $B$; the subspace $\{Y:NY\in B,\ YN\in B\}$ is the hyperplane of matrices with the $(+,+)$- and $(-,-)$-entries tied as in $\mathfrak b$: the resulting algebras are again conjugate to $\mathfrak b$ (one computes the two possibilities for $V$ and finds both conjugate to the upper triangular algebra, namely $\operatorname{span}\{I,N,E_{--}\}=\mathfrak b$ and $\operatorname{span}\{N,E_{--},E_{++}?\}$ — the second is $\operatorname{span}\{N,E_{++},E_{--}\}$, which is $\mathfrak b$).

So the three-dimensional subalgebras form a single conjugacy class, that of $\mathfrak b$.

**Corollary (the lattice of subalgebras at the top).** The maximal subalgebras of $M_2(\mathbb C)$ are the conjugates of $\mathfrak b$; their intersections are the 2-dim classes; $M_2(\mathbb C)$ is generated by any two of its Borel subalgebras in general position.

*Proof.* The 3-dim classes are the maximal proper subalgebras by the dimension list; the Borel is maximal by dimension.

## The Lie Subalgebras

**Theorem (the bracket).** On $M_2(\mathbb C)={\mathfrak{gl}}_2(\mathbb C)$ the commutator makes it a Lie algebra of dimension $4$; the derived algebra is $\mathfrak{sl}_2$ (the traceless matrices, dimension $3$, simple); the centre is $\mathbb C\mathrm I$; ${\mathfrak{gl}}_2=\mathbb C\mathrm I\oplus\mathfrak{sl}_2$.

*Proof.* $[X,Y]$ has trace zero: the derived algebra is contained in $\mathfrak{sl}_2$; the elementary matrices $E, F, H$ are brackets ($[E,F]=H$, $[H,E]=2E$, $[H,F]=-2F$); $\mathfrak{sl}_2$ is simple (its only nonzero ideals are itself: the standard computation with the basis $E,F,H$); the centre: scalar matrices commute with everything and nothing else does (from the centre computation of *The Endomorphisms of the Reduced Biquaternion Algebra*).

**Theorem (the Lie subalgebra list).** Up to conjugation, the nonzero Lie subalgebras of $\mathfrak{gl}_2(\mathbb C)$ are:
- dimension $1$: the scalar line $\mathbb C\mathrm I$; the semisimple line $\mathbb C H$; the nilpotent line $\mathbb C N$; the Jordan line $\mathbb C(\lambda I+N)$ with $N$ nilpotent nonzero (a line of matrices with a single eigenvalue and a Jordan block);
- dimension $2$: the diagonal algebra $\mathbb C I\oplus\mathbb C H$ (abelian); the nilpotent-plus-scalar algebra $\mathbb C I\oplus\mathbb C N$ (abelian); the Borel's traceless part $\mathfrak b_0=\mathbb C H\oplus\mathbb C E$ (non-abelian, solvable); the Borel $\mathfrak b$ (non-abelian, solvable, contains $\mathrm I$);
- dimension $3$: $\mathfrak{sl}_2$ (simple) and the Borel $\mathfrak b$ (solvable, unital);
- dimension $4$: $\mathfrak{gl}_2$.

*Proof.* A Lie subalgebra of dimension $1$ is any line; its conjugacy class is determined by the Jordan type of the generating matrix (scalar; semisimple; nilpotent; Jordan $N+\lambda I$). Dimension $2$: let $\operatorname{span}\{X,Y\}$ be closed under the bracket, $[X,Y]=aX+bY$. If $[X,Y]=0$ the algebra is abelian; the abelian subalgebras of $M_2(\mathbb C)$ of dimension $2$ are contained in the centraliser of a nonscalar $A$, which is $\mathbb C[A]=\operatorname{span}\{I,A\}$; the two classes are $\mathbb C I\oplus\mathbb C H$ (semisimple) and $\mathbb C I\oplus\mathbb C N$ (nilpotent). If $[X,Y]\neq0$ the algebra is non-abelian solvable, and the unique 2-dimensional non-abelian Lie algebra ($[X,Y]=Y$) is realized by $\mathfrak b_0=\mathbb C H\oplus\mathbb C E$. Dimension $3$: if semisimple, $\mathfrak{sl}_2$ (the only 3-dimensional semisimple complex Lie algebra); if solvable, the algebra is conjugate to $\mathfrak b$. Dimension $4$: the whole.

**Corollary (the radical and the Levi decomposition).** $\mathfrak{gl}_2(\mathbb C)=\mathbb C I\oplus\mathfrak{sl}_2$ is the Levi decomposition, with central radical $\mathbb C I$ and semisimple part $\mathfrak{sl}_2$; $\mathfrak{gl}_2$ is reductive.

*Proof.* $\mathfrak{sl}_2$ is semisimple and $\mathbb C I$ is central; the radical (the maximal solvable ideal) is the centre $\mathbb C I$; the quotient by the radical is $\mathfrak{sl}_2$.

## The Jordan Subalgebras

**Definition.** The Jordan product is $X\circ Y=\tfrac12(XY+YX)$.

**Theorem (the associative ones and the symmetric one).** Every associative subalgebra is a Jordan subalgebra. The space $T=\{\text{transpose-symmetric matrices}\}$ of complex dimension $3$ is a Jordan subalgebra and is not associative: for $X,Y$ symmetric, $(XY+YX)/2$ is symmetric since $(XY)^{T}=YX$. The space $\mathfrak{sl}_2$ is **not** a Jordan subalgebra: $H\in\mathfrak{sl}_2$ and $H\circ H=H^{2}=\mathrm I\notin\mathfrak{sl}_2$.

*Proof.* The symmetric space is closed by the transpose identity $(XY)^{T}=YX$; $\mathfrak{sl}_2$ fails on the square of $H=\operatorname{diag}(1,-1)$, whose trace is $2\neq0$.

**Corollary (the real Jordan algebra of Hermitian matrices).** The real space $H$ of Hermitian matrices is a real Jordan algebra of dimension $4$; its trace part and traceless part are $\mathbb R\mathrm I$ and the real spin-$\tfrac12$ space (the Pauli matrices), closed under the Jordan product.

*Proof.* For Hermitian $X,Y$ the anticommutator is Hermitian. The traceless Hermitian part is spanned by the Pauli matrices $\sigma_1,\sigma_2,\sigma_3$ with $\sigma_i\sigma_j+\sigma_j\sigma_i=2\delta_{ij}\mathrm I$, so $\sigma_i\circ\sigma_j=\delta_{ij}\mathrm I$: the Jordan algebra is $\mathbb R\mathrm I\oplus\mathbb R\sigma_1\oplus\mathbb R\sigma_2\oplus\mathbb R\sigma_3$ with $\sigma_i\circ\sigma_i=\mathrm I$ and $\sigma_i\circ\sigma_j=0$ for $i\neq j$.

## The Real Forms and the Complex Structures

**Theorem (the two real forms).** The real forms of $M_2(\mathbb C)$ are $M_2(\mathbb R)$ (split) and $\mathbb H$ (compact); the antilinear involutions realizing them are
$$
\sigma_0(X)=\bar X\quad(\operatorname{Fix}=M_2(\mathbb R)),\qquad
\sigma_1(X)=J\bar X J^{-1}\quad(\operatorname{Fix}\cong\mathbb H),
$$
with $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$.

*Proof.* $\sigma_0$ is the coefficient conjugation; its fixed set is $M_2(\mathbb R)$. For $\sigma_1$: $\sigma_1^{2}(X)=J\overline{J\bar XJ^{-1}}J^{-1}=J\bar J\,X\,\bar J^{-1}J^{-1}$, and since $\bar J=-J$ we have $J\bar J=-J^{2}=\mathrm I$ and $\bar J^{-1}J^{-1}=(J\bar J)^{-1}=\mathrm I$, so $\sigma_1^{2}=\mathrm{id}$. For $X=\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix}$ ($z,w\in\mathbb C$) one computes $J\bar XJ^{-1}=X$, so the fixed set contains the standard copy of $\mathbb H=\{(z,w)\}$ (real dimension $4$); it is contained in it because $X=J\bar XJ^{-1}$ is the condition $X=\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix}$. The two classes $\sigma_0,\sigma_1$ are inequivalent (their fixed sets are not isomorphic: $M_2(\mathbb R)$ has zero divisors, $\mathbb H$ is a division algebra), and every antilinear involution is conjugate to one of them (the standard classification of the real forms of $M_2(\mathbb C)$).

**Theorem (the complex structures).** An involutive antilinear algebra automorphism of $M_2(\mathbb C)$ is, up to conjugation by $\mathrm{GL}_2(\mathbb C)$, $\sigma_0$ or $\sigma_1$; the $\mathbb C$-linear involutive automorphisms are the inner ones $X\mapsto GXG^{-1}$ with $G$ an involution of $\mathrm{PGL}_2(\mathbb C)$: the identity and the class of $H=\operatorname{diag}(1,-1)$.

*Proof.* The antilinear part: the two classes $\sigma_0,\sigma_1$ above. The linear part: every automorphism is inner by *The Endomorphisms of the Reduced Biquaternion Algebra*, and $GXG^{-1}=X$ for all $X$ forces $G$ scalar; so the involutions of $\mathrm{PGL}_2(\mathbb C)$ are the classes of $G$ with $G^{2}$ scalar, that is $G$ diagonalizable with eigenvalues $\lambda,-\lambda$, or $G$ scalar: the identity and the single class of $H$.

## The Lie Groups and the Adjoint Action

**Theorem (the Lie groups).** The complex Lie groups of the operator algebra are $\mathrm{GL}_2(\mathbb C)$ (complex dimension $4$), $\mathrm{SL}_2(\mathbb C)$ (complex dimension $3$), its Borel subgroup $B$ (complex dimension $2$, upper triangular: the semidirect product of the torus and the unipotent radical $\mathbb C$), the maximal compact $\mathrm{SU}(2)$ (real dimension $3$, simply connected), the centre $\mathbb C^{*}\mathrm I$; and the maximal torus of $\mathrm{SL}_2(\mathbb C)$ is $\{\operatorname{diag}(t,t^{-1}):t\in\mathbb C^{*}\}$.

*Proof.* The groups of the Lie subalgebras listed; $\mathrm{SL}_2(\mathbb C)$ is the connected complex Lie group of $\mathfrak{sl}_2$; $\mathrm{SU}(2)$ is compact (the conjugate transpose condition) and simply connected (it is a $3$-sphere); the torus is the diagonal subgroup.

**Theorem (the adjoint action).** The conjugation action of $\mathrm{GL}_2(\mathbb C)$ on $M_2(\mathbb C)$ has the orbits: the central scalar line $\mathbb C\mathrm I$ (all scalars); the diagonalizable matrices with two distinct eigenvalues ($\operatorname{diag}(\lambda,\mu)$, $\lambda\neq\mu$); the single Jordan class ($\lambda I+N$, $N$ nilpotent nonzero); the nilpotent cone $\{N:N^{2}=0,\ N\neq0\}$; and the zero matrix is its own orbit.

*Proof.* The Jordan normal form: these are the similarity classes of $2\times2$ matrices; $\det$ and $\operatorname{tr}$ invariant; the listed classes are invariant and distinct.

**Corollary (the adjoint action of $\mathrm{SU}(2)$).** $\mathrm{SU}(2)$ acts on the Hermitian space $H$ by conjugation; $H=\mathbb R\mathrm I\oplus \mathfrak{su}(2)$ where $\mathfrak{su}(2)$ is the traceless Hermitian space (the Pauli matrices); the orbits on $\mathfrak{su}(2)$ are the spheres of radius $r$ in $\mathbb R^{3}$, the stabiliser of a nonzero point is a circle $S^{1}$, and the quotient is the half-line.

*Proof.* $H$ is 4-real-dimensional, $\mathbb R\mathrm I$ is central, the traceless part is 3-real-dimensional with the rotation action of $\mathrm{SU}(2)/\{\pm1\}\cong SO(3)$: the orbits are the spheres of the Euclidean norm (the Pauli matrices form a basis with the standard inner product $\operatorname{tr}(XY)/2$).

## Summary

| object | classes |
|---|---|
| associative subalgebras (unital) | $\mathbb C\mathrm I$; $\mathbb C[\varepsilon]$; $\mathbb C\oplus\mathbb C$; $\mathfrak b$; $M_2$; plus $0$ |
| 1-dim lines | scalar, nilpotent, rank-one idempotent |
| 2-dim | $\mathbb C\oplus\mathbb C$, $\mathbb C[\varepsilon]$ (unital); row/column algebra (non-unital) |
| 3-dim | the Borel (unique class) |
| Lie subalgebras | $\mathfrak{gl}_2$, $\mathfrak{sl}_2$, $\mathfrak b$, $\mathfrak b_0$, $\mathfrak h$, $\mathbb C I\oplus\mathbb C H$, $\mathbb C I\oplus\mathbb C N$, the lines |
| Jordan | all associative; the symmetric 3-dim $T$; the Hermitian 4-dim real; $\mathfrak{sl}_2$ is not |
| real forms | $M_2(\mathbb R)$, $\mathbb H$ |
| antilinear involutions | $\sigma_0:\bar X$; $\sigma_1:J\bar XJ^{-1}$ |
| Lie groups | $\mathrm{GL}_2(\mathbb C)$, $\mathrm{SL}_2(\mathbb C)$, $B$, $\mathrm{SU}(2)$, $\mathbb C^{*}$ |
| similarity orbits | scalars, regular diagonalizable, single Jordan, nilpotent cone, zero |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $E_{\sigma\tau}$ | matrix units | *The Endomorphisms of the Reduced Biquaternion Algebra* |
| $H$, $N$, $P$ | $\operatorname{diag}(1,-1)$, the nilpotent $E_{+-}$, the rank-one idempotent $E_{++}$ | this article |
| $\mathfrak b$, $\mathfrak b_0$, $\mathfrak h$, $\mathfrak{sl}_2$ | the Borel, its traceless part, the Cartan, the traceless algebra | this article |
| $\sigma_0$, $\sigma_1$ | the two antilinear involutions (the two real forms) | this article |

## Further Reading

- William Fulton and Joe Harris, *Representation Theory: A First Course* (Springer, 1991), for $\mathfrak{sl}_2$, its subalgebras and its representations.
- Sigurdur Helgason, *Differential Geometry, Lie Groups and Symmetric Spaces* (American Mathematical Society, 2001), for the Cartan decomposition and the adjoint action.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for $M_2(\mathbb C)$ and its automorphisms.
- [The SVD Decomposition of Endomorphisms of the Reduced Biquaternion Algebra](the-svd-decomposition-of-endomorphisms-of-the-reduced-biquaternion-algebra.html), for the trace form and the polar decomposition.
- [The Adjoint Action, the Orbits and the Flag Variety of the Reduced Operator Space](the-adjoint-action-the-orbits-and-the-flag-variety-of-the-reduced-operator-space.html), for the orbits and the flag variety.
- [The Anti-Hermitian Derivations of the Operators of the Reduced Biquaternion Algebra as su(2)](the-anti-hermitian-derivations-of-the-operators-of-the-reduced-biquaternion-algebra-as-su-2.html), for $\mathfrak{su}(2)$ and the derivations.
- [Classification of the Complex Structures of the Reduced Biquaternion Algebra, including Lie Algebras and Lie Groups](classification-of-the-complex-structures-of-the-reduced-biquaternion-algebra-including-lie-algebras-and-lie-groups.html), for the classification one level down.
